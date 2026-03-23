import joblib
import os


class CalibrationService:
    _calibrator = None

    @staticmethod
    def load():
        if CalibrationService._calibrator is None:
            path = "ai_models/saved_models/calibrator.pkl"

            if os.path.exists(path):
                CalibrationService._calibrator = joblib.load(path)
                print("✅ Calibrator loaded")
            else:
                print("⚠️ Calibrator bulunamadı")

        return CalibrationService._calibrator

    @staticmethod
    def calibrate(probabilities):
        calibrator = CalibrationService.load()

        if not calibrator:
            return probabilities

        try:
            calibrated = calibrator.transform(
                [list(probabilities.values())]
            )[0]

            return {
                "home_win": float(calibrated[0]),
                "draw": float(calibrated[1]),
                "away_win": float(calibrated[2]),
            }

        except Exception as e:
            print("Calibration error:", e)
            return probabilities