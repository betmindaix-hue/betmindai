"""
⚠️ DEPRECATED IN-MEMORY DATA STORE

Bu dosya runtime memory üzerinde veri tutuyordu.
Production ortamında bu yaklaşım:

❌ veri kaybına
❌ multi-user çakışmasına
❌ scaling problemlerine

neden olur.

ARTIK KULLANILMAMALI.

Tüm veri işlemleri:
✔ Database (SQLAlchemy)
✔ veya Redis üzerinden yapılmalı
"""

raise RuntimeError(
    "data_store.py devre dışı. "
    "Database veya Redis kullan."
)