from sqlalchemy.orm import Session

from app.services.model_weight_service import ModelWeightService


class LearningService:

    @staticmethod
    def process_result(
        db: Session,
        prediction: dict,
        actual_result: str,
    ):
        """
        prediction: AI çıktısı
        actual_result: 'home_win' / 'draw' / 'away_win'
        """

        try:
            predicted = prediction.get("prediction_text")
            clv = prediction.get("clv", 0)

            # 🔥 MODEL LEARNING
            ModelWeightService.adjust(clv)

            # 🔥 DEBUG LOG
            print("Learning update:")
            print("Predicted:", predicted)
            print("Actual:", actual_result)
            print("CLV:", clv)
            print("Weights:", ModelWeightService.get_weights())

        except Exception as e:
            print("Learning error:", e)