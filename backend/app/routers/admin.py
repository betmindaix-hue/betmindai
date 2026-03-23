from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_db
from app.models.user import User

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/make-me-god")
def make_me_god(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == "betmindaix@gmail.com").first()

    if not user:
        return {"error": "user not found"}

    user.is_premium = True
    user.is_vip = True
    user.is_admin = True

    db.commit()

    return {"status": "ok", "message": "you are god now 😄"}