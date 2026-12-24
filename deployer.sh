#!/bin/bash
set -euo pipefail
TAG=${1:?Usage: ./deployer.sh v3}
trivy fs --scanners secret --exit-code 1 --skip-files isci-api.tar --skip-dirs venv .
sudo docker build -t isci-api:$TAG .
sudo trivy image --severity CRITICAL --exit-code 1 isci-api:$TAG
sudo docker save isci-api:$TAG | sudo k3s ctr images import -
kubectl set image deployment/isci-api api=isci-api:$TAG
kubectl rollout status deployment/isci-api
