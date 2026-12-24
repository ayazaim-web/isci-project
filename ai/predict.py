import joblib
import pandas as pd

model = joblib.load("isci_model.pkl")


def detect_anomaly(cpu, memory):
    data = pd.DataFrame([[cpu, memory]], columns=["cpu", "memory"])
    return "ANOMALY" if model.predict(data)[0] == -1 else "NORMAL"


if __name__ == "__main__":
    for cpu, ram in [(10, 40), (50, 60), (95, 90)]:
        print(f"CPU={cpu} RAM={ram} -> {detect_anomaly(cpu, ram)}")
