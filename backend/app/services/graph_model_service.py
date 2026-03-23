import os
from typing import Dict

try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False


class GraphModelService:
    _model = None

    @staticmethod
    def _model_path() -> str:
        """
        Proje root'una göre sabit ve güvenli model yolu üretir.
        backend/app/services -> backend/app -> backend -> proje root
        """
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(
            os.path.join(current_dir, "..", "..", "..")
        )

        return os.path.join(
            project_root,
            "ai_models",
            "saved_models",
            "graph_model.pt",
        )

    @staticmethod
    def load_model():
        if GraphModelService._model is not None:
            return GraphModelService._model

        path = GraphModelService._model_path()

        if not os.path.exists(path):
            print(f"⚠️ Graph model bulunamadı: {path}")
            return None

        try:
            if not TORCH_AVAILABLE:
                print("⚠️ Torch modülü eksik: Graph model yüklenemedi.")
                return None

            model = torch.load(path, map_location=torch.device("cpu"), weights_only=False)
            model.eval()
            GraphModelService._model = model
            print(f"✅ Graph model yüklendi: {path}")
            return GraphModelService._model
        except Exception as e:
            print(f"❌ Graph model load error: {e}")
            return None

    @staticmethod
    def predict(features: Dict) -> Dict[str, float]:
        model = GraphModelService.load_model()

        if model is None:
            return {
                "home_win": 0.3333,
                "draw": 0.3333,
                "away_win": 0.3333,
            }

        try:
            if not TORCH_AVAILABLE:
                return {
                    "home_win": 0.3333,
                    "draw": 0.3333,
                    "away_win": 0.3333,
                }

            vector = list(features.values())
            x = torch.tensor(vector, dtype=torch.float32)

            if len(x.shape) == 1:
                x = x.unsqueeze(0)

            output = model(x)
            probs = torch.softmax(output[0], dim=0)

            return {
                "home_win": float(probs[2]),
                "draw": float(probs[1]),
                "away_win": float(probs[0]),
            }

        except Exception as e:
            print(f"❌ Graph inference error: {e}")
            return {
                "home_win": 0.3333,
                "draw": 0.3333,
                "away_win": 0.3333,
            }