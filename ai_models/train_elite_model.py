import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# veri setini oku
df = pd.read_csv(r"H:\betmind-ai\data_pipeline\output\elite_features.csv")

# özellikler
features = [
    "home_points_avg",
    "away_points_avg",
    "home_goal_diff",
    "away_goal_diff",
    "home_win_rate",
    "away_win_rate"
]

target = "result"

X = df[features]
y = df[target]

# eğitim / test ayır
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# model
model = RandomForestClassifier(
    n_estimators=500,
    max_depth=12,
    min_samples_split=6,
    min_samples_leaf=3,
    random_state=42
)

# eğit
model.fit(X_train, y_train)

# tahmin
y_pred = model.predict(X_test)

# metrikler
accuracy = accuracy_score(y_test, y_pred)

print("Elite model eğitildi")
print(f"Doğruluk oranı: {accuracy:.4f}")
print()
print("Sınıflandırma raporu:")
print(classification_report(y_test, y_pred))
print("Karışıklık matrisi:")
print(confusion_matrix(y_test, y_pred))

# model klasörü oluştur
os.makedirs(r"H:\betmind-ai\ai_models\saved_models", exist_ok=True)

# modeli kaydet
model_path = r"H:\betmind-ai\ai_models\saved_models\elite_model.pkl"
joblib.dump(model, model_path)

print()
print("Model kaydedildi:")
print(model_path)