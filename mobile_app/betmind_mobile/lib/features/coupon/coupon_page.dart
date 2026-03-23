import 'package:flutter/material.dart';

import 'coupon_model.dart';

class CouponPage extends StatelessWidget {
  final CouponModel? coupon;

  const CouponPage({super.key, this.coupon});

  @override
  Widget build(BuildContext context) {
    final currentCoupon = coupon;

    return Scaffold(
      appBar: AppBar(title: const Text("AI Kupon")),
      body: currentCoupon == null || currentCoupon.items.isEmpty
          ? const Center(
              child: Padding(
                padding: EdgeInsets.all(24),
                child: Text(
                  "Henüz oluşturulmuş aktif kupon yok.",
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 16),
                ),
              ),
            )
          : Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  ...currentCoupon.items.map(
                    (item) => ListTile(
                      title: Text(item.match),
                      subtitle: Text(item.market),
                      trailing: Text(item.odd.toStringAsFixed(2)),
                    ),
                  ),
                  const Divider(),
                  Text(
                    "Toplam Oran: ${currentCoupon.totalOdds.toStringAsFixed(2)}",
                  ),
                  Text("Stake: ${currentCoupon.stake.toStringAsFixed(2)} ₺"),
                  Text(
                    "Potansiyel Kazanç: ${(currentCoupon.totalOdds * currentCoupon.stake).toStringAsFixed(2)} ₺",
                    style: const TextStyle(
                      fontWeight: FontWeight.bold,
                      color: Colors.green,
                    ),
                  ),
                ],
              ),
            ),
    );
  }
}