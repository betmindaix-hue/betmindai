class UserModel {
  final int id;
  final String email;
  final bool isPremium;
  final bool isVip;
  final bool isAdmin;

  UserModel({
    required this.id,
    required this.email,
    required this.isPremium,
    required this.isVip,
    this.isAdmin = false,
  });

  factory UserModel.fromJson(Map<String, dynamic> json) {
    final rawId = json["id"];

    return UserModel(
      id: rawId is int
          ? rawId
          : int.tryParse(rawId?.toString() ?? "") ?? 0,

      email: json["email"] is String ? json["email"] : "",

      // 🔥 backend compatibility
      isPremium: json["is_premium"] == true ||
          json["isPremium"] == true,

      isVip: json["is_vip"] == true ||
          json["isVip"] == true,

      isAdmin: json["is_admin"] == true,
    );
  }

  bool get isFree => !isPremium && !isVip;
}