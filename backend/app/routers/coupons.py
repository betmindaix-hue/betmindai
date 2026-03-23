from typing import Dict, Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.core.premium import require_premium_user
from app.db.session import get_db
from app.models.user import User
from app.services.api_football_service import ApiFootballService
from app.services.coupon_service import CouponService


router = APIRouter(prefix="/coupons", tags=["coupons"])


@router.get("/daily")
async def get_daily_coupon(
    user=Depends(require_premium_user),
) -> Dict[str, Any]:
    service = ApiFootballService()
    matches = await service.get_today_matches()

    return CouponService.generate_coupon(matches)


@router.get("")
def get_saved_coupons(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> List[Dict[str, Any]]:
    coupons = CouponService.list_user_coupons(
        db=db,
        user_id=user.id,
    )

    return [CouponService.serialize_coupon(item) for item in coupons]


@router.post("")
def save_coupon(
    coupon: Dict[str, Any],
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    items = coupon.get("items")

    if not isinstance(items, list) or not items:
        raise HTTPException(status_code=400, detail="Invalid coupon format")

    created = CouponService.create_coupon(
        db=db,
        user_id=user.id,
        name=coupon.get("name", "Saved Coupon"),
        items=items,
        total_odds=coupon.get("total_odds", 0),
        average_confidence=coupon.get("average_confidence", 0),
    )

    return CouponService.serialize_coupon(created)


@router.delete("/{coupon_id}")
def delete_coupon(
    coupon_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    deleted = CouponService.delete_coupon(
        db=db,
        user_id=user.id,
        coupon_id=coupon_id,
    )

    if not deleted:
        raise HTTPException(status_code=404, detail="Coupon not found")

    return {"status": "deleted"}


@router.post("/{coupon_id}/delete")
def delete_coupon_compat(
    coupon_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    deleted = CouponService.delete_coupon(
        db=db,
        user_id=user.id,
        coupon_id=coupon_id,
    )

    if not deleted:
        raise HTTPException(status_code=404, detail="Coupon not found")

    return {"status": "deleted"}