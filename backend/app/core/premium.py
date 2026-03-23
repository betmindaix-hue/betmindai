from fastapi import Depends

from app.core.deps import get_premium_user
from app.models.user import User


def is_user_premium(user: User) -> bool:
    if user is None:
        return False

    if hasattr(user, "has_active_premium") and callable(user.has_active_premium):
        try:
            return bool(user.has_active_premium())
        except Exception:
            return False

    return bool(
        getattr(user, "is_premium", False)
        or getattr(user, "is_vip", False)
    )


def require_premium_user(
    current_user: User = Depends(get_premium_user),
) -> User:
    return current_user