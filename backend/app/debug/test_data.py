from app.services.bet_tracking_service import BetTrackingService
from app.db.session import SessionLocal

def inject_test_data():
    print("Injecting test data...")
    db = SessionLocal()

    try:
        BetTrackingService.record_bet(
            db=db,
            user_id=1,
            fixture_id=1,
            prediction="home_win",
            odds=2.0,
            stake=100,
        )

        BetTrackingService.record_bet(
            db=db,
            user_id=1,
            fixture_id=2,
            prediction="away_win",
            odds=1.8,
            stake=100,
        )

        # biri kazanmış gibi ayarlayalım
        BetTrackingService.settle_bet(db, 1, 1, "win")
        BetTrackingService.settle_bet(db, 1, 2, "loss")
    finally:
        db.close()

    print("Test data injected")
