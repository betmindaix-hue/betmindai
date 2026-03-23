import '../../../core/api/api_service.dart';

class BankrollService {
  static Future<Map<String, dynamic>> getDailyPlan({
    required double bankroll,
    required double fraction,
    required int maxBets,
  }) async {
    try {
      final data = await ApiService.post("/bankroll/plan", {
        "bankroll": bankroll,
        "fraction": fraction,
        "max_bets": maxBets,
      });

      if (data is Map<String, dynamic>) {
        return data;
      }

      throw Exception("Geçersiz veri");
    } catch (e) {
      throw Exception("Plan alınamadı: $e");
    }
  }
}