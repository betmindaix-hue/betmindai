import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# veri setini oku
df = pd.read_csv(r"H:\betmind-ai\data_pipeline\output\pro_features.csv")

# özellikler
features = [
    "home_goals_avg",
    "away_goals_avg",
    "home_conceded_avg",
    "away_conceded_avg",
    "home_points_avg",
    "away_points_avg"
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

# model oluştur
model = RandomForestClassifier(
    n_estimators=400,
    max_depth=10,
    min_samples_split=8,
    min_samples_leaf=4,
    random_state=42
)

# modeli eğit
model.fit(X_train, y_train)

# tahmin yap
y_pred = model.predict(X_test)

# sonuçlar
accuracy = accuracy_score(y_test, y_pred)

print("PRO model eğitildi")
print(f"Doğruluk oranı: {accuracy:.4f}")
print()
print("Sınıflandırma raporu:")
print(classification_report(y_test, y_pred))
print("Karışıklık matrisi:")
print(confusion_matrix(y_test, y_pred))