import os
import shutil
from datetime import datetime

from app.training.build_graph_dataset import build as build_dataset
from app.training.train_graph_model import train as train_graph_model
from app.services.model_evaluator import ModelEvaluator
from app.services.model_registry_service import ModelRegistryService


class RetrainingService:

    @staticmethod
    def run():
        print("🚀 RETRAINING PIPELINE BAŞLADI")

        # 1️⃣ dataset
        build_dataset()

        # 2️⃣ train
        train_graph_model()

        # 3️⃣ evaluate
        new_score = ModelEvaluator.evaluate_new_model()
        old_score = ModelEvaluator.get_current_model_score()

        print(f"Yeni model ROI: {new_score}")
        print(f"Eski model ROI: {old_score}")

        # 4️⃣ karar
        if new_score > old_score:
            print("✅ Yeni model daha iyi → deploy")

            RetrainingService._promote_model()
            ModelRegistryService.update_version()

        else:
            print("❌ Yeni model daha kötü → discard")

    @staticmethod
    def _promote_model():
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(
            os.path.join(current_dir, "..", "..", "..")
        )

        src = os.path.join(
            project_root,
            "ai_models",
            "saved_models",
            "graph_model.pt",
        )

        dst = os.path.join(
            project_root,
            "ai_models",
            "saved_models",
            f"graph_model_{datetime.now().strftime('%Y%m%d_%H%M')}.pt",
        )

        shutil.copy(src, dst)