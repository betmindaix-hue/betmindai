from app.services.bet_tracking_service import BetTrackingService


def inject_test_data():
    print("Injecting test data...")

    BetTrackingService.add_bet(
        fixture_id=1,
        market="home_win",
        selection="Home Win",
        odds=2.0,
        stake=100,
    )

    BetTrackingService.add_bet(
        fixture_id=2,
        market="away_win",
        selection="Away Win",
        odds=1.8,
        stake=100,
    )

    # biri kazanmış gibi ayarlayalım
    BetTrackingService.settle_bet(1, "win")
    BetTrackingService.settle_bet(2, "lose")

    print("Test data injected")