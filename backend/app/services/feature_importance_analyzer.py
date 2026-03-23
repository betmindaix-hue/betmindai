from typing import Dict, List, Any

import numpy as np


class FeatureImportanceAnalyzer:

    @staticmethod
    def analyze(model, feature_names: List[str]) -> List[Dict[str, Any]]:

        if not hasattr(model, "feature_importances_"):
            return []

        importances = model.feature_importances_

        results = []

        for i, importance in enumerate(importances):

            feature = feature_names[i] if i < len(feature_names) else f"feature_{i}"

            results.append(
                {
                    "feature": feature,
                    "importance": round(float(importance), 6)
                }
            )

        results.sort(
            key=lambda x: x["importance"],
            reverse=True
        )

        total = sum(x["importance"] for x in results)

        if total > 0:
            for item in results:
                item["percentage"] = round(
                    item["importance"] / total * 100,
                    2
                )

        return results