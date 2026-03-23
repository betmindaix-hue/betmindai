class FeatureBuilder:

    @staticmethod
    def build_features(match_data):
        try:
            # 🔥 NEVER RETURN NONE
            features = {
                "home_elo": match_data.get("home_elo", 1500),
                "away_elo": match_data.get("away_elo", 1500),
                "form_diff": match_data.get("form_diff", 0),
            }

            return features

        except Exception:
            return {}