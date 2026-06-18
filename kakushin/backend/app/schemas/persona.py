"""Pydantic schemas for persona profile."""

from typing import Optional
from pydantic import BaseModel, Field


class PersonaProfileCreate(BaseModel):
    """Schema for creating a persona profile from the benchmark quiz."""

    user_id: str
    income_type: str = Field(..., pattern="^(salary|gig|business|freelance|farming|mixed)$")
    income_consistency: str = Field(..., pattern="^(steady_monthly|variable|seasonal|irregular)$")
    future_goals: list[str] = Field(default_factory=list)
    investment_habits: str = Field(default="none", pattern="^(none|occasional|regular_sip|active_trading)$")
    risk_appetite: str = Field(default="moderate", pattern="^(conservative|moderate|aggressive)$")
    fin_education_score: int = Field(default=0, ge=0, le=10)
    fin_education_topics: list[str] = Field(default_factory=list)
    language: str = Field(default="english", pattern="^(english|hindi|marathi|kannada)$")
    accessibility_flags: dict = Field(
        default_factory=lambda: {
            "screen_reader": False,
            "high_contrast": False,
            "reduced_motion": False,
        }
    )
    avatar_theme: str = Field(default="plant", pattern="^(vehicle|plant|pet|home)$")
