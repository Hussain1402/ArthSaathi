"""ShockCard model — seeded card deck for Arena game."""

import json
from sqlalchemy import Integer, String, Float, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ShockCard(Base):
    __tablename__ = "shock_cards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description_en: Mapped[str] = mapped_column(Text, nullable=False)
    description_hi: Mapped[str | None] = mapped_column(Text, nullable=True)
    description_mr: Mapped[str | None] = mapped_column(Text, nullable=True)
    description_kn: Mapped[str | None] = mapped_column(Text, nullable=True)
    category: Mapped[str] = mapped_column(String, nullable=False)
    growth_impact: Mapped[float] = mapped_column(Float, nullable=False)
    safety_impact: Mapped[float] = mapped_column(Float, nullable=False)
    rainy_day_impact: Mapped[float] = mapped_column(Float, nullable=False)
    persona_relevance: Mapped[str] = mapped_column(Text, default="[]")  # JSON array
    severity: Mapped[str | None] = mapped_column(String, nullable=True)

    def get_persona_relevance(self) -> list:
        try:
            return json.loads(self.persona_relevance) if self.persona_relevance else []
        except (json.JSONDecodeError, TypeError):
            return []

    def set_persona_relevance(self, relevance: list):
        self.persona_relevance = json.dumps(relevance)
