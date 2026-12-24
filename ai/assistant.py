import requests


def explain_alert(cpu, memory, status):
    prompt = f"""Tu es un assistant de supervision d'un serveur Linux. Reponds en francais.

Valeurs habituelles : CPU environ 8 %, RAM environ 31 %.
Valeurs actuelles : CPU {cpu:.1f} %, RAM {memory:.1f} %.
Statut : {status}. Un pourcentage eleve signifie une forte utilisation.

Reponds en 3 parties courtes :
1) Constat : compare avec les valeurs habituelles.
2) Deux causes possibles, sans certitude.
3) Trois commandes Linux de verification parmi : top, free -h, ps aux --sort=-%cpu, ps aux --sort=-%mem, journalctl -p err -n 20.
N'invente rien d'autre."""
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "qwen2.5:1.5b", "prompt": prompt, "stream": False, "keep_alive": 0,
              "options": {"temperature": 0.2}},
        timeout=300,
    )
    r.raise_for_status()
    return r.json()["response"]


if __name__ == "__main__":
    print(explain_alert(95, 90, "ANOMALY"))
