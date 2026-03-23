import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


MODEL_PATH = "ai_models/saved_models/match_result_model.pkl"


def train_model(csv_path):

    df = pd.read_csv(csv_path)

    # encode teams
    home_encoder = LabelEncoder()
    away_encoder = LabelEncoder()

    df["home_team_encoded"] = home_encoder.fit_transform(df["home_team"])
    df["away_team_encoded"] = away_encoder.fit_transform(df["away_team"])

    X = df[[
        "home_team_encoded",
        "away_team_encoded",
        "goal_diff"
    ]]

    y = df["result"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10
    )

    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)

    print("Model accuracy:", score)

    joblib.dump({
        "model": model,
        "home_encoder": home_encoder,
        "away_encoder": away_encoder
    }, MODEL_PATH)

    print("Model saved to:", MODEL_PATH)


if __name__ == "__main__":

    train_model(
        "data_pipeline/output/top5_leagues_2023.csv"
    )