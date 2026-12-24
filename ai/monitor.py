import time

from assistant import explain_alert
from collect_metrics import collect
from predict import detect_anomaly

precedent = "NORMAL"
print("Surveillance active (Ctrl+C pour arreter)")

while True:
    try:
        cpu, ram = collect()
        if cpu is not None and ram is not None:
            statut = detect_anomaly(cpu, ram)
            print(f"CPU={cpu:.1f}%  RAM={ram:.1f}%  -> {statut}")
            # Explication seulement au debut d'une anomalie
            if statut == "ANOMALY" and precedent == "NORMAL":
                print(explain_alert(cpu, ram, statut))
            precedent = statut
    except Exception as e:
        print("Erreur :", e)
    time.sleep(15)
