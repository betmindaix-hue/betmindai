"""
Legacy compatibility module.

Bu dosya projede eski importları kırmadan tek dependency kaynağına yönlendirir.

HEDEF:
- app.core.deps içindeki canonical dependency implementasyonunu kullanmak
- duplicate auth/db logic kaldırmak
- yanlış import olsa bile aynı davranışı garanti etmek
"""

from app.core.deps import get_current_user, get_db

__all__ = [
    "get_db",
    "get_current_user",
]