import 'package:flutter/material.dart';
import '../../core/api/api_service.dart';

import '../auth/auth_page.dart';
import '../auth/auth_service.dart';

import '../predictions/predictions_page.dart';
import '../coupon/coupon_page.dart';
import '../live/live_page.dart';
import '../bankroll/bankroll_page.dart';
import '../performance/performance_page.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  late Future<List<dynamic>> predictionsFuture;
  late Future<Map<String, dynamic>> couponFuture;
  late Future<List<dynamic>> liveMatchesFuture;

  @override
  void initState() {
    super.initState();
    predictionsFuture = _fetchPredictions();
    couponFuture = _fetchCoupon();
    liveMatchesFuture = _fetchLiveMatches();
  }

  Future<List<dynamic>> _fetchPredictions() async {
    try {
      final data = await ApiService.get("/predictions");
      if (data is List) return data;
    } catch (_) {}
    return [];
  }

  Future<Map<String, dynamic>> _fetchCoupon() async {
    try {
      final data = await ApiService.get("/coupons/daily");
      if (data is Map<String, dynamic>) return data;
    } catch (_) {}
    return {};
  }

  Future<List<dynamic>> _fetchLiveMatches() async {
    try {
      final data = await ApiService.get("/live/matches");
      if (data is List) return data;
    } catch (_) {}
    return [];
  }

  Future<void> _refreshData() async {
    setState(() {
      predictionsFuture = _fetchPredictions();
      couponFuture = _fetchCoupon();
      liveMatchesFuture = _fetchLiveMatches();
    });
  }

  Future<void> _logout() async {
    await AuthService.logout();

    if (!mounted) return;

    Navigator.pushAndRemoveUntil(
      context,
      MaterialPageRoute(builder: (_) => const AuthPage()),
      (route) => false,
    );
  }

  void openPredictions() {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (_) => const PredictionsPage()),
    );
  }

  void openCoupon() {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (_) => const CouponPage()),
    );
  }

  void openLive() {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (_) => const LivePage()),
    );
  }

  void openBankroll() {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (_) => const BankrollPage()),
    );
  }

  void openPerformance() {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (_) => const PerformancePage()),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("BetMind AI"),
        centerTitle: true,
        actions: [
          IconButton(
            tooltip: "Çıkış Yap",
            onPressed: _logout,
            icon: const Icon(Icons.logout),
          ),
        ],
      ),
      body: RefreshIndicator(
        onRefresh: _refreshData,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            FutureBuilder<List<dynamic>>(
              future: predictionsFuture,
              builder: (context, snapshot) {
                final count = snapshot.data?.length ?? 0;

                return _SummaryCard(
                  title: "🔥 Günün Tahminleri",
                  subtitle: "$count AI tahmini hazır",
                  icon: Icons.analytics,
                  onTap: openPredictions,
                );
              },
            ),
            const SizedBox(height: 12),
            FutureBuilder<Map<String, dynamic>>(
              future: couponFuture,
              builder: (context, snapshot) {
                final coupon = snapshot.data ?? {};

                final matchCount = coupon["match_count"] ?? 0;
                final avgConfidence = coupon["average_confidence"] ?? 0;

                return _SummaryCard(
                  title: "🎟 Günün Kuponu",
                  subtitle: "$matchCount maç • Ortalama güven %$avgConfidence",
                  icon: Icons.confirmation_number,
                  onTap: openCoupon,
                );
              },
            ),
            const SizedBox(height: 12),
            FutureBuilder<List<dynamic>>(
              future: liveMatchesFuture,
              builder: (context, snapshot) {
                final count = snapshot.data?.length ?? 0;

                return _SummaryCard(
                  title: "⚡ Canlı Maçlar",
                  subtitle: "$count canlı maç",
                  icon: Icons.live_tv,
                  onTap: openLive,
                );
              },
            ),
            const SizedBox(height: 12),
            _SummaryCard(
              title: "💰 Bankroll Yönetimi",
              subtitle: "AI stake önerileri",
              icon: Icons.account_balance_wallet,
              onTap: openBankroll,
            ),
            const SizedBox(height: 12),
            _SummaryCard(
              title: "📈 AI Performans Paneli",
              subtitle: "Confidence, risk ve value dağılımı",
              icon: Icons.show_chart,
              onTap: openPerformance,
            ),
          ],
        ),
      ),
    );
  }
}

class _SummaryCard extends StatelessWidget {
  final String title;
  final String subtitle;
  final IconData icon;
  final VoidCallback onTap;

  const _SummaryCard({
    required this.title,
    required this.subtitle,
    required this.icon,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        onTap: onTap,
        contentPadding: const EdgeInsets.all(16),
        leading: Icon(icon, size: 32),
        title: Text(title),
        subtitle: Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Text(subtitle),
        ),
        trailing: const Icon(Icons.arrow_forward_ios),
      ),
    );
  }
}