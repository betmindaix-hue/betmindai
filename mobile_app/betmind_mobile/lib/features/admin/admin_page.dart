import 'package:flutter/material.dart';
import '../../core/api/api_service.dart';

class AdminPage extends StatefulWidget {
  const AdminPage({super.key});

  @override
  State<AdminPage> createState() => _AdminPageState();
}

class _AdminPageState extends State<AdminPage> {
  bool loading = true;
  Map<String, dynamic>? data;
  String? error;

  @override
  void initState() {
    super.initState();
    loadData();
  }

  Future<void> loadData() async {
    setState(() {
      loading = true;
      error = null;
    });

    try {
      final response = await ApiService.get("/analytics/summary");

      setState(() {
        data = response;
        loading = false;
      });
    } catch (e) {
      setState(() {
        error = e.toString();
        loading = false;
      });
    }
  }

  Widget _metric(String title, dynamic value) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Text(title, style: const TextStyle(fontSize: 14)),
            const SizedBox(height: 8),
            Text(
              value.toString(),
              style: const TextStyle(
                fontSize: 22,
                fontWeight: FontWeight.bold,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _variantBox(String name, int value) {
    return Expanded(
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              Text("Variant $name"),
              const SizedBox(height: 8),
              Text(
                value.toString(),
                style: const TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  double _calculateConversion() {
    final views = data?["total_views"] ?? 0;
    final purchases = data?["total_purchases"] ?? 0;

    if (views == 0) return 0;

    return (purchases / views) * 100;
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
        appBar: AppBar(title: const Text("Admin")),
        body: Center(child: Text(error!)),
      );
    }

    final variants = Map<String, dynamic>.from(data?["variants"] ?? {});

    return Scaffold(
      appBar: AppBar(
        title: const Text("Admin Dashboard"),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: loadData,
          ),
        ],
      ),
      body: RefreshIndicator(
        onRefresh: loadData,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            // 🔥 METRICS
            Row(
              children: [
                Expanded(
                  child: _metric("Events", data?["total_events"] ?? 0),
                ),
                Expanded(
                  child: _metric("Views", data?["total_views"] ?? 0),
                ),
              ],
            ),

            Row(
              children: [
                Expanded(
                  child: _metric(
                    "Purchases",
                    data?["total_purchases"] ?? 0,
                  ),
                ),
                Expanded(
                  child: _metric(
                    "Conversion %",
                    _calculateConversion().toStringAsFixed(2),
                  ),
                ),
              ],
            ),

            const SizedBox(height: 20),

            // 🔥 VARIANTS
            const Text(
              "A/B Test",
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 10),

            Row(
              children: [
                _variantBox("A", variants["A"] ?? 0),
                _variantBox("B", variants["B"] ?? 0),
              ],
            ),

            const SizedBox(height: 30),

            // 🔥 INSIGHT
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Text(
                  _calculateConversion() > 5
                      ? "🚀 Sistem iyi performans gösteriyor"
                      : "⚠️ Conversion düşük, paywall optimize edilmeli",
                  textAlign: TextAlign.center,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}