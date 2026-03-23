import '../../../core/api/api_service.dart';
import '../../../core/config/api_config.dart';

class PerformanceService {
  static Future<Map<String, dynamic>> getPerformance() async {
    try {
      final response = await ApiService.get(ApiConfig.performance);

      if (response is Map<String, dynamic>) {
        return response;
      }

      throw Exception("Geçersiz performance response");
    } catch (e) {
      throw Exception("Performans alınamadı: $e");
    }
  }
}