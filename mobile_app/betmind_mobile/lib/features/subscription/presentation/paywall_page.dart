import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

import '../data/payment_service.dart';
import '../data/subscription_service.dart';

class PaywallPage extends StatefulWidget {
  const PaywallPage({super.key});

  @override
  State<PaywallPage> createState() => _PaywallPageState();
}

class _PaywallPageState extends State<PaywallPage>
    with WidgetsBindingObserver {
  bool loading = false;
  bool checkingPremium = false;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed && !checkingPremium) {
      checkPremiumStatus();
    }
  }

  Future<void> checkPremiumStatus() async {
    if (checkingPremium) return;

    if (mounted) {
      setState(() => checkingPremium = true);
    }

    try {
      await SubscriptionService.refreshUser();
      final isPremium = await SubscriptionService.isPremium();

      if (!mounted) return;

      if (isPremium && Navigator.of(context).canPop()) {
        Navigator.of(context).pop(true);
        return;
      }
    } catch (_) {
      // Sessiz geçiyoruz; kullanıcı uygulamaya geri döndüğünde
      // premium henüz aktif değilse paywall açık kalmalı.
    } finally {
      if (mounted) {
        setState(() => checkingPremium = false);
      }
    }
  }

  Future<void> startPayment() async {
    if (loading) return;

    setState(() => loading = true);

    try {
      final url = await PaymentService.createCheckout();

      final uri = Uri.tryParse(url);
      if (uri == null) {
        throw Exception('Geçersiz ödeme bağlantısı');
      }

      final opened = await launchUrl(
        uri,
        mode: LaunchMode.externalApplication,
      );

      if (!opened) {
        throw Exception('Ödeme sayfası açılamadı');
      }
    } catch (_) {
      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Ödeme başlatılırken bir hata oluştu.'),
        ),
      );
    } finally {
      if (mounted) {
        setState(() => loading = false);
      }
    }
  }

  Widget _feature(String text) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Row(
        children: [
          const Icon(Icons.check_circle, color: Colors.green),
          const SizedBox(width: 10),
          Expanded(child: Text(text)),
        ],
      ),
    );
  }

  Widget _priceBox() {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.amber.withValues(alpha: 0.1),
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: Colors.amber),
      ),
      child: const Column(
        children: [
          Text(
            'Premium Aylık',
            style: TextStyle(fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 6),
          Text(
            '₺99 → ₺49',
            style: TextStyle(
              fontSize: 22,
              fontWeight: FontWeight.bold,
            ),
          ),
          SizedBox(height: 4),
          Text(
            'Sınırlı süre %50 indirim',
            style: TextStyle(color: Colors.red),
          ),
        ],
      ),
    );
  }

  Widget _trustSignals() {
    return const Column(
      children: [
        SizedBox(height: 10),
        Text('✔ 1000+ kullanıcı güveniyor'),
        Text('✔ Günlük aktif tahmin sistemi'),
        Text('✔ Gerçek performans takibi'),
      ],
    );
  }

  @override
  Widget build(BuildContext context) {
    final isBusy = loading || checkingPremium;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Premium'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Kazanmaya Başla 🚀',
              style: TextStyle(
                fontSize: 26,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 10),
            const Text(
              'AI destekli tahminlerle daha akıllı bahis yap',
              style: TextStyle(fontSize: 16),
            ),
            const SizedBox(height: 20),
            _priceBox(),
            const SizedBox(height: 24),
            const Text(
              'Neler kazanırsın?',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 10),
            _feature('Günlük AI tahminleri'),
            _feature('Value bet fırsatları'),
            _feature('Canlı maç analizleri'),
            _feature('Bankroll optimizasyonu'),
            _feature('Gelişmiş istatistikler'),
            const SizedBox(height: 20),
            _trustSignals(),
            const SizedBox(height: 30),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                style: ElevatedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 16),
                ),
                onPressed: isBusy ? null : startPayment,
                child: isBusy
                    ? const SizedBox(
                        height: 20,
                        width: 20,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : const Text(
                        'Premium Satın Al',
                        style: TextStyle(fontSize: 16),
                      ),
              ),
            ),
            const SizedBox(height: 12),
            const Center(
              child: Text(
                'İstediğin zaman iptal edebilirsin',
                style: TextStyle(fontSize: 12, color: Colors.grey),
              ),
            ),
          ],
        ),
      ),
    );
  }
}