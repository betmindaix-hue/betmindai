import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import '../config/api_config.dart';
import '../../features/subscription/data/subscription_service.dart';

class ApiService {
  static const _tokenKey = "auth_token";

  static Future<String?> getToken() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(_tokenKey);
  }

  static Future<void> setToken(String token) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_tokenKey, token);
  }

  static Future<void> clearToken() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_tokenKey);
    SubscriptionService.clear();
  }

  static Future<Map<String, String>> _headers() async {
    final token = await getToken();

    final headers = <String, String>{
      "Content-Type": "application/json",
    };

    if (token != null && token.isNotEmpty) {
      headers["Authorization"] = "Bearer $token";
    }

    return headers;
  }

  static bool _shouldSkipTracking(String endpoint) {
    return kDebugMode ||
        endpoint == ApiConfig.login ||
        endpoint == ApiConfig.register ||
        endpoint == ApiConfig.me ||
        endpoint.startsWith("/analytics");
  }

  static Future<void> _trackEvent(String event, String endpoint) async {
    if (_shouldSkipTracking(endpoint)) return;

    try {
      final token = await getToken();

      String variant = "A";
      bool isPremium = false;

      try {
        variant = await SubscriptionService.getVariant();
      } catch (_) {}

      try {
        if (token != null && token.isNotEmpty) {
          isPremium = await SubscriptionService.isPremium();
        }
      } catch (_) {}

      await http
          .post(
            Uri.parse("${ApiConfig.baseUrl}/analytics/track"),
            headers: {
              "Content-Type": "application/json",
              if (token != null && token.isNotEmpty)
                "Authorization": "Bearer $token",
            },
            body: jsonEncode({
              "event": event,
              "endpoint": endpoint,
              "variant": variant,
              "is_premium": isPremium,
            }),
          )
          .timeout(const Duration(seconds: 3));
    } catch (_) {}
  }

  static Future<dynamic> get(String endpoint) async {
    if (!_shouldSkipTracking(endpoint)) {
      unawaited(_trackEvent("GET", endpoint));
    }

    return _request(method: "GET", endpoint: endpoint);
  }

  static Future<dynamic> post(
    String endpoint,
    Map<String, dynamic> body,
  ) async {
    if (!_shouldSkipTracking(endpoint)) {
      unawaited(_trackEvent("POST", endpoint));
    }

    return _request(
      method: "POST",
      endpoint: endpoint,
      body: body,
    );
  }

  static Future<dynamic> delete(String endpoint) async {
    if (!_shouldSkipTracking(endpoint)) {
      unawaited(_trackEvent("DELETE", endpoint));
    }

    return _request(method: "DELETE", endpoint: endpoint);
  }

  static Future<dynamic> _request({
    required String method,
    required String endpoint,
    Map<String, dynamic>? body,
  }) async {
    final url = Uri.parse("${ApiConfig.baseUrl}$endpoint");

    int retryCount = 0;

    while (retryCount < 2) {
      try {
        final response = await _sendRequest(
          method: method,
          url: url,
          body: body,
        ).timeout(const Duration(seconds: 10));

        return await _handleResponse(response);
      } on TimeoutException {
        retryCount++;
        if (retryCount >= 2) {
          throw Exception("İstek zaman aşımına uğradı");
        }
      } catch (e) {
        retryCount++;

        final text = e.toString();
        if (text.contains("Oturum süresi doldu") ||
            text.contains("Invalid credentials") ||
            text.contains("401")) {
          rethrow;
        }

        if (retryCount >= 2) {
          rethrow;
        }
      }
    }

    throw Exception("Bilinmeyen API hatası");
  }

  static Future<http.Response> _sendRequest({
    required String method,
    required Uri url,
    Map<String, dynamic>? body,
  }) async {
    final headers = await _headers();

    _log("➡️ $method $url");

    if (body != null) {
      _log("📦 BODY: $body");
    }

    switch (method) {
      case "GET":
        return http.get(url, headers: headers);
      case "POST":
        return http.post(
          url,
          headers: headers,
          body: jsonEncode(body),
        );
      case "DELETE":
        return http.delete(url, headers: headers);
      default:
        throw Exception("Unsupported HTTP method");
    }
  }

  static Future<dynamic> _handleResponse(http.Response response) async {
    _log("⬅️ ${response.statusCode}: ${response.body}");

    if (response.statusCode == 401) {
      await clearToken();
      throw Exception("Oturum süresi doldu");
    }

    dynamic data;

    try {
      if (response.body.isEmpty) {
        data = {};
      } else {
        data = jsonDecode(response.body);
      }
    } catch (_) {
      throw Exception("Geçersiz sunucu yanıtı");
    }

    if (response.statusCode >= 200 && response.statusCode < 300) {
      if (data is Map<String, dynamic> && data.containsKey("data")) {
        return data["data"];
      }
      return data;
    }

    if (data is Map && data.containsKey("detail")) {
      throw Exception(data["detail"]);
    }

    throw Exception("Sunucu hatası (${response.statusCode})");
  }

  static void _log(String message) {
    if (!kDebugMode) return;
    print("[API] $message");
  }
}