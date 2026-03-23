import joblib
import os


class ModelLoader:
    _model = None
    _model_version = "elite_v1"

    @staticmethod
    def load_model():
        if ModelLoader._model is None:
            path = "ai_models/saved_models/elite_model.pkl"

            if not os.path.exists(path):
                print("⚠️ Model bulunamadı:", path)
                return None

            ModelLoader._model = joblib.load(path)
            print(f"✅ Model yüklendi: {path}")

        return ModelLoader._model

    @staticmethod
    def get_version():
        return ModelLoader._model_version