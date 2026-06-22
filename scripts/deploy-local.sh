#!/usr/bin/env bash
set -euo pipefail

image=${1:-k8s-mini-lab:local}

docker build -t "$image" .
kubectl apply -k k8s
kubectl rollout status deployment/k8s-mini-lab -n k8s-mini-lab

