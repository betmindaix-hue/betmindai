import 'package:flutter/material.dart';
import '../../features/subscription/presentation/paywall_page.dart';

class PremiumLockWidget extends StatelessWidget {
  final String message;
  final VoidCallback? onUpgrade;

  const PremiumLockWidget({
    super.key,
    this.message = "Bu özellik sadece Premium kullanıcılar için.",
    this.onUpgrade,
  });

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: Colors.amber.withOpacity(0.15),
                shape: BoxShape.circle,
              ),
              child: const Icon(
                Icons.lock,
                size: 40,
                color: Colors.amber,
              ),
            ),
            const SizedBox(height: 20),
            const Text(
              "Premium Özellik",
              style: TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 10),
            Text(
              message,
              textAlign: TextAlign.center,
              style: const TextStyle(fontSize: 15),
            ),
            const SizedBox(height: 20),
            const Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text("• Günlük yüksek isabetli tahminler"),
                Text("• Value bet analizleri"),
                Text("• Canlı AI önerileri"),
                Text("• Bankroll optimizasyonu"),
              ],
            ),
            const SizedBox(height: 24),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                style: ElevatedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                ),
                onPressed: () async {
                  if (onUpgrade != null) {
                    onUpgrade!();
                    return;
                  }

                  final result = await Navigator.push<bool>(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const PaywallPage(),
                    ),
                  );

                  if (result == true && context.mounted) {
                    Navigator.pop(context, true);
                  }
                },
                child: const Text(
                  "Premium'a Geç",
                  style: TextStyle(fontSize: 16),
                ),
              ),
            ),
            const SizedBox(height: 12),
            const Text(
              "Sınırlı süre: %50 indirim aktif",
              style: TextStyle(
                color: Colors.red,
                fontSize: 13,
              ),
            ),
          ],
        ),
      ),
    );
  }
}