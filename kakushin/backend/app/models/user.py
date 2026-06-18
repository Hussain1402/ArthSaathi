"""User model."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    phone: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    persona_profile = relationship("PersonaProfile", back_populates="user", uselist=False)
    garden_state = relationship("GardenState", back_populates="user", uselist=False)
    garden_holdings = relationship("GardenPortfolio", back_populates="user")
    arena_results = relationship("ArenaResult", back_populates="user")
    coach_history = relationship("CoachHistory", back_populates="user")
