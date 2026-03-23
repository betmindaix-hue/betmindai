import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# veri setini oku
df = pd.read_csv(r"H:\betmind-ai\data_pipeline\output\advanced_features.csv")

# özellikler ve hedef
features = [
    "home_last5_goals",
    "away_last5_goals",
    "home_last5_conceded",
    "away_last5_conceded"
]
target = "result"

X = df[features]
y = df[target]

# eğitim / test böl
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# model
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=8,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42
)

# eğitim
model.fit(X_train, y_train)

# tahmin
y_pred = model.predict(X_test)

# sonuçlar
accuracy = accuracy_score(y_test, y_pred)

print("Advanced model eğitildi")
print(f"Doğruluk oranı: {accuracy:.4f}")
print()
print("Sınıflandırma raporu:")
print(classification_report(y_test, y_pred))
print("Karışıklık matrisi:")
print(confusion_matrix(y_test, y_pred))