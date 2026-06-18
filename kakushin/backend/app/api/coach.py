"""Coach API — dual-mode AI coaching (Arena Game Coach + Garden Portfolio Advisor)."""

import json
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.cache import coach_cache
from app.models.coach_history import CoachHistory
from app.models.persona_profile import PersonaProfile

logger = logging.getLogger(__name__)

router = APIRouter()


def _get_arena_cache_key(income_type: str, shock_category: str, phase: int) -> str:
    return f"{income_type}:{shock_category}:{phase}"


def _get_metaphor_set(income_type: str) -> str:
    metaphor_map = {
        "salary": "household budget and monthly paycheck",
        "gig": "delivery runs and daily earnings",
        "business": "business P&L and reinvestment",
        "freelance": "project-based income and client pipeline",
        "farming": "harvest cycles and seasonal cash flow",
        "mixed": "multiple income streams",
    }
    return metaphor_map.get(income_type, "everyday money")


@router.post("/coach/message")
async def coach_message(
    payload: dict,
    db: AsyncSession = Depends(get_db),
):
    """Dual-mode coaching: Arena tips (cacheable) or Garden advice (always fresh)."""
    user_id = payload.get("user_id")
    screen = payload.get("screen", "garden")
    query = payload.get("query", "")

    if not user_id or not query:
        raise HTTPException(status_code=400, detail="user_id and query are required")

    # Get persona
    persona_result = await db.execute(
        select(PersonaProfile).where(PersonaProfile.user_id == user_id)
    )
    persona = persona_result.scalar_one_or_none()
    if not persona:
        raise HTTPException(status_code=404, detail="Persona profile not found — complete onboarding first")

    response_text = None
    was_cached = False

    if screen == "arena":
        shock_category = payload.get("shock_category", "")
        phase = payload.get("phase")

        # Arena mode: check cache first
        if shock_category and phase:
            cache_key = _get_arena_cache_key(persona.income_type, shock_category, phase)
            cached = coach_cache.get(cache_key)
            if cached:
                logger.info(f"[CACHE HIT] coach_cache key={cache_key}")
                response_text = cached
                was_cached = True
            else:
                logger.info(f"[CACHE MISS] coach_cache key={cache_key}")

        if not response_text:
            metaphors = _get_metaphor_set(persona.income_type)
            shock_title = payload.get("shock_card_title", "this scenario")
            response_text = (
                f"Think about how {shock_category or 'this'} events affect your {metaphors}. "
                f"For '{shock_title}', consider balancing your allocation across all three buckets — "
                f"growth for gains, safety for protection, and rainy day for emergencies."
            )

            if shock_category and phase:
                cache_key = _get_arena_cache_key(persona.income_type, shock_category, phase)
                coach_cache[cache_key] = response_text
                logger.info(f"[CACHE SET] coach_cache key={cache_key}")

    elif screen == "garden":
        # Garden mode: NEVER cached — always generate fresh
        portfolio_score = payload.get("portfolio_score", "?")
        avatar_tier = payload.get("avatar_tier", "?")
        idle_cash_pct = payload.get("idle_cash_pct", "?")
        metaphors = _get_metaphor_set(persona.income_type)
        goals = persona.get_future_goals()
        goals_str = ", ".join(goals) if goals else "not specified"

        response_text = (
            f"Your portfolio health score is {portfolio_score}/100 (Tier {avatar_tier}). "
            f"Given your goals ({goals_str}), consider diversifying across more asset categories "
            f"to improve your portfolio's resilience. Think of it like {metaphors}."
        )
        logger.info("[GARDEN] Freeform query — no caching applied")

    # Store in coach_history
    context_data = {
        "screen": screen,
        "income_type": persona.income_type,
        "query": query,
        "shock_card_id": payload.get("shock_card_id"),
        "phase": payload.get("phase"),
        "portfolio_score": payload.get("portfolio_score"),
    }

    history = CoachHistory(
        user_id=user_id,
        screen=screen,
        query=query,
        response=response_text,
        context=json.dumps(context_data),  # serialize dict to JSON string
    )
    db.add(history)

    return {
        "data": {
            "response": response_text,
            "screen": screen,
            "mode": "game_coach" if screen == "arena" else "portfolio_advisor",
            "cached": was_cached,
        }
    }
