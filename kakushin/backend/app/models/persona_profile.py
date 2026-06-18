"""PersonaProfile model — dynamic persona from benchmark quiz."""

import uuid
import json
from datetime import datetime, timezone
from sqlalchemy import String, Integer, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class PersonaProfile(Base):
    __tablename__ = "persona_profile"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True
    )

    # Income & Livelihood
    income_type: Mapped[str] = mapped_column(String, nullable=False)
    income_consistency: Mapped[str] = mapped_column(String, nullable=False)

    # Goals & Habits (stored as JSON strings for SQLite compat)
    future_goals: Mapped[str] = mapped_column(Text, default="[]")
    investment_habits: Mapped[str] = mapped_column(String, default="none")
    risk_appetite: Mapped[str] = mapped_column(String, default="moderate")

    # Financial Education
    fin_education_score: Mapped[int] = mapped_column(Integer, default=0)
    fin_education_topics: Mapped[str] = mapped_column(Text, default="[]")

    # Preferences
    language: Mapped[str] = mapped_column(String, default="english")
    accessibility_flags: Mapped[str] = mapped_column(
        Text,
        default='{"screen_reader": false, "high_contrast": false, "reduced_motion": false}',
    )

    # Tamagotchi theme
    avatar_theme: Mapped[str] = mapped_column(String, default="plant")

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    user = relationship("User", back_populates="persona_profile")

    # Helpers for JSON fields
    def get_future_goals(self) -> list:
        try:
            return json.loads(self.future_goals) if self.future_goals else []
        except (json.JSONDecodeError, TypeError):
            return []

    def set_future_goals(self, goals: list):
        self.future_goals = json.dumps(goals)

    def get_fin_education_topics(self) -> list:
        try:
            return json.loads(self.fin_education_topics) if self.fin_education_topics else []
        except (json.JSONDecodeError, TypeError):
            return []

    def set_fin_education_topics(self, topics: list):
        self.fin_education_topics = json.dumps(topics)

    def get_accessibility_flags(self) -> dict:
        try:
            return json.loads(self.accessibility_flags) if self.accessibility_flags else {}
        except (json.JSONDecodeError, TypeError):
            return {}

    def set_accessibility_flags(self, flags: dict):
        self.accessibility_flags = json.dumps(flags)
