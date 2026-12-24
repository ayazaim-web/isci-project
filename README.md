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
├── security/           # Configuration Prometheus et Grafana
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

Installation : lancement avec Docker Compose (port 8000) ou déploiement sur K3s (port 30080), tests avec pytest, puis détection d'anomalies à partir de metrics.csv.
Interfaces : API, Prometheus (9090), Grafana (3000) et Wazuh (HTTPS).
Démonstrations : Kubernetes recrée un Pod supprimé, le pipeline CI/CD teste le code, Trivy analyse l'image, Wazuh détecte une modification de fichier, Grafana affiche la charge, et Isolation Forest avec Ollama détecte et explique les anomalies.
Sécurité : secrets hors du dépôt, analyse des images et surveillance par Wazuh.
Limites : un seul nœud K3s, un modèle dépendant des données et des explications d'Ollama seulement indicatives.
Améliorations : cluster à plusieurs nœuds, gestionnaire de secrets, tableau de bord centralisé et évaluation du modèle.
