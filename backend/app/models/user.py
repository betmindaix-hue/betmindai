from datetime import datetime

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    # =========================
    # BASIC INFO
    # =========================
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)

    # auth.py password_hash bekliyor
    password_hash = Column(String, nullable=False)

    # =========================
    # STATUS
    # =========================
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)

    # =========================
    # PREMIUM SYSTEM
    # =========================
    is_premium = Column(Boolean, default=False, nullable=False)
    is_vip = Column(Boolean, default=False, nullable=False)
    premium_expiry = Column(DateTime, nullable=True)

    # =========================
    # TIMESTAMPS
    # =========================
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # =========================
    # OPTIONAL
    # =========================
    bankroll = Column(Integer, default=0)
    total_profit = Column(Integer, default=0)

    # =========================
    # RELATIONS
    # =========================
    subscriptions = relationship(
        "Subscription",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    coupons = relationship(
        "Coupon",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # =========================
    # HELPER METHODS
    # =========================
    def has_active_premium(self) -> bool:
        """
        Premium aktif mi kontrol eder.
        VIP ise doğrudan aktif sayılır.
        expiry varsa onu da kontrol eder.
        """
        if self.is_vip:
            return True

        if not self.is_premium:
            return False

        if self.premium_expiry is not None:
            now = datetime.utcnow()
            return self.premium_expiry > now

        return True

    def is_superuser(self) -> bool:
        return self.is_admin