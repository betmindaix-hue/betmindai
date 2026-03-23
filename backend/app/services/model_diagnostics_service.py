from typing import List, Dict, Any


class ModelDiagnosticsService:

    @staticmethod
    def analyze(predictions: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not predictions:
            return {}

        errors = []
        entropy_list = []
        missing_features = 0

        for p in predictions:
            diag = p.get("diagnostics") or {}

            if diag.get("missing_feature_count", 0) > 0:
                missing_features += 1

            entropy = diag.get("entropy")
            if entropy:
                entropy_list.append(entropy)

            if p.get("prediction_text") != p.get("actual_result"):
                errors.append(p)

        avg_entropy = sum(entropy_list) / len(entropy_list) if entropy_list else 0

        return {
            "total_predictions": len(predictions),
            "error_count": len(errors),
            "error_rate": round(len(errors) / len(predictions) * 100, 2),
            "avg_entropy": round(avg_entropy, 4),
            "missing_feature_cases": missing_features,
        }