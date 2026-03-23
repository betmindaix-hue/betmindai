import '../../../core/api/api_service.dart';
import '../../../core/config/api_config.dart';

class ValueBetService {
  static Future<List<Map<String, dynamic>>> getValueBets() async {
    try {
      final response = await ApiService.get(
        "${ApiConfig.predictions}/value-bets",
      );

      return _parseResponse(response);
    } catch (_) {
      try {
        // 🔥 fallback → daily predictions
        final fallback = await ApiService.get(
          ApiConfig.dailyPredictions,
        );

        return _parseResponse(fallback);
      } catch (e) {
        throw Exception("Value bet verisi alınamadı: $e");
      }
    }
  }

  static List<Map<String, dynamic>> _parseResponse(dynamic data) {
    if (data == null) return [];

    if (data is List) {
      return data
          .whereType<Map>()
          .map((e) => Map<String, dynamic>.from(e))
          .toList();
    }

    if (data is Map<String, dynamic>) {
      final list =
          data["data"] ??
          data["items"] ??
          data["predictions"] ??
          data["value_bets"];

      if (list is List) {
        return list
            .whereType<Map>()
            .map((e) => Map<String, dynamic>.from(e))
            .toList();
      }
    }

    return [];
  }
}