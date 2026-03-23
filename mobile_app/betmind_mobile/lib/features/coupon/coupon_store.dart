import 'dart:async';
import 'dart:collection';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'coupon_model.dart';
import 'data/coupon_service.dart';

class SavedCouponModel {
  final int id;
  final String name;
  final DateTime createdAt;
  final List<CouponItem> items;
  final double totalOdds;
  final double averageConfidence;

  SavedCouponModel({
    required this.id,
    required this.name,
    required this.createdAt,
    required this.items,
    required this.totalOdds,
    required this.averageConfidence,
  });

  factory SavedCouponModel.fromBackend(Map<String, dynamic> json) {
    final rawItems = (json["items"] as List?) ?? [];

    final parsedItems = rawItems
        .whereType<Map>()
        .map((e) => CouponItem.fromBackendJson(Map<String, dynamic>.from(e)))
        .toList();

    return SavedCouponModel(
      id: _toInt(json["id"]),
      name: json["name"]?.toString() ?? "Kupon",
      createdAt: DateTime.tryParse(json["created_at"]?.toString() ?? "") ??
          DateTime.now(),
      items: parsedItems,
      totalOdds: _toDouble(json["total_odds"]),
      averageConfidence: _toDouble(json["average_confidence"]),
    );
  }

  static int _toInt(dynamic value) {
    if (value is int) return value;
    if (value is double) return value.round();
    return int.tryParse(value?.toString() ?? "") ?? 0;
  }

  static double _toDouble(dynamic value) {
    if (value is int) return value.toDouble();
    if (value is double) return value;
    return double.tryParse(value?.toString() ?? "") ?? 0.0;
  }
}

class CouponStore extends ChangeNotifier {
  CouponStore._() {
    _bootstrap();
  }

  static final CouponStore instance = CouponStore._();

  static const String _storageKey = "active_coupon_items";

  final List<CouponItem> _items = [];
  final List<SavedCouponModel> _savedCoupons = [];

  bool _isBootstrapping = true;
  bool _isLoadingSaved = false;

  Future<void>? _bootstrapFuture;

  UnmodifiableListView<CouponItem> get items => UnmodifiableListView(_items);

  UnmodifiableListView<SavedCouponModel> get savedCoupons =>
      UnmodifiableListView(_savedCoupons);

  bool get isBootstrapping => _isBootstrapping;
  bool get isLoadingSavedCoupons => _isLoadingSaved;

  int get itemCount => _items.length;

  double get totalOdds {
    if (_items.isEmpty) return 0;
    return _items.fold<double>(1.0, (value, item) => value * item.odd);
  }

  double get averageConfidence {
    if (_items.isEmpty) return 0;
    final total =
        _items.fold<double>(0, (value, item) => value + item.confidenceScore);
    return total / _items.length;
  }

  Future<void> _bootstrap() {
    return _bootstrapFuture ??= _loadFromStorage().whenComplete(() {
      _isBootstrapping = false;
      notifyListeners();
    });
  }

  Future<void> ensureInitialized() async {
    await (_bootstrapFuture ?? _bootstrap());
  }

  bool addItem(CouponItem item) {
    final exists = _items.any((e) => e.uniqueKey == item.uniqueKey);
    if (exists) return false;

    _items.add(item);
    unawaited(_persist());
    notifyListeners();
    return true;
  }

  void replaceAll(List<CouponItem> newItems) {
    _items
      ..clear()
      ..addAll(newItems);

    unawaited(_persist());
    notifyListeners();
  }

  void removeItem(CouponItem item) {
    _items.removeWhere((e) => e.uniqueKey == item.uniqueKey);
    unawaited(_persist());
    notifyListeners();
  }

  void clear() {
    _items.clear();
    unawaited(_persist());
    notifyListeners();
  }

  Future<void> loadSavedCoupons() async {
    await ensureInitialized();

    if (_isLoadingSaved) return;

    _isLoadingSaved = true;
    notifyListeners();

    try {
      final response = await CouponService.getCoupons();

      final mapped = response
          .whereType<Map>()
          .map((e) => SavedCouponModel.fromBackend(Map<String, dynamic>.from(e)))
          .toList();

      _savedCoupons
        ..clear()
        ..addAll(_deduplicate(mapped));
    } catch (e, st) {
      debugPrint("CouponStore.loadSavedCoupons error: $e");
      debugPrintStack(stackTrace: st);
      rethrow;
    } finally {
      _isLoadingSaved = false;
      notifyListeners();
    }
  }

  Future<bool> saveCurrentCoupon({String? name}) async {
    await ensureInitialized();

    if (_items.isEmpty) return false;

    final resolvedName = (name == null || name.trim().isEmpty)
        ? "Kupon ${_savedCoupons.length + 1}"
        : name.trim();

    await CouponService.createCoupon(
      name: resolvedName,
      items: List<CouponItem>.from(_items),
      totalOdds: totalOdds,
      averageConfidence: averageConfidence,
    );

    await loadSavedCoupons();
    return true;
  }

  Future<void> deleteCoupon(int id) async {
    await CouponService.deleteCoupon(id);
    _savedCoupons.removeWhere((e) => e.id == id);
    notifyListeners();
  }

  List<SavedCouponModel> _deduplicate(List<SavedCouponModel> input) {
    final map = <int, SavedCouponModel>{};

    for (final coupon in input) {
      map[coupon.id] = coupon;
    }

    final result = map.values.toList()
      ..sort((a, b) => b.createdAt.compareTo(a.createdAt));

    return result;
  }

  Future<void> _loadFromStorage() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final raw = prefs.getString(_storageKey);

      if (raw == null || raw.isEmpty) return;

      final decoded = jsonDecode(raw);

      if (decoded is! List) {
        await prefs.remove(_storageKey);
        return;
      }

      final restored = decoded
          .whereType<Map>()
          .map((e) => CouponItem.fromJson(Map<String, dynamic>.from(e)))
          .toList();

      _items
        ..clear()
        ..addAll(restored);
    } catch (e, st) {
      debugPrint("CouponStore._loadFromStorage error: $e");
      debugPrintStack(stackTrace: st);

      try {
        final prefs = await SharedPreferences.getInstance();
        await prefs.remove(_storageKey);
      } catch (_) {}
    }
  }

  Future<void> _persist() async {
    try {
      final prefs = await SharedPreferences.getInstance();

      final encoded = jsonEncode(
        _items.map((e) => e.toJson()).toList(),
      );

      await prefs.setString(_storageKey, encoded);
    } catch (e, st) {
      debugPrint("CouponStore._persist error: $e");
      debugPrintStack(stackTrace: st);
    }
  }
}