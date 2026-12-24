import sys
from pathlib import Path
import joblib
import pandas as pd
import requests

model = joblib.load(Path(__file__).parent / "isci_model.pkl")

def get_metric(query):
    r = requests.get("http://localhost:9090/api/v1/query",
                     params={"query": query}, timeout=10)
    r.raise_for_status()
    return float(r.json()["data"]["result"][0]["value"][1])

test = "--test" in sys.argv
if test:
    cpu, memory = 95.0, 90.0
    anomaly = True  # anomalie simulée
else:
    cpu = get_metric('100 * (1 - avg(rate(node_cpu_seconds_total{mode="idle"}[5m])))')
    memory = get_metric('100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)')
    data = pd.DataFrame([[cpu, memory]], columns=["cpu", "memory"])
    anomaly = model.predict(data)[0] == -1

print(f"CPU={cpu:.1f}%  RAM={memory:.1f}%  anomalie={anomaly}")

if anomaly:
    prompt = (f"Serveur Linux: CPU {cpu:.1f}%, RAM {memory:.1f}%, anomalie detectee. "
              "En 3 phrases en francais, donne les causes possibles et quoi verifier.")
    r = requests.post("http://localhost:11434/api/generate",
                      json={"model": "qwen2.5:1.5b", "prompt": prompt, "stream": False},
                      timeout=180)
    r.raise_for_status()
    label = "TEST" if test else "ANOMALIE"
    message = f"{label} CPU={cpu:.1f}% RAM={memory:.1f}% : {r.json()['response']}"
    requests.post("http://localhost:8000/events",
                  json={"message": message}, timeout=10).raise_for_status()
    print(message)
