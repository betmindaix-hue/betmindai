import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# veri setini oku
df = pd.read_csv(r"H:\betmind-ai\data_pipeline\output\ai_dataset.csv")

# sadece basit sayısal özellikler
features = ["home_goals", "away_goals", "goal_diff", "total_goals"]
target = "result"

X = df[features]
y = df[target]

# eğitim ve test olarak böl
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# modeli oluştur
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# modeli eğit
model.fit(X_train, y_train)

# tahmin yap
y_pred = model.predict(X_test)

# sonuçları yazdır
accuracy = accuracy_score(y_test, y_pred)

print("Model eğitildi")
print(f"Doğruluk oranı: {accuracy:.4f}")
print()
print("Sınıflandırma raporu:")
print(classification_report(y_test, y_pred))