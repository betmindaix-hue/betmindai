class MatchProbabilities {
  final double homeWin;
  final double draw;
  final double awayWin;

  MatchProbabilities({
    required this.homeWin,
    required this.draw,
    required this.awayWin,
  });

  factory MatchProbabilities.fromJson(Map<String, dynamic> json) {
    return MatchProbabilities(
      homeWin: _toDouble(
        json["home_win"] ?? json["home_win_probability"],
      ),
      draw: _toDouble(
        json["draw"] ?? json["draw_probability"],
      ),
      awayWin: _toDouble(
        json["away_win"] ?? json["away_win_probability"],
      ),
    );
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0;
  }
}

class MatchOdds {
  final double main;
  final double homeWin;
  final double draw;
  final double awayWin;

  MatchOdds({
    required this.main,
    required this.homeWin,
    required this.draw,
    required this.awayWin,
  });

  factory MatchOdds.fromJson(Map<String, dynamic> json) {
    return MatchOdds(
      main: _toDouble(json["main"]),
      homeWin: _toDouble(json["home_win"]),
      draw: _toDouble(json["draw"]),
      awayWin: _toDouble(json["away_win"]),
    );
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0;
  }
}

class MatchForm {
  final List<String> home;
  final List<String> away;

  MatchForm({
    required this.home,
    required this.away,
  });

  factory MatchForm.fromJson(Map<String, dynamic> json) {
    return MatchForm(
      home: (json["home"] as List<dynamic>? ?? [])
          .map((e) => e.toString())
          .toList(),
      away: (json["away"] as List<dynamic>? ?? [])
          .map((e) => e.toString())
          .toList(),
    );
  }
}

class MatchAnalysisResultModel {
  final int fixtureId;
  final String homeTeam;
  final String awayTeam;
  final String predictionText;
  final int confidenceScore;
  final String riskLevel;
  final MatchProbabilities? probabilities;
  final Map<String, dynamic>? odds;

  MatchAnalysisResultModel({
    required this.fixtureId,
    required this.homeTeam,
    required this.awayTeam,
    required this.predictionText,
    required this.confidenceScore,
    required this.riskLevel,
    required this.probabilities,
    required this.odds,
  });

  factory MatchAnalysisResultModel.fromJson(Map<String, dynamic> json) {
    final prediction = json["prediction"] is Map<String, dynamic>
        ? json["prediction"] as Map<String, dynamic>
        : <String, dynamic>{};

    return MatchAnalysisResultModel(
      fixtureId: _toInt(json["fixture_id"]),
      homeTeam: json["home_team"]?.toString() ?? "",
      awayTeam: json["away_team"]?.toString() ?? "",
      predictionText: prediction["prediction_text"]?.toString() ?? "",
      confidenceScore: _toInt(prediction["confidence_score"]),
      riskLevel: prediction["risk_level"]?.toString() ?? "medium",
      probabilities: json["probabilities"] is Map<String, dynamic>
          ? MatchProbabilities.fromJson(
              json["probabilities"] as Map<String, dynamic>,
            )
          : null,
      odds: json["odds"] is Map
          ? Map<String, dynamic>.from(json["odds"])
          : null,
    );
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }
}