import joblib
import os
from app.core.logger import logger

class ModelLoader:
    _model = None
    _model_version = "elite_v1"

    @staticmethod
    def load_model():
        if ModelLoader._model is None:
            path = "ai_models/saved_models/elite_model.pkl"

            if not os.path.exists(path):
                logger.warning(f"Model bulunamadı: {path}")
                return None

            try:
                ModelLoader._model = joblib.load(path)
                logger.info(f"Model yüklendi: {path}")
            except Exception as e:
                logger.error(f"Model yüklenirken hata oluştu ({path}): {e}")
                return None

        return ModelLoader._model

    @staticmethod
    def get_version():
        return ModelLoader._model_version
