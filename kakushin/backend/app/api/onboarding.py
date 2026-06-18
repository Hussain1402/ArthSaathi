"""Onboarding API — persona profile creation from benchmark quiz."""

import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.persona_profile import PersonaProfile
from app.models.garden_state import GardenState
from app.models.user import User

router = APIRouter()


@router.post("/onboarding/persona", response_model=dict)
async def create_persona(
    payload: dict,
    db: AsyncSession = Depends(get_db),
):
    """Save dynamic persona profile from benchmark quiz. Also creates initial garden_state."""
    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(status_code=400, detail="user_id is required")

    # Ensure user exists (auto-create for demo mode)
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        user = User(id=user_id, phone=f"demo-{user_id[:8]}")
        db.add(user)
        await db.flush()

    # Check if profile already exists
    existing = await db.execute(
        select(PersonaProfile).where(PersonaProfile.user_id == user_id)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Persona profile already exists for this user")

    # Create persona profile — serialize lists/dicts to JSON strings
    profile = PersonaProfile(
        user_id=user_id,
        income_type=payload.get("income_type", "salary"),
        income_consistency=payload.get("income_consistency", "steady_monthly"),
        future_goals=json.dumps(payload.get("future_goals", [])),
        investment_habits=payload.get("investment_habits", "none"),
        risk_appetite=payload.get("risk_appetite", "moderate"),
        fin_education_score=payload.get("fin_education_score", 0),
        fin_education_topics=json.dumps(payload.get("fin_education_topics", [])),
        language=payload.get("language", "english"),
        accessibility_flags=json.dumps(payload.get("accessibility_flags", {
            "screen_reader": False,
            "high_contrast": False,
            "reduced_motion": False,
        })),
        avatar_theme=payload.get("avatar_theme", "plant"),
    )
    db.add(profile)

    # Create initial garden_state with defaults
    garden = GardenState(
        user_id=user_id,
        avatar_tier=3,
        avatar_state="stable",
        portfolio_score=50,
        idle_cash_pct=100.0,
    )
    db.add(garden)

    await db.flush()

    return {
        "data": {
            "id": str(profile.id),
            "user_id": str(profile.user_id),
            "income_type": profile.income_type,
            "avatar_theme": profile.avatar_theme,
            "language": profile.language,
            "fin_education_score": profile.fin_education_score,
        }
    }


@router.get("/persona/{user_id}", response_model=dict)
async def get_persona(
    user_id: str,
    db: AsyncSession = Depends(get_db),
):
    """Fetch saved persona profile."""
    result = await db.execute(
        select(PersonaProfile).where(PersonaProfile.user_id == user_id)
    )
    profile = result.scalar_one_or_none()

    if not profile:
        raise HTTPException(status_code=404, detail="Persona profile not found")

    return {
        "data": {
            "id": str(profile.id),
            "user_id": str(profile.user_id),
            "income_type": profile.income_type,
            "income_consistency": profile.income_consistency,
            "future_goals": profile.get_future_goals(),
            "investment_habits": profile.investment_habits,
            "risk_appetite": profile.risk_appetite,
            "fin_education_score": profile.fin_education_score,
            "fin_education_topics": profile.get_fin_education_topics(),
            "language": profile.language,
            "accessibility_flags": profile.get_accessibility_flags(),
            "avatar_theme": profile.avatar_theme,
        }
    }
