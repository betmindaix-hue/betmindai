import '../../../core/api/api_service.dart';

class LeaderboardService {
  static Future<List<Map<String, dynamic>>> getLeaderboard() async {
    final response = await ApiService.get("/leaderboard");

    if (response is List) {
      return response
          .map((e) => Map<String, dynamic>.from(e))
          .toList();
    }

    return [];
  }
}