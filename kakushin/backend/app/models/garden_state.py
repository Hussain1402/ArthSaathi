"""GardenState model — real portfolio health + Tamagotchi tier."""

import uuid
from datetime import datetime, date, timezone
from sqlalchemy import String, Integer, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class GardenState(Base):
    __tablename__ = "garden_state"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True
    )

    # Tamagotchi Avatar
    avatar_tier: Mapped[int] = mapped_column(Integer, default=3)
    avatar_state: Mapped[str] = mapped_column(String, default="stable")

    # Portfolio Health (computed from garden_portfolio entries)
    portfolio_score: Mapped[int] = mapped_column(Integer, default=50)
    diversification_ratio: Mapped[float] = mapped_column(Float, default=0.0)
    idle_cash_pct: Mapped[float] = mapped_column(Float, default=100.0)
    total_invested: Mapped[float] = mapped_column(Float, default=0.0)
    total_current_value: Mapped[float] = mapped_column(Float, default=0.0)

    # Engagement
    streak_days: Mapped[int] = mapped_column(Integer, default=0)
    last_update_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    user = relationship("User", back_populates="garden_state")
