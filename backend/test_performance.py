from app.debug.test_data import inject_test_data
from app.services.bet_tracking_service import BetTrackingService
from app.db.session import SessionLocal

inject_test_data()

db = SessionLocal()
try:
    perf = BetTrackingService.get_performance(db, 1)
    print("Performance:", perf)
finally:
    db.close()
