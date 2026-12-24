import pandas as pd

df = pd.read_csv("metrics.csv")
print(df.describe())
print(df.isnull().sum())

df = df.dropna().drop_duplicates()
df.to_csv("clean_metrics.csv", index=False)
print(f"Dataset pret : {len(df)} lignes")
