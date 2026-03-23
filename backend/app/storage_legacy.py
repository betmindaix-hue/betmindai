import hashlib
import json
import threading
import uuid
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATA_DIR / "app_db.json"
_LOCK = threading.Lock()


def _default_db():
    return {
        "users": [],
        "sessions": [],
        "saved_coupons": [],
    }


def _ensure_db():
    if not DB_PATH.exists():
        DB_PATH.write_text(
            json.dumps(_default_db(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def load_db():
    _ensure_db()
    with _LOCK:
        return json.loads(DB_PATH.read_text(encoding="utf-8"))


def save_db(data):
    with _LOCK:
        DB_PATH.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def sanitize_user(user: dict) -> dict:
    return {
        "id": user["id"],
        "email": user["email"],
        "created_at": user["created_at"],
    }


def get_user_by_email(email: str):
    db = load_db()
    for user in db["users"]:
        if user["email"].lower() == email.lower():
            return user
    return None


def create_user(email: str, password: str):
    db = load_db()

    for user in db["users"]:
        if user["email"].lower() == email.lower():
            return None

    new_user = {
        "id": uuid.uuid4().hex,
        "email": email.strip(),
        "password_hash": hash_password(password),
        "created_at": datetime.utcnow().isoformat(),
    }

    db["users"].append(new_user)
    save_db(db)
    return new_user


def authenticate_user(email: str, password: str):
    user = get_user_by_email(email)
    if user is None:
        return None

    if user["password_hash"] != hash_password(password):
        return None

    return user


def create_session(user_id: str):
    db = load_db()

    token = uuid.uuid4().hex
    session = {
        "token": token,
        "user_id": user_id,
        "created_at": datetime.utcnow().isoformat(),
    }

    db["sessions"].append(session)
    save_db(db)
    return token


def get_user_by_token(token: str):
    db = load_db()

    session = None
    for item in db["sessions"]:
        if item["token"] == token:
            session = item
            break

    if session is None:
        return None

    for user in db["users"]:
        if user["id"] == session["user_id"]:
            return user

    return None


def delete_session(token: str):
    db = load_db()
    db["sessions"] = [item for item in db["sessions"] if item["token"] != token]
    save_db(db)


def save_coupon_for_user(
    user_id: str,
    name: str,
    items: list,
    total_odds: float,
    average_confidence: float,
):
    db = load_db()

    coupon = {
        "id": uuid.uuid4().hex,
        "user_id": user_id,
        "name": name.strip() if name.strip() else "Kaydedilmiş Kupon",
        "created_at": datetime.utcnow().isoformat(),
        "items": items,
        "total_odds": total_odds,
        "average_confidence": average_confidence,
    }

    db["saved_coupons"].insert(0, coupon)
    save_db(db)
    return coupon


def list_coupons_for_user(user_id: str):
    db = load_db()
    return [item for item in db["saved_coupons"] if item["user_id"] == user_id]


def delete_coupon_for_user(user_id: str, coupon_id: str):
    db = load_db()
    before_count = len(db["saved_coupons"])

    db["saved_coupons"] = [
        item
        for item in db["saved_coupons"]
        if not (item["id"] == coupon_id and item["user_id"] == user_id)
    ]

    after_count = len(db["saved_coupons"])
    save_db(db)

    return before_count != after_count