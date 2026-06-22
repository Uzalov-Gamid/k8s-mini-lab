# K8s Mini Lab

Small Kubernetes lab for deploying a FastAPI service. It includes a containerized app, manifests, a sample secret, and CI checks for tests and YAML parsing.

## Stack

- FastAPI
- Docker
- Kubernetes manifests
- ConfigMap and Secret example
- Service and Ingress
- pytest

## Project structure

```text
app/        FastAPI application
k8s/        Kubernetes manifests
scripts/    Helper scripts
tests/      Python tests
```

## Run locally with Docker

```bash
docker build -t k8s-mini-lab:local .
docker run --rm -p 8000:8000 k8s-mini-lab:local
```

Open:

- http://localhost:8000
- http://localhost:8000/health

## Deploy to Kubernetes

With a local cluster such as kind or minikube:

```bash
kubectl apply -k k8s
kubectl get pods -n k8s-mini-lab
kubectl port-forward -n k8s-mini-lab service/k8s-mini-lab 8000:80
```

Then open:

```text
http://localhost:8000
```

## Validate manifests

```bash
python scripts/validate_k8s_yaml.py
```

## Tests

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
pytest
python scripts/validate_k8s_yaml.py
```

## What this MVP demonstrates

- Basic Kubernetes deployment layout
- App configuration through ConfigMap
- Secret example without real sensitive values
- Service and Ingress resources
- CI-friendly manifest validation

