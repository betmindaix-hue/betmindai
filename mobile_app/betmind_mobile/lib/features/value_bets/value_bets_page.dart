import 'package:flutter/material.dart';

import '../../core/api/api_service.dart';
import '../../core/config/api_config.dart';
import '../predictions/prediction_model.dart';

class ValueBetsPage extends StatefulWidget {
  const ValueBetsPage({super.key});

  @override
  State<ValueBetsPage> createState() => _ValueBetsPageState();
}

class _ValueBetsPageState extends State<ValueBetsPage> {
  bool loading = true;
  List<PredictionModel> bets = [];
  String? error;

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() async {
    try {
      final response =
          await ApiService.get(ApiConfig.valueBets);

      if (response is List) {
        bets = response
            .whereType<Map>()
            .map((e) => PredictionModel.fromJson(
                Map<String, dynamic>.from(e)))
            .toList();
      }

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
      return const Center(child: CircularProgressIndicator());
    }

    if (error != null) {
      return Center(child: Text(error!));
    }

    return ListView.builder(
      itemCount: bets.length,
      itemBuilder: (context, index) {
        final p = bets[index];

        final best = p.recommendations.isNotEmpty
            ? p.recommendations.first
            : null;

        return Card(
          child: ListTile(
            title: Text("${p.homeTeam} vs ${p.awayTeam}"),
            subtitle: Text(
                "Edge: ${(best?.edge ?? 0 * 100).toStringAsFixed(2)}%"),
            trailing:
                Text("${p.prediction.confidenceScore}%"),
          ),
        );
      },
    );
  }
}