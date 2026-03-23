class BetRecommendation {
  final String market;
  final double probability;
  final double odds;
  final double stake;
  final double edge;
  final int confidence;

  BetRecommendation({
    required this.market,
    required this.probability,
    required this.odds,
    required this.stake,
    required this.edge,
    required this.confidence,
  });

  factory BetRecommendation.fromJson(Map<String, dynamic> json) {
    return BetRecommendation(
      market: json["market"]?.toString() ?? "",
      probability: _toDouble(json["probability"]),
      odds: _toDouble(json["odds"]),
      stake: _toDouble(json["stake"]),
      edge: _toDouble(json["edge"]),
      confidence: _toInt(json["confidence"]),
    );
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0.0;
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }
}

class PredictionInfo {
  final String predictionText;
  final int confidenceScore;
  final String riskLevel;

  PredictionInfo({
    required this.predictionText,
    required this.confidenceScore,
    required this.riskLevel,
  });

  factory PredictionInfo.fromJson(Map<String, dynamic> json) {
    return PredictionInfo(
      predictionText: json["prediction_text"]?.toString() ?? "",
      confidenceScore: _toInt(json["confidence_score"]),
      riskLevel: json["risk_level"]?.toString() ?? "medium",
    );
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }
}

class PredictionModel {
  final int fixtureId;
  final String homeTeam;
  final String awayTeam;
  final PredictionInfo prediction;
  final Map<String, dynamic> probabilities;
  final Map<String, dynamic> odds;
  final List<BetRecommendation> recommendations;

  PredictionModel({
    required this.fixtureId,
    required this.homeTeam,
    required this.awayTeam,
    required this.prediction,
    required this.probabilities,
    required this.odds,
    required this.recommendations,
  });

  factory PredictionModel.fromJson(Map<String, dynamic> json) {
    final predictionJson = json["prediction"] is Map<String, dynamic>
        ? json["prediction"] as Map<String, dynamic>
        : <String, dynamic>{};

    final rawRecs = json["bet_recommendations"];
    List<BetRecommendation> parsedRecs = [];

    if (rawRecs is List) {
      parsedRecs = rawRecs
          .whereType<Map>()
          .map((e) => BetRecommendation.fromJson(Map<String, dynamic>.from(e)))
          .toList();
    }

    return PredictionModel(
      fixtureId: _toInt(json["fixture_id"]),
      homeTeam: json["home_team"]?.toString() ?? "",
      awayTeam: json["away_team"]?.toString() ?? "",
      prediction: PredictionInfo.fromJson(predictionJson),
      probabilities: json["probabilities"] is Map
          ? Map<String, dynamic>.from(json["probabilities"])
          : <String, dynamic>{},
      odds: json["odds"] is Map
          ? Map<String, dynamic>.from(json["odds"])
          : <String, dynamic>{},
      recommendations: parsedRecs,
    );
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }
}