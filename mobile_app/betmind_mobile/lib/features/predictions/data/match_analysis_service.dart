import '../../../core/api/api_service.dart';
import '../../../core/config/api_config.dart';

class MatchAnalysisService {
  static Future<Map<String, dynamic>> getMatchDetail(int fixtureId) async {
    try {
      final response = await ApiService.get(
        "${ApiConfig.matches}/$fixtureId",
      );

      if (response is Map<String, dynamic>) {
        return response;
      }

      throw Exception("Geçersiz maç detayı verisi");
    } catch (e) {
      throw Exception("Maç detayı alınamadı: $e");
    }
  }

  static Future<Map<String, dynamic>> getMatchAnalysis(
    String homeTeam,
    String awayTeam,
  ) async {
    try {
      final response = await ApiService.post(
        ApiConfig.matchAnalysis,
        {
          "home_team": homeTeam,
          "away_team": awayTeam,
        },
      );

      if (response is Map<String, dynamic>) {
        return response;
      }

      throw Exception("Geçersiz analiz verisi");
    } catch (e) {
      throw Exception("Maç analizi alınamadı: $e");
    }
  }
}