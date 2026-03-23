import 'package:flutter/material.dart';

import '../../features/auth/auth_service.dart';
import '../../features/subscription/presentation/paywall_page.dart';

class PremiumGuard {
  // =========================
  // SYNC CHECK
  // =========================
  static bool get isPremiumUser {
    final user = AuthService.currentUser;

    if (user == null) return false;

    return user.isPremium || user.isVip;
  }

  // =========================
  // ASYNC CHECK (FIX)
  // =========================
  static Future<bool> isPremium() async {
    final user = await AuthService.getCurrentUser();
    if (user == null) return false;

    return user.isPremium || user.isVip;
  }

  // =========================
  // SIMPLE CHECK
  // =========================
  static bool check() {
    return isPremiumUser;
  }

  // =========================
  // REQUIRE WITHOUT UI
  // =========================
  static void requirePremiumSync() {
    if (!isPremiumUser) {
      throw Exception('Premium subscription required');
    }
  }

  // =========================
  // REQUIRE WITH UI (FIX)
  // =========================
  static Future<bool> requirePremium(BuildContext context) async {
    final premium = await isPremium();

    if (premium) return true;

    if (!context.mounted) return false;

    await Navigator.of(context).push(
      MaterialPageRoute(
        builder: (_) => const PaywallPage(),
      ),
    );

    return isPremiumUser;
  }

  // =========================
  // BACKWARD COMPATIBILITY
  // =========================
  static Future<bool> requirePremiumAccess(BuildContext context) async {
    return requirePremium(context);
  }
}
