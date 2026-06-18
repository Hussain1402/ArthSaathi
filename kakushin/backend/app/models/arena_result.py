"""ArenaResult model — append-only simulation records."""

import uuid
import json
from datetime import datetime, timezone
from sqlalchemy import Integer, Float, Boolean, Text, DateTime, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ArenaResult(Base):
    __tablename__ = "arena_results"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE")
    )
    round_number: Mapped[int] = mapped_column(Integer, nullable=False)
    phases: Mapped[str] = mapped_column(Text, nullable=False)  # JSON string
    final_user_value: Mapped[float] = mapped_column(Float, nullable=False)
    final_shashi_value: Mapped[float] = mapped_column(Float, nullable=False)
    user_won: Mapped[bool] = mapped_column(Boolean, nullable=False)
    volatility_score: Mapped[float] = mapped_column(Float, default=0.0)
    played_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    user = relationship("User", back_populates="arena_results")

    def get_phases(self) -> list:
        try:
            return json.loads(self.phases) if self.phases else []
        except (json.JSONDecodeError, TypeError):
            return []

    def set_phases(self, phases_data: list):
        self.phases = json.dumps(phases_data)
