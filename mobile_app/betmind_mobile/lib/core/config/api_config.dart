class ApiConfig {
  // 🔧 BASE
  static const String baseUrl = "http://localhost:8000";

  // 🔐 AUTH
  static const String login = "/auth/login";
  static const String register = "/auth/register";
  static const String me = "/auth/me";

  // 📊 PREDICTIONS
  static const String predictions = "/predictions";
  static const String dailyPredictions = "/predictions/daily";
  static const String valueBets = "/predictions/value-bets";

  // ⚽ MATCHES
  static const String matches = "/matches";

  // 🧠 ANALYSIS
  static const String matchAnalysis = "/analysis/match";

  // 🎟 COUPONS
  static const String coupons = "/coupons";
  static const String dailyCoupon = "/coupons/daily";

  // ⚡ LIVE
  static const String liveMatches = "/live/matches";
  static const String livePredictions = "/live/predictions";

  // 💰 BANKROLL
  static const String bankrollPlan = "/bankroll/plan";

  // 📈 PERFORMANCE
  static const String performance = "/performance";

  // 🏆 LEADERBOARD
  static const String leaderboard = "/leaderboard";

  // 💳 PAYMENT
  static const String createCheckout = "/payment/create-checkout";

  // 📊 ANALYTICS
  static const String analyticsSummary = "/analytics/summary";

  // 🛠 ADMIN
  static const String makeAdmin = "/admin/make-me-god";
}