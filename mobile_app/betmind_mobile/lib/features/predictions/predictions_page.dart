import 'package:flutter/material.dart';

import 'data/prediction_service.dart';
import 'prediction_model.dart';
import '../../core/services/premium_guard.dart';
import '../../shared/widgets/premium_lock_widget.dart';
import '../coupon/coupon_model.dart';
import '../coupon/coupon_page.dart';
import '../coupon/data/coupon_service.dart';

class PredictionsPage extends StatefulWidget {
  const PredictionsPage({super.key});

  @override
  State<PredictionsPage> createState() => _PredictionsPageState();
}

class _PredictionsPageState extends State<PredictionsPage> {
  bool loading = true;
  bool isPremium = false;
  List<PredictionModel> predictions = [];
  String? error;

  @override
  void initState() {
    super.initState();
    init();
  }

  Future<void> init() async {
    final premium = await PremiumGuard.isPremium();

    if (!mounted) return;

    setState(() {
      isPremium = premium;
    });

    await loadPredictions();
  }

  Future<void> loadPredictions() async {
    if (!mounted) return;

    setState(() {
      loading = true;
      error = null;
    });

    try {
      final data = await PredictionService.getPredictions();

      if (!mounted) return;

      setState(() {
        predictions = data
            .whereType<Map>()
            .map((e) => PredictionModel.fromJson(Map<String, dynamic>.from(e)))
            .toList();
        loading = false;
      });
    } catch (e) {
      if (!mounted) return;

      setState(() {
        loading = false;
        error = e.toString().replaceFirst('Exception: ', '');
      });
    }
  }

  Color _getConfidenceColor(int confidence) {
    if (confidence >= 75) return Colors.green;
    if (confidence >= 60) return Colors.orange;
    return Colors.red;
  }

  String _marketText(String market) {
    switch (market) {
      case "home_win":
        return "Ev Sahibi";
      case "draw":
        return "Beraberlik";
      case "away_win":
        return "Deplasman";
      default:
        return market;
    }
  }

  BetRecommendation? _getBestBet(PredictionModel prediction) {
    if (prediction.recommendations.isEmpty) return null;

    final sorted = List<BetRecommendation>.from(prediction.recommendations)
      ..sort((a, b) => b.edge.compareTo(a.edge));

    return sorted.first;
  }

  void _openCouponBuilder() {
    if (predictions.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text("Kupon oluşturmak için tahmin bulunamadı."),
        ),
      );
      return;
    }

    final CouponModel coupon = CouponService.buildCoupon(
      predictions.map((e) => {
            "fixture_id": e.fixtureId,
            "home_team": e.homeTeam,
            "away_team": e.awayTeam,
            "prediction": {
              "prediction_text": e.prediction.predictionText,
              "confidence_score": e.prediction.confidenceScore,
              "risk_level": e.prediction.riskLevel,
            },
            "bet_recommendations": e.recommendations
                .map(
                  (r) => {
                    "market": r.market,
                    "probability": r.probability,
                    "odds": r.odds,
                    "stake": r.stake,
                    "edge": r.edge,
                    "confidence": r.confidence,
                  },
                )
                .toList(),
          }).toList(),
    );

    if (coupon.items.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text("Kupon için uygun bahis bulunamadı."),
        ),
      );
      return;
    }

    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => CouponPage(coupon: coupon),
      ),
    );
  }

  Widget _buildBetRecommendationCard(PredictionModel predictionModel) {
    final best = _getBestBet(predictionModel);

    return Card(
      margin: const EdgeInsets.symmetric(vertical: 8),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              "${predictionModel.homeTeam} vs ${predictionModel.awayTeam}",
              style: const TextStyle(
                fontWeight: FontWeight.bold,
                fontSize: 16,
              ),
            ),
            const SizedBox(height: 10),
            Text(
              "Prediction: ${predictionModel.prediction.predictionText}",
              style: TextStyle(
                fontWeight: FontWeight.w600,
                color: _getConfidenceColor(
                  predictionModel.prediction.confidenceScore,
                ),
              ),
            ),
            Text(
              "Confidence: ${predictionModel.prediction.confidenceScore}%",
            ),
            const SizedBox(height: 10),
            if (best != null) ...[
              const Divider(),
              const SizedBox(height: 6),
              Text(
                "Önerilen Bahis",
                style: TextStyle(
                  fontWeight: FontWeight.bold,
                  color: Colors.blue.shade700,
                ),
              ),
              const SizedBox(height: 8),
              Text("Market: ${_marketText(best.market)}"),
              Text("Oran: ${best.odds.toStringAsFixed(2)}"),
              if (!isPremium) ...[
                const SizedBox(height: 8),
                ElevatedButton(
                  onPressed: () async {
                    final unlocked =
                        await PremiumGuard.requirePremium(context);

                    if (unlocked) {
                      await init();
                    }
                  },
                  child: const Text("Detayları aç (Premium)"),
                ),
              ],
              if (isPremium) ...[
                Text(
                  "Olasılık: %${(best.probability * 100).toStringAsFixed(1)}",
                ),
                Text(
                  "Edge: %${(best.edge * 100).toStringAsFixed(1)}",
                ),
                const SizedBox(height: 8),
                Text(
                  "💰 ${best.stake.toStringAsFixed(0)} ₺ bas",
                  style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    color: Colors.green,
                  ),
                ),
              ],
            ] else ...[
              const Divider(),
              const SizedBox(height: 6),
              const Text("Uygun bahis bulunamadı"),
            ],
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (loading) {
      return Scaffold(
        appBar: AppBar(title: const Text("AI Predictions")),
        body: const Center(child: CircularProgressIndicator()),
      );
    }

    if (error != null) {
      return Scaffold(
        appBar: AppBar(
          title: const Text("AI Predictions"),
          actions: [
            IconButton(
              icon: const Icon(Icons.refresh),
              onPressed: loadPredictions,
            ),
          ],
        ),
        body: Center(child: Text(error!)),
      );
    }

    return Scaffold(
      appBar: AppBar(
        title: const Text("AI Predictions"),
        actions: [
          IconButton(
            icon: const Icon(Icons.auto_awesome),
            onPressed: _openCouponBuilder,
          ),
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: loadPredictions,
          ),
        ],
      ),
      body: !isPremium && predictions.isEmpty
          ? const PremiumLockWidget(
              message: "Daha fazla tahmin ve bahis önerisi için Premium'a geç",
            )
          : RefreshIndicator(
              onRefresh: loadPredictions,
              child: ListView.builder(
                padding: const EdgeInsets.all(16),
                itemCount: predictions.length,
                itemBuilder: (context, index) {
                  return _buildBetRecommendationCard(predictions[index]);
                },
              ),
            ),
    );
  }
}