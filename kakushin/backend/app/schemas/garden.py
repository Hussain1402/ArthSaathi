"""Pydantic schemas for garden portfolio holdings."""

from typing import Optional
from pydantic import BaseModel, Field


class HoldingCreate(BaseModel):
    """Schema for adding a portfolio holding."""

    user_id: str
    asset_name: str = Field(..., min_length=1, max_length=200)
    category: str = Field(
        ...,
        pattern="^(equity|mutual_fund|fd|insurance|gold|ppf|nps|crypto|real_estate|other)$",
    )
    amount_invested: float = Field(..., ge=0)
    current_value: float = Field(..., ge=0)
    notes: Optional[str] = None


class HoldingUpdate(BaseModel):
    """Schema for updating a holding — all fields optional."""

    asset_name: Optional[str] = Field(None, min_length=1, max_length=200)
    category: Optional[str] = Field(
        None,
        pattern="^(equity|mutual_fund|fd|insurance|gold|ppf|nps|crypto|real_estate|other)$",
    )
    amount_invested: Optional[float] = Field(None, ge=0)
    current_value: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None
