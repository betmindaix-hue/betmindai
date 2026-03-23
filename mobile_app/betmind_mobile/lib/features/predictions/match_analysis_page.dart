import 'package:flutter/material.dart';

import 'data/match_analysis_service.dart';
import 'match_analysis_result_model.dart';

class MatchAnalysisPage extends StatefulWidget {
  final String homeTeam;
  final String awayTeam;

  const MatchAnalysisPage({
    super.key,
    required this.homeTeam,
    required this.awayTeam,
  });

  @override
  State<MatchAnalysisPage> createState() =>
      _MatchAnalysisPageState();
}

class _MatchAnalysisPageState
    extends State<MatchAnalysisPage> {
  bool loading = true;
  String? error;
  MatchAnalysisResultModel? result;

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() async {
    try {
      final data = await MatchAnalysisService.getMatchAnalysis(
        widget.homeTeam,
        widget.awayTeam,
      );

      result = MatchAnalysisResultModel.fromJson(data);

      setState(() => loading = false);
    } catch (e) {
      setState(() {
        error = e.toString();
        loading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    if (loading) {
      return const Scaffold(
        body: Center(child: CircularProgressIndicator()),
      );
    }

    if (error != null) {
      return Scaffold(
        body: Center(child: Text(error!)),
      );
    }

    return Scaffold(
      appBar: AppBar(
        title: Text(
            "${widget.homeTeam} vs ${widget.awayTeam}"),
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Text(
              result!.predictionText,
              style: const TextStyle(
                  fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 10),
            Text("Confidence: ${result!.confidenceScore}%"),
            const SizedBox(height: 20),
            if (result!.probabilities != null) ...[
              Text(
                  "Home: ${(result!.probabilities!.homeWin * 100).toStringAsFixed(1)}%"),
              Text(
                  "Draw: ${(result!.probabilities!.draw * 100).toStringAsFixed(1)}%"),
              Text(
                  "Away: ${(result!.probabilities!.awayWin * 100).toStringAsFixed(1)}%"),
            ],
          ],
        ),
      ),
    );
  }
}