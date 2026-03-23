from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    # 🔥 PROVIDER INFO
    provider: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    plan_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    # 🔥 CRITICAL FIX — STRIPE LINK
    provider_subscription_id: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
        index=True,
    )

    # STATUS
    status: Mapped[str] = mapped_column(
        String(50),
        default="inactive",
        nullable=False,
    )

    # TIME
    expires_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # RELATION
    user: Mapped["User"] = relationship(
        "User",
        back_populates="subscriptions",
    )