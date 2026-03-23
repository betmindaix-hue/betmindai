from app.debug.test_data import inject_test_data
from app.services.bet_tracking_service import BetTrackingService

inject_test_data()

perf = BetTrackingService.get_performance()

print("PERFORMANCE RESULT:")
print(perf)