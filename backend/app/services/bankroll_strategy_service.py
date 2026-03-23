class BankrollStrategyService:
    """
    Bankroll yönetimi ve risk seviyesine göre
    stake limiti belirler.
    """

    @staticmethod
    def get_max_risk_percentage(user_profile: dict) -> float:
        level = user_profile.get("risk_level", "medium")

        if level == "low":
            return 0.01   # %1
        if level == "medium":
            return 0.03   # %3
        if level == "high":
            return 0.05   # %5

        return 0.02

    @staticmethod
    def get_bankroll(user_profile: dict) -> float:
        return float(user_profile.get("bankroll", 1000.0))