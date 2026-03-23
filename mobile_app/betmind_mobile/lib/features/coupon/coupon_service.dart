import '../../../core/api/api_service.dart';
import '../../../core/config/api_config.dart';
import '../coupon_model.dart';
import '../../predictions/prediction_model.dart';

class CouponService {
  static Future<List<dynamic>> getCoupons() async {
    final response = await ApiService.get(ApiConfig.coupons);

    if (response is List) {
      return response;
    }

    if (response is Map<String, dynamic>) {
      final data = response["data"] ?? response["items"];
      if (data is List) {
        return data;
      }
    }

    return [];
  }

  static Future<void> createCoupon({
    required String name,
    required List<CouponItem> items,
    required double totalOdds,
    required double averageConfidence,
  }) async {
    final payload = {
      "name": name,
      "items": items.map((e) => e.toJson()).toList(),
      "total_odds": totalOdds,
      "average_confidence": averageConfidence,
    };

    await ApiService.post(ApiConfig.coupons, payload);
  }

  static Future<void> deleteCoupon(int id) async {
    await ApiService.delete("${ApiConfig.coupons}/$id");
  }

  static CouponModel buildCoupon(List<PredictionModel> predictions) {
    final items = <CouponItem>[];

    for (final prediction in predictions) {
      if (prediction.recommendations.isEmpty) continue;

      final sortedRecommendations =
          List<BetRecommendation>.from(prediction.recommendations)
            ..sort((a, b) => b.edge.compareTo(a.edge));

      final best = sortedRecommendations.first;

      items.add(
        CouponItem(
          fixtureId: prediction.fixtureId,
          homeTeam: prediction.homeTeam,
          awayTeam: prediction.awayTeam,
          prediction: prediction.prediction.predictionText,
          market: best.market,
          selection: best.market,
          odd: best.odds,
          confidenceScore: prediction.prediction.confidenceScore.toDouble(),
        ),
      );

      if (items.length >= 4) {
        break;
      }
    }

    double totalOdds = 1.0;
    for (final item in items) {
      totalOdds *= item.odd;
    }

    return CouponModel(
      items: items,
      totalOdds: items.isEmpty ? 0.0 : totalOdds,
      stake: 100.0,
    );
  }
}