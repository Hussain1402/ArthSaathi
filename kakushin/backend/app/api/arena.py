"""Arena API — simulation game engine."""

import json
import random
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.models.shock_card import ShockCard
from app.models.arena_result import ArenaResult
from app.models.persona_profile import PersonaProfile

router = APIRouter()

# Smart Shashi base allocation
SHASHI_BASE = {"growth": 40, "rainy_day": 35, "safety": 25}


def _shashi_allocate(shock_category: str, user_leading: bool) -> dict:
    """Smart Shashi heuristic: adjusts base allocation based on shock and game state."""
    alloc = SHASHI_BASE.copy()

    if shock_category == "market":
        alloc["safety"] += 10
        alloc["growth"] -= 10
    elif shock_category == "personal":
        alloc["rainy_day"] += 10
        alloc["growth"] -= 10
    elif shock_category == "natural":
        alloc["safety"] += 5
        alloc["rainy_day"] += 5
        alloc["growth"] -= 10

    if user_leading:
        alloc["growth"] += 5
        alloc["safety"] -= 5

    total = sum(alloc.values())
    return {k: round(v / total * 100) for k, v in alloc.items()}


def _apply_shock(allocation: dict, shock: ShockCard, value: float) -> float:
    """Apply shock card impacts to portfolio value."""
    growth_effect = (allocation.get("growth", 0) / 100) * shock.growth_impact
    safety_effect = (allocation.get("safety", 0) / 100) * shock.safety_impact
    rainy_effect = (allocation.get("rainy_day", 0) / 100) * shock.rainy_day_impact

    total_impact = growth_effect + safety_effect + rainy_effect
    return round(value * (1 + total_impact), 2)


@router.post("/arena/start")
async def start_arena(
    payload: dict,
    db: AsyncSession = Depends(get_db),
):
    """Start a new arena round — draw 5 shock cards weighted by persona relevance."""
    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(status_code=400, detail="user_id is required")

    # Get persona for card weighting
    persona_result = await db.execute(
        select(PersonaProfile).where(PersonaProfile.user_id == user_id)
    )
    persona = persona_result.scalar_one_or_none()

    # Get all shock cards
    cards_result = await db.execute(select(ShockCard))
    all_cards = cards_result.scalars().all()

    if len(all_cards) < 5:
        raise HTTPException(status_code=500, detail="Not enough shock cards seeded")

    # Weight cards by persona relevance
    if persona:
        income = persona.income_type
        weighted = []
        for card in all_cards:
            relevance = card.get_persona_relevance()
            weight = 3 if income in relevance else 1
            weighted.extend([card] * weight)

        # Sample unique cards
        unique_ids = set()
        final_cards = []
        random.shuffle(weighted)
        for card in weighted:
            if card.id not in unique_ids and len(final_cards) < 5:
                unique_ids.add(card.id)
                final_cards.append(card)
        # Fill remaining if needed
        for card in all_cards:
            if card.id not in unique_ids and len(final_cards) < 5:
                unique_ids.add(card.id)
                final_cards.append(card)
        selected = final_cards
    else:
        selected = random.sample(list(all_cards), 5)

    # Get round number
    count_result = await db.execute(
        select(func.count(ArenaResult.id)).where(ArenaResult.user_id == user_id)
    )
    round_number = (count_result.scalar() or 0) + 1

    return {
        "data": {
            "round_number": round_number,
            "starting_purse": 25000,
            "shock_cards": [
                {
                    "id": card.id,
                    "title": card.title,
                    "description": card.description_en,
                    "category": card.category,
                    "severity": card.severity,
                    "phase": idx + 1,
                }
                for idx, card in enumerate(selected)
            ],
        }
    }


@router.post("/arena/phase")
async def resolve_phase(
    payload: dict,
    db: AsyncSession = Depends(get_db),
):
    """Resolve a single arena phase: apply shock impacts to both user and Shashi."""
    shock_card_id = payload.get("shock_card_id")
    user_allocation = payload.get("user_allocation", {})
    user_value = payload.get("user_value", 25000)
    shashi_value = payload.get("shashi_value", 25000)

    # Validate allocation sums to ~100
    total = sum(user_allocation.values())
    if abs(total - 100) > 2:
        raise HTTPException(status_code=400, detail=f"Allocation must sum to 100, got {total}")

    # Get shock card
    result = await db.execute(
        select(ShockCard).where(ShockCard.id == shock_card_id)
    )
    shock = result.scalar_one_or_none()
    if not shock:
        raise HTTPException(status_code=404, detail="Shock card not found")

    # Shashi allocation
    user_leading = user_value > shashi_value
    shashi_alloc = _shashi_allocate(shock.category, user_leading)

    # Apply impacts
    new_user_value = _apply_shock(user_allocation, shock, user_value)
    new_shashi_value = _apply_shock(shashi_alloc, shock, shashi_value)

    return {
        "data": {
            "user_allocation": user_allocation,
            "shashi_allocation": shashi_alloc,
            "user_value": new_user_value,
            "shashi_value": new_shashi_value,
            "shock_applied": {
                "title": shock.title,
                "category": shock.category,
                "growth_impact": shock.growth_impact,
                "safety_impact": shock.safety_impact,
                "rainy_day_impact": shock.rainy_day_impact,
            },
        }
    }


@router.post("/arena/end")
async def end_arena(
    payload: dict,
    db: AsyncSession = Depends(get_db),
):
    """Finalise an arena round. Store result. NEVER touches garden_state."""
    user_id = payload.get("user_id")
    round_number = payload.get("round_number", 1)
    phases = payload.get("phases", [])
    final_user_value = payload.get("final_user_value", 25000)
    final_shashi_value = payload.get("final_shashi_value", 25000)

    user_won = final_user_value > final_shashi_value

    arena_result = ArenaResult(
        user_id=user_id,
        round_number=round_number,
        phases=json.dumps(phases),  # serialize to JSON string
        final_user_value=final_user_value,
        final_shashi_value=final_shashi_value,
        user_won=user_won,
    )
    db.add(arena_result)
    await db.flush()

    return {
        "data": {
            "round_id": str(arena_result.id),
            "round_number": round_number,
            "user_won": user_won,
            "final_user_value": final_user_value,
            "final_shashi_value": final_shashi_value,
            "margin": round(abs(final_user_value - final_shashi_value), 2),
        }
    }
