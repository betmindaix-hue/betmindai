from app.debug.test_data import inject_test_data
from app.services.bet_tracking_service import BetTrackingService
from app.db.session import SessionLocal

def test_performance():
    inject_test_data()

    db = SessionLocal()
    try:
        perf = BetTrackingService.get_performance(db=db, user_id=1)
        print("PERFORMANCE RESULT:")
        print(perf)
        assert perf is not None
    finally:
        db.close()
