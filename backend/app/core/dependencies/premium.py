"""
⚠️ DEPRECATED PREMIUM DEPENDENCY MODULE

Bu dosya eski premium dependency yapısını içeriyordu.

Artık sistemde tek premium kontrol noktası vardır:

✔ app.core.deps.get_premium_user

Bu dosya backward compatibility için tutulur
ama tüm çağrılar yeni dependency'e yönlendirilir.
"""

from fastapi import Depends
from app.core.deps import get_premium_user
from app.models.user import User


def require_premium_user(
    current_user: User = Depends(get_premium_user),
) -> User:
    return current_user


__all__ = ["require_premium_user"]