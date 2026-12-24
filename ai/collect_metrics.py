import csv
import os
import time
from datetime import datetime

import requests

PROMETHEUS_URL = "http://localhost:9090"
FICHIER = "metrics.csv"

CPU_QUERY = '100 * (1 - avg(rate(node_cpu_seconds_total{mode="idle"}[1m])))'
RAM_QUERY = '100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)'


def get_metric(query):
    r = requests.get(f"{PROMETHEUS_URL}/api/v1/query", params={"query": query}, timeout=10)
    r.raise_for_status()
    results = r.json()["data"]["result"]
    return float(results[0]["value"][1]) if results else None


def collect():
    return get_metric(CPU_QUERY), get_metric(RAM_QUERY)


if __name__ == "__main__":
    nouveau = not os.path.exists(FICHIER)
    with open(FICHIER, "a", newline="") as f:
        writer = csv.writer(f)
        if nouveau:
            writer.writerow(["timestamp", "cpu", "memory"])
        print("Collecte en cours (Ctrl+C pour arreter)")
        while True:
            try:
                cpu, ram = collect()
                if cpu is not None and ram is not None:
                    heure = datetime.now().isoformat(timespec="seconds")
                    writer.writerow([heure, round(cpu, 2), round(ram, 2)])
                    f.flush()
                    print(f"{heure}  CPU={cpu:.1f}%  RAM={ram:.1f}%")
            except requests.RequestException as e:
                print("Erreur Prometheus :", e)
            time.sleep(15)
