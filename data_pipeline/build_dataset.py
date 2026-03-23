import pandas as pd

# veri dosyasını oku
df = pd.read_csv("output/top5_leagues_2023.csv")

# maç sonucu oluştur
def get_result(row):
    if row["home_goals"] > row["away_goals"]:
        return 1
    elif row["home_goals"] < row["away_goals"]:
        return 2
    else:
        return 0

df["result"] = df.apply(get_result, axis=1)

# gol farkı
df["goal_diff"] = df["home_goals"] - df["away_goals"]

# toplam gol
df["total_goals"] = df["home_goals"] + df["away_goals"]

# dataset kaydet
df.to_csv("output/ai_dataset.csv", index=False)

print("AI dataset oluşturuldu")
print(df.head())