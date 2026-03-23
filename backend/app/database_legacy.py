"""
⚠️ DEPRECATED DATABASE MODULE

Bu dosya legacy DB erişimi içindi.
Artık sistem tamamen SQLAlchemy üzerinden çalışıyor:

✔ app.db.session
✔ app.db.base

Bu dosya bilinçli olarak devre dışı bırakılmıştır.
"""

raise RuntimeError(
    "database_legacy.py kullanılmamalı. "
    "Lütfen app.db.session üzerinden DB erişimi kullan."
)