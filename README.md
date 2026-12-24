# ISCI – Intelligent Secure Cloud Infrastructure

Laboratoire DevSecOps local qui réunit conteneurisation, orchestration, supervision, sécurité et détection d'anomalies par IA.

## Objectifs
- Conteneuriser et déployer une API
- Superviser les performances et la sécurité du serveur
- Détecter les comportements inhabituels et les expliquer

## Architecture
```mermaid
flowchart LR
  U[Utilisateur] --> A[FastAPI + Dashboard]
  A --> D[(PostgreSQL)]
  N[Node Exporter] --> P[Prometheus]
  P --> G[Grafana]
  P --> A
  P --> M[Isolation Forest]
  M --> O[Ollama]
  O --> A
  S[Serveur Ubuntu] --> W[Wazuh]
```

## Technologies
| Domaine | Outils |
|---|---|
| Application | FastAPI, PostgreSQL |
| Conteneurs | Docker, Docker Compose, K3s |
| Infrastructure as Code | Terraform, Ansible |
| Sécurité | Wazuh, Trivy |
| Supervision | Prometheus, Grafana |
| IA | Scikit-learn, Ollama |
| CI | GitHub Actions |

## Prérequis
Ubuntu Server, Docker, Python 3. Une VM séparée est conseillée pour Wazuh.

## Installation
```bash
git clone https://github.com/TON_USER/ISCI.git
cd ISCI
echo "DB_PASSWORD=choisir_un_mot_de_passe" > .env
sudo docker compose up -d --build
```

| Service | Adresse |
|---|---|
| Dashboard | http://IP_SERVEUR:8000/dashboard |
| Documentation API | http://IP_SERVEUR:8000/docs |
| Prometheus | http://IP_SERVEUR:9090 |
| Grafana | http://IP_SERVEUR:3000 |

Prometheus, Grafana, Wazuh et Ollama s'installent séparément.

## Détection d'anomalies
Le modèle `ai/isci_model.pkl` n'est pas publié : il faut collecter les métriques et l'entraîner. Puis :

```bash
source ai/venv/bin/activate
python ai/monitor.py          # mesures réelles
python ai/monitor.py --test   # anomalie simulée
```

## Scénarios de démonstration
1. Déploiement d'une nouvelle version sur K3s
2. Analyse de vulnérabilités avec Trivy
3. Détection d'un incident avec Wazuh
4. Surcharge CPU observée dans Grafana
5. Anomalie simulée expliquée par Ollama

## Captures d'écran
Voir le dossier `docs/screenshots`.

## Limites et améliorations
- Laboratoire sans haute disponibilité
- Dashboard et API sans authentification ni HTTPS
- La version K3s n'est pas reliée à PostgreSQL
- Les explications de l'IA sont indicatives
