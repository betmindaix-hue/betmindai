import '../../core/api/api_service.dart';
import '../../core/config/api_config.dart';
import 'domain/user_model.dart';

class AuthService {
  static UserModel? _currentUser;

  static UserModel? get currentUser => _currentUser;
  static set currentUser(UserModel? user) => _currentUser = user;

  static Future<UserModel> login({
    required String email,
    required String password,
  }) async {
    final response = await ApiService.post(
      ApiConfig.login,
      {
        "email": email,
        "password": password,
      },
    );

    if (response is! Map<String, dynamic>) {
      throw Exception("Geçersiz giriş yanıtı");
    }

    final token = response["access_token"];
    if (token == null || token is! String || token.isEmpty) {
      throw Exception("Token alınamadı");
    }

    await ApiService.setToken(token);

    final fallbackUser = UserModel(
      id: 0,
      email: email,
      isPremium: false,
      isVip: false,
      isAdmin: false,
    );

    try {
      final realUser = await getCurrentUser();
      if (realUser != null) {
        _currentUser = realUser;
        return realUser;
      }
      throw Exception("Kullanıcı bilgileri alınamadı");
    } catch (e) {
      await ApiService.clearToken();
      rethrow;
    }
  }

  static Future<bool> register({
    required String email,
    String? username,
    required String password,
  }) async {
    final response = await ApiService.post(
      ApiConfig.register,
      {
        "email": email,
        "password": password,
      },
    );

    if (response is! Map<String, dynamic>) {
      throw Exception("Geçersiz kayıt yanıtı");
    }

    return true;
  }

  static Future<UserModel?> getCurrentUser() async {
    try {
      final response = await ApiService.get(ApiConfig.me);

      if (response is! Map<String, dynamic>) {
        return _currentUser;
      }

      final user = UserModel.fromJson(response);
      _currentUser = user;
      return user;
    } catch (_) {
      return _currentUser;
    }
  }

  static Future<bool> hasValidSession() async {
    final token = await ApiService.getToken();

    if (token == null || token.isEmpty) {
      _currentUser = null;
      return false;
    }

    try {
      final user = await getCurrentUser();
      if (user != null) {
        _currentUser = user;
      }
    } catch (_) {}

    return true;
  }

  static Future<void> logout() async {
    _currentUser = null;
    await ApiService.clearToken();
  }
}