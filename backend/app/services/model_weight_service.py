class ModelWeightService:

    _weights = {
        "model": 0.5,
        "poisson": 0.3,
        "graph": 0.2,
    }

    @staticmethod
    def get_weights():
        return ModelWeightService._weights

    @staticmethod
    def adjust(clv: float):
        try:
            # 🔥 CLV pozitifse modeli ödüllendir
            if clv > 0.03:
                ModelWeightService._weights["model"] += 0.02
            else:
                ModelWeightService._weights["model"] -= 0.02

            ModelWeightService._normalize()

        except Exception as e:
            print("Weight adjust error:", e)

    @staticmethod
    def _normalize():
        total = sum(ModelWeightService._weights.values())

        if total == 0:
            return

        for k in ModelWeightService._weights:
            ModelWeightService._weights[k] /= total