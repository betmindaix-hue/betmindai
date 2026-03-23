import 'package:flutter/material.dart';

import '../../core/api/api_service.dart';
import '../../core/config/api_config.dart';
import '../predictions/prediction_model.dart';

class LivePage extends StatefulWidget {
  const LivePage({super.key});

  @override
  State<LivePage> createState() => _LivePageState();
}

class _LivePageState extends State<LivePage> {
  bool loading = true;
  String? error;
  List<PredictionModel> livePredictions = [];

  @override
  void initState() {
    super.initState();
    loadLivePredictions();
  }

  Future<void> loadLivePredictions() async {
    setState(() {
      loading = true;
      error = null;
    });

    try {
      final response =
          await ApiService.get(ApiConfig.livePredictions);

      if (response is List) {
        livePredictions = response
            .whereType<Map>()
            .map((e) => PredictionModel.fromJson(
                Map<String, dynamic>.from(e)))
            .toList();
      }

      setState(() => loading = false);
    } catch (e) {
      setState(() {
        loading = false;
        error = e.toString();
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

    return RefreshIndicator(
      onRefresh: loadLivePredictions,
      child: ListView.builder(
        itemCount: livePredictions.length,
        itemBuilder: (context, index) {
          final item = livePredictions[index];

          return ListTile(
            title: Text("${item.homeTeam} vs ${item.awayTeam}"),
            subtitle: Text(item.prediction.predictionText),
            trailing: Text("${item.prediction.confidenceScore}%"),
          );
        },
      ),
    );
  }
}