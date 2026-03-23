from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.services.performance_service import PerformanceService

router = APIRouter(prefix="/performance", tags=["performance"])


@router.get("/")
def get_performance(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PerformanceService.get_user_performance(
        db=db,
        user_id=current_user.id,
    )