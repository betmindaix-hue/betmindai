import '../../../core/api/api_service.dart';

class PaymentService {
  static Future<String> createCheckout() async {
    try {
      final response = await ApiService.post(
        "/payment/create-checkout",
        {},
      );

      if (response == null || response is! Map<String, dynamic>) {
        throw Exception("Geçersiz sunucu yanıtı");
      }

      final url = response["url"];

      if (url == null || url is! String || url.isEmpty) {
        throw Exception("Ödeme bağlantısı alınamadı");
      }

      return url;
    } catch (e) {
      // debug log (console için)
      // ignore: avoid_print
      print("PaymentService error: $e");

      throw Exception("Ödeme başlatılamadı");
    }
  }
}