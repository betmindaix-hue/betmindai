import 'package:flutter/material.dart';

import 'data/bankroll_service.dart';

class BankrollPage extends StatefulWidget {
  const BankrollPage({super.key});

  @override
  State<BankrollPage> createState() => _BankrollPageState();
}

class _BankrollPageState extends State<BankrollPage> {
  final TextEditingController bankrollController =
      TextEditingController(text: "1000");
  final TextEditingController fractionController =
      TextEditingController(text: "0.25");
  final TextEditingController maxBetsController =
      TextEditingController(text: "5");

  bool isLoading = false;
  String? errorMessage;
  Map<String, dynamic>? planData;

  @override
  void dispose() {
    bankrollController.dispose();
    fractionController.dispose();
    maxBetsController.dispose();
    super.dispose();
  }

  Future<void> loadPlan() async {
    final bankroll = double.tryParse(bankrollController.text.trim());
    final fraction = double.tryParse(fractionController.text.trim()) ?? 0.25;
    final maxBets = int.tryParse(maxBetsController.text.trim()) ?? 5;

    if (bankroll == null || bankroll <= 0) {
      setState(() {
        errorMessage = "Geçerli bir bankroll gir.";
      });
      return;
    }

    setState(() {
      isLoading = true;
      errorMessage = null;
    });

    try {
      final response = await BankrollService.getDailyPlan(
        bankroll: bankroll,
        fraction: fraction,
        maxBets: maxBets,
      );

      if (!mounted) return;

      setState(() {
        planData = response;
        isLoading = false;
      });
    } catch (e) {
      if (!mounted) return;

      setState(() {
        errorMessage = "Hata: $e";
        isLoading = false;
      });
    }
  }

  Color stakeColor(double pct) {
    if (pct >= 5) return Colors.red;
    if (pct >= 2) return Colors.orange;
    return Colors.green;
  }

  Color edgeColor(double edge) {
    if (edge >= 0.10) return Colors.green;
    if (edge >= 0.05) return Colors.orange;
    return Colors.grey;
  }

  String fmt(dynamic value, {int digits = 2}) {
    if (value is num) return value.toStringAsFixed(digits);
    final parsed = double.tryParse(value?.toString() ?? "");
    if (parsed == null) return "-";
    return parsed.toStringAsFixed(digits);
  }

  Widget _buildSummaryCard() {
    final bankroll = planData?["bankroll"];
    final betCount = planData?["bet_count"];
    final totalStake = planData?["total_stake"];
    final totalStakePct = planData?["total_stake_pct"];

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        boxShadow: const [
          BoxShadow(
            blurRadius: 8,
            color: Colors.black12,
            offset: Offset(0, 2),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            "Günlük Plan Özeti",
            style: TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.bold,
            ),
          ),
          const SizedBox(height: 14),
          Text("Bankroll: ${fmt(bankroll)}"),
          Text("Bahis Sayısı: ${betCount ?? 0}"),
          Text("Toplam Stake: ${fmt(totalStake)}"),
          Text("Toplam Stake %: ${fmt(totalStakePct)}"),
        ],
      ),
    );
  }

  Widget _buildBetCard(Map<String, dynamic> bet) {
    final home = bet["home_team"]?.toString() ?? "-";
    final away = bet["away_team"]?.toString() ?? "-";
    final marketText = bet["market_text"]?.toString() ?? "-";
    final odd = bet["odd"];
    final edge = (bet["edge"] as num?)?.toDouble() ?? 0.0;
    final stake = bet["recommended_stake"];
    final stakePct = (bet["recommended_stake_pct"] as num?)?.toDouble() ?? 0.0;
    final confidence = bet["confidence_score"]?.toString() ?? "-";
    final risk = bet["risk_level"]?.toString() ?? "-";

    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: Colors.grey.shade300),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            "$home vs $away",
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.bold,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            marketText,
            style: const TextStyle(
              fontWeight: FontWeight.w600,
            ),
          ),
          const SizedBox(height: 12),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: [
              _metricChip("Oran", fmt(odd), Colors.blue),
              _metricChip("Edge", "${fmt(edge * 100)}%", edgeColor(edge)),
              _metricChip("Stake", fmt(stake), stakeColor(stakePct)),
              _metricChip("Stake %", "${fmt(stakePct)}%", stakeColor(stakePct)),
              _metricChip("Confidence", "$confidence%", Colors.deepPurple),
              _metricChip("Risk", risk, Colors.teal),
            ],
          ),
        ],
      ),
    );
  }

  Widget _metricChip(String title, String value, Color color) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: color.withOpacity(0.08),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: color.withOpacity(0.25),
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: const TextStyle(
              fontSize: 12,
              color: Colors.grey,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            value,
            style: TextStyle(
              fontWeight: FontWeight.bold,
              color: color,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildInputCard() {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        boxShadow: const [
          BoxShadow(
            blurRadius: 8,
            color: Colors.black12,
            offset: Offset(0, 2),
          ),
        ],
      ),
      child: Column(
        children: [
          TextField(
            controller: bankrollController,
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            decoration: const InputDecoration(
              labelText: "Bankroll",
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: fractionController,
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            decoration: const InputDecoration(
              labelText: "Kelly Fraction",
              hintText: "0.25",
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: maxBetsController,
            keyboardType: TextInputType.number,
            decoration: const InputDecoration(
              labelText: "Maksimum Bahis",
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 14),
          SizedBox(
            width: double.infinity,
            child: ElevatedButton.icon(
              onPressed: isLoading ? null : loadPlan,
              icon: const Icon(Icons.auto_graph),
              label: const Text("Bankroll Planı Oluştur"),
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final bets = (planData?["bets"] as List?) ?? [];

    return Scaffold(
      appBar: AppBar(
        title: const Text("Bankroll Yönetimi"),
      ),
      backgroundColor: const Color(0xFFF5F5F5),
      body: RefreshIndicator(
        onRefresh: loadPlan,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            _buildInputCard(),
            const SizedBox(height: 18),
            if (isLoading)
              const Padding(
                padding: EdgeInsets.only(top: 40),
                child: Center(
                  child: CircularProgressIndicator(),
                ),
              )
            else if (errorMessage != null)
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: Colors.red.shade50,
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: Colors.red.shade200),
                ),
                child: Text(
                  errorMessage!,
                  style: TextStyle(color: Colors.red.shade700),
                ),
              )
            else if (planData != null) ...[
              _buildSummaryCard(),
              const SizedBox(height: 18),
              const Text(
                "Önerilen Bahisler",
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 12),
              if (bets.isEmpty)
                Container(
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: const Text(
                    "Bugün stake önerisi çıkan bahis bulunamadı.",
                  ),
                )
              else
                ...bets.map(
                  (bet) => _buildBetCard(
                    Map<String, dynamic>.from(bet),
                  ),
                ),
            ]
          ],
        ),
      ),
    );
  }
}