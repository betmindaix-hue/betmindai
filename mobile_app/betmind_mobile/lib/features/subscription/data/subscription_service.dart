import 'dart:math';
import 'package:shared_preferences/shared_preferences.dart';

import '../../auth/auth_service.dart';
import '../../auth/domain/user_model.dart';

class SubscriptionService {
  static UserModel? _currentUser;

  static DateTime? _lastFetch;
  static const Duration _cacheTTL = Duration(seconds: 30);

  static const String _variantKey = "ab_variant";

  static bool _isCacheValid() {
    if (_currentUser == null) return false;
    if (_lastFetch == null) return false;

    return DateTime.now().difference(_lastFetch!) < _cacheTTL;
  }

  static Future<UserModel?> getUser({bool forceRefresh = false}) async {
    if (!forceRefresh && _isCacheValid()) {
      return _currentUser;
    }

    try {
      final user = await AuthService.getCurrentUser();

      if (user == null) {
        _currentUser = null;
        AuthService.currentUser = null;
        return null;
      }

      _currentUser = user;
      _lastFetch = DateTime.now();
      AuthService.currentUser = user;

      return user;
    } catch (_) {
      _currentUser = null;
      AuthService.currentUser = null;
      return null;
    }
  }

  static Future<bool> isPremium() async {
    final user = await getUser();
    return (user?.isPremium == true) || (user?.isVip == true);
  }

  static Future<bool> isVip() async {
    final user = await getUser();
    return user?.isVip == true;
  }

  static Future<UserModel?> refreshUser() async {
    return getUser(forceRefresh: true);
  }

  static void clear() {
    _currentUser = null;
    _lastFetch = null;
    AuthService.currentUser = null;
  }

  static Future<String> getVariant() async {
    final prefs = await SharedPreferences.getInstance();

    final existing = prefs.getString(_variantKey);
    if (existing != null) return existing;

    final random = Random();
    final variant = random.nextBool() ? "A" : "B";

    await prefs.setString(_variantKey, variant);

    return variant;
  }

  static Future<void> resetVariant() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_variantKey);
  }
}