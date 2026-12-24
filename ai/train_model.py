import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("clean_metrics.csv")
X = df[["cpu", "memory"]]

model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
model.fit(X)

df["anomaly"] = ["ANOMALY" if p == -1 else "NORMAL" for p in model.predict(X)]

joblib.dump(model, "isci_model.pkl")
df.to_csv("anomaly_results.csv", index=False)
print(df["anomaly"].value_counts())
print(df[df["anomaly"] == "ANOMALY"].tail(10))
