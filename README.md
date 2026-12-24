# ISCI : Intelligent Secure Cloud Infrastructure

Infrastructure cloud locale, conteneurisée, automatisée, supervisée et sécurisée, avec détection d'anomalies par Machine Learning.

**Domaines :** Cloud · DevSecOps · Cybersécurité · IA / ML

## Sommaire

- [Le projet en bref](#le-projet-en-bref)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Structure du dépôt](#structure-du-dépôt)
- [Installation](#installation)
- [Démonstrations](#démonstrations)
- [Sécurité](#sécurité)
- [Limites et améliorations](#limites-et-améliorations)

## Le projet en bref

ISCI est un laboratoire qui répond à cinq questions :

| Question | Réponse du projet |
|---|---|
| Comment déployer une application de façon fiable ? | Docker et Kubernetes (K3s) |
| Comment reproduire la configuration ? | Terraform et Ansible |
| Comment détecter les risques de sécurité ? | Wazuh et Trivy |
| Comment suivre les performances ? | Prometheus et Grafana |
| Comment repérer un comportement inhabituel ? | Isolation Forest, expliqué par Ollama |

## Architecture

```mermaid
flowchart TD
    Dev[Développeur] -->|git push| CI[GitHub Actions<br/>Tests et scan Trivy]
    CI -.->|déploiement| K3s

    subgraph K3s[Cluster K3s]
        API[API FastAPI]
    end

    API -.-> DB[(PostgreSQL)]
    Srv[Serveur Ubuntu] -->|logs| Wazuh[Wazuh]
    Srv -->|métriques| Prom[Prometheus]
    Prom --> Graf[Grafana]
    Prom --> ML[Isolation Forest]
    ML -->|anomalie| LLM[Ollama<br/>Explication]
```

Les liens en pointillés indiquent les intégrations à finaliser ou à confirmer.

## Technologies

| Domaine | Outil | Rôle |
|---|---|---|
| Système | Ubuntu Server, VirtualBox | Environnement du laboratoire |
| Application | FastAPI, PostgreSQL | API et base de données |
| Conteneurs | Docker, Docker Compose | Empaquetage et exécution |
| Orchestration | K3s | Réplicas et redémarrage automatique des Pods |
| Automatisation | Terraform, Ansible | Infrastructure as Code et configuration |
| Sécurité | Wazuh, Trivy | Alertes, intégrité des fichiers, vulnérabilités |
| Monitoring | Node Exporter, Prometheus, Grafana | Métriques, tableaux de bord, alertes |
| IA | Pandas, Scikit-learn, Ollama | Détection et explication des anomalies |
| CI/CD | GitHub Actions, Pytest | Tests et contrôles automatiques |

## Structure du dépôt

```text
ISCI/
├── app/                  # API FastAPI et tests
├── k8s/                  # Manifestes Kubernetes
├── terraform/            # Infrastructure as Code
├── ansible/              # Playbooks de configuration
├── monitoring/           # Configuration Prometheus et Grafana
├── ai/                   # Collecte, entraînement et prédiction
├── docs/screenshots/     # Captures d'écran
├── .github/workflows/    # Pipeline CI
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Installation

### Prérequis

- Ubuntu Server (VM VirtualBox)
- Docker, Docker Compose et K3s
- Python 3 et Git
- Wazuh sur une VM dédiée (référence : 4 vCPU, 8 Go de RAM)

### 1. Lancer avec Docker Compose

Remplacez `URL_DU_DEPOT` par l'adresse du dépôt.

```bash
git clone URL_DU_DEPOT isci
cd isci
echo "DB_PASSWORD=votre_mot_de_passe" > .env
sudo docker compose up -d --build
curl http://localhost:8000/health
```

Documentation interactive de l'API : `http://ADRESSE_IP:8000/docs`

### 2. Déployer sur K3s

```bash
sudo docker build -t isci-api:v1 .
sudo docker save isci-api:v1 -o isci-api.tar
sudo k3s ctr images import isci-api.tar
kubectl apply -f k8s/
kubectl get pods
curl http://localhost:30080/health
```

### 3. Lancer les tests

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt pytest httpx
python -m pytest
```

### 4. Lancer la détection d'anomalies

Prometheus doit être démarré et le fichier `metrics.csv` doit contenir les colonnes `timestamp`, `cpu` et `memory`.

```bash
cd ai
python3 -m venv venv
source venv/bin/activate
pip install pandas numpy scikit-learn matplotlib requests joblib
python prepare_data.py
python train_model.py
python predict.py
```

### Accès aux interfaces

| Service | Adresse |
|---|---|
| API (Docker) | `http://ADRESSE_IP:8000` |
| API (K3s) | `http://ADRESSE_IP:30080` |
| Prometheus | `http://ADRESSE_IP:9090` |
| Grafana | `http://ADRESSE_IP:3000` |
| Wazuh | `https://ADRESSE_IP_WAZUH` |

## Démonstrations

### 1. Déploiement sur Kubernetes

Les Pods de l'API tournent sur K3s. Un Pod supprimé est recréé automatiquement.

![Pods Kubernetes](docs/screenshots/01-kubernetes-pods.png)

### 2. Pipeline CI/CD

À chaque push sur `main`, les tests et les contrôles de sécurité sont lancés.

![Pipeline GitHub Actions](docs/screenshots/02-pipeline-ci.png)

### 3. Analyse des vulnérabilités

Trivy analyse l'image Docker et liste les vulnérabilités par niveau de gravité.

![Scan Trivy](docs/screenshots/03-scan-trivy.png)

### 4. Détection d'un événement de sécurité

Wazuh signale la modification d'un fichier surveillé.

![Alerte Wazuh](docs/screenshots/04-alerte-wazuh.png)

### 5. Supervision des performances

Grafana affiche la montée en charge provoquée avec `stress-ng`.

![Dashboard Grafana](docs/screenshots/05-dashboard-grafana.png)

### 6. Détection intelligente

Isolation Forest classe une mesure comme normale ou anormale, puis Ollama propose une explication.

![Détection d'anomalie](docs/screenshots/06-anomalie-ia.png)

## Sécurité

- Les mots de passe restent hors du dépôt (`.env` et secrets Kubernetes réels exclus).
- Les images sont analysées avec Trivy avant déploiement.
- Wazuh centralise les logs et surveille l'intégrité des fichiers.

## Limites et améliorations

**Limites**

- Laboratoire local sur un seul nœud K3s, sans haute disponibilité.
- Le modèle dépend de la qualité et de la quantité des métriques collectées.
- Les explications d'Ollama sont indicatives et ne constituent pas un diagnostic.

**Améliorations possibles**

- Cluster K3s à plusieurs nœuds.
- Gestionnaire de secrets dédié.
- Tableau de bord web centralisé.
- Évaluation du modèle sur des données étiquetées.

## Auteur

**Votre nom** · [LinkedIn](URL_LINKEDIN) · [GitHub](URL_GITHUB)
