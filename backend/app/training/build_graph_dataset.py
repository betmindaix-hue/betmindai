import os
import pandas as pd

from app.services.feature_builder import FeatureBuilder


def get_data_path():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(
        os.path.join(current_dir, "..", "..", "..")
    )

    return os.path.join(project_root, "backend", "data", "matches.csv")


def get_output_path():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(
        os.path.join(current_dir, "..", "..", "..")
    )

    return os.path.join(
        project_root,
        "backend",
        "data",
        "graph_dataset.csv",
    )


def build():
    print("📊 Dataset oluşturuluyor...")

    path = get_data_path()

    if not os.path.exists(path):
        raise Exception(f"matches.csv bulunamadı: {path}")

    df = pd.read_csv(path)

    rows = []

    for _, row in df.iterrows():
        try:
            match_data = {
                "home_team": row["home_team"],
                "away_team": row["away_team"],
                "home_elo": row.get("home_elo", 1500),
                "away_elo": row.get("away_elo", 1500),
                "form_diff": row.get("form_diff", 0),
                "home_xg": row.get("home_xg", 1.2),
                "away_xg": row.get("away_xg", 1.0),
                "home_attack_strength": row.get("home_attack_strength", 1.0),
                "away_attack_strength": row.get("away_attack_strength", 1.0),
                "home_defense_strength": row.get("home_defense_strength", 1.0),
                "away_defense_strength": row.get("away_defense_strength", 1.0),
                "odd_home_win": row.get("odd_home_win", 2.2),
                "odd_draw": row.get("odd_draw", 3.2),
                "odd_away_win": row.get("odd_away_win", 3.0),
                "market_pressure_home": row.get("market_pressure_home", 0),
                "market_pressure_draw": row.get("market_pressure_draw", 0),
                "market_pressure_away": row.get("market_pressure_away", 0),
            }

            features = FeatureBuilder.build_features(match_data)

            if not features:
                continue

            label = row.get("result")

            # label mapping
            if label == "home_win":
                y = 2
            elif label == "draw":
                y = 1
            else:
                y = 0

            data_row = list(features.values())
            data_row.append(y)

            rows.append(data_row)

        except Exception as e:
            print("Row error:", e)

    columns = list(features.keys()) + ["target"]

    out_df = pd.DataFrame(rows, columns=columns)

    out_path = get_output_path()
    out_df.to_csv(out_path, index=False)

    print(f"✅ Dataset oluşturuldu: {out_path}")


if __name__ == "__main__":
    build()