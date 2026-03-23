class SubscriptionPlan {
  final String id;
  final String title;
  final String description;
  final double price;
  final String currency;
  final String interval;
  final List<String> features;
  final bool isPopular;

  // 🔥 A/B TEST
  final String variant;

  const SubscriptionPlan({
    required this.id,
    required this.title,
    required this.description,
    required this.price,
    required this.currency,
    required this.interval,
    required this.features,
    this.isPopular = false,
    this.variant = "A", // default
  });

  String get formattedPrice => "$price $currency/$interval";

  // 🔥 factory → variant bazlı plan üret
  factory SubscriptionPlan.fromVariant(String variant) {
    if (variant == "B") {
      return SubscriptionPlan(
        id: "premium_b",
        title: "Premium (İndirimli)",
        description: "Sınırlı süre özel teklif",
        price: 49,
        currency: "₺",
        interval: "ay",
        features: [
          "AI tahminleri",
          "Value bet analizleri",
          "Canlı öneriler",
          "Bankroll optimizasyonu",
        ],
        isPopular: true,
        variant: "B",
      );
    }

    // DEFAULT A
    return SubscriptionPlan(
      id: "premium_a",
      title: "Premium",
      description: "Tüm özelliklere erişim",
      price: 99,
      currency: "₺",
      interval: "ay",
      features: [
        "AI tahminleri",
        "Value bet analizleri",
        "Canlı öneriler",
        "Bankroll optimizasyonu",
      ],
      isPopular: false,
      variant: "A",
    );
  }
}