class CouponItem {
  final int fixtureId;
  final String homeTeam;
  final String awayTeam;
  final String prediction;
  final String market;
  final String selection;
  final double odd;
  final double confidenceScore;

  const CouponItem({
    required this.fixtureId,
    required this.homeTeam,
    required this.awayTeam,
    required this.prediction,
    required this.market,
    required this.selection,
    required this.odd,
    required this.confidenceScore,
  });

  String get match => "$homeTeam vs $awayTeam";
  double get odds => odd;

  String get uniqueKey {
    return "${fixtureId}_${homeTeam}_${awayTeam}_${market}_$selection";
  }

  Map<String, dynamic> toJson() {
    return {
      "fixture_id": fixtureId,
      "home_team": homeTeam,
      "away_team": awayTeam,
      "prediction": prediction,
      "market": market,
      "selection": selection,
      "odd": odd,
      "confidence_score": confidenceScore,
    };
  }

  factory CouponItem.fromJson(Map<String, dynamic> json) {
    return CouponItem(
      fixtureId: _toInt(json["fixture_id"]),
      homeTeam: json["home_team"]?.toString() ?? "",
      awayTeam: json["away_team"]?.toString() ?? "",
      prediction: json["prediction"]?.toString() ??
          json["prediction_text"]?.toString() ??
          "",
      market: json["market"]?.toString() ?? "",
      selection: json["selection"]?.toString() ??
          json["selection_code"]?.toString() ??
          "",
      odd: _toDouble(json["odd"] ?? json["odds"]),
      confidenceScore: _toDouble(
        json["confidence_score"] ?? json["confidence"],
      ),
    );
  }

  factory CouponItem.fromBackendJson(Map<String, dynamic> json) {
    return CouponItem(
      fixtureId: _toInt(json["fixture_id"]),
      homeTeam: json["home_team"]?.toString() ?? "",
      awayTeam: json["away_team"]?.toString() ?? "",
      prediction: json["prediction"]?.toString() ??
          json["prediction_text"]?.toString() ??
          "",
      market: json["market"]?.toString() ??
          json["market_text"]?.toString() ??
          "",
      selection: json["selection"]?.toString() ??
          json["selection_code"]?.toString() ??
          "",
      odd: _toDouble(json["odd"] ?? json["odds"]),
      confidenceScore: _toDouble(
        json["confidence_score"] ?? json["confidence"],
      ),
    );
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0.0;
  }
}

class CouponModel {
  final List<CouponItem> items;
  final double totalOdds;
  final double stake;

  const CouponModel({
    required this.items,
    required this.totalOdds,
    required this.stake,
  });

  double get odd => totalOdds;

  int get confidenceScore {
    if (items.isEmpty) return 0;

    final total = items.fold<double>(
      0,
      (sum, item) => sum + item.confidenceScore,
    );

    return (total / items.length).round();
  }

  String get uniqueKey {
    if (items.isEmpty) return "empty_coupon";
    return items.map((e) => e.uniqueKey).join("|");
  }

  Map<String, dynamic> toJson() {
    return {
      "items": items.map((e) => e.toJson()).toList(),
      "total_odds": totalOdds,
      "stake": stake,
    };
  }

  factory CouponModel.fromJson(Map<String, dynamic> json) {
    final rawItems = (json["items"] as List?) ?? [];

    final parsedItems = rawItems
        .whereType<Map>()
        .map((e) => CouponItem.fromJson(Map<String, dynamic>.from(e)))
        .toList();

    return CouponModel(
      items: parsedItems,
      totalOdds: _toDouble(json["total_odds"] ?? json["totalOdds"]),
      stake: _toDouble(json["stake"]),
    );
  }

  factory CouponModel.fromBackendJson(Map<String, dynamic> json) {
    final rawItems = (json["items"] as List?) ?? [];

    final parsedItems = rawItems
        .whereType<Map>()
        .map((e) => CouponItem.fromBackendJson(Map<String, dynamic>.from(e)))
        .toList();

    return CouponModel(
      items: parsedItems,
      totalOdds: _toDouble(json["total_odds"] ?? json["totalOdds"]),
      stake: _toDouble(json["stake"]),
    );
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0.0;
  }
}