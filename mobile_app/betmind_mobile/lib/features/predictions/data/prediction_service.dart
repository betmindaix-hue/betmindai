import '../../../core/api/api_service.dart';
import '../../../core/config/api_config.dart';

class PredictionService {
  static Future<List<dynamic>> getPredictions() async {
    try {
      final response = await ApiService.get(ApiConfig.predictions);

      if (response is List) {
        return response;
      }

      return [];
    } catch (e) {
      throw Exception("Tahminler alınamadı: $e");
    }
  }
}