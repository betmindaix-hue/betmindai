import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# feature dataset'i oku
df = pd.read_csv(r"H:\betmind-ai\data_pipeline\output\feature_dataset.csv")

# giriş ve hedef değişken
features = ["home_avg_goals", "away_avg_goals"]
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
    n_estimators=200,
    max_depth=5,
    random_state=42
)

# eğit
model.fit(X_train, y_train)

# tahmin
y_pred = model.predict(X_test)

# sonuçlar
accuracy = accuracy_score(y_test, y_pred)

print("Gerçek feature modeli eğitildi")
print(f"Doğruluk oranı: {accuracy:.4f}")
print()
print("Sınıflandırma raporu:")
print(classification_report(y_test, y_pred))
print("Karışıklık matrisi:")
print(confusion_matrix(y_test, y_pred))