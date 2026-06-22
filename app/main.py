import os

from fastapi import FastAPI


app = FastAPI(title="K8s Mini Lab API", version="0.1.0")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": os.getenv("APP_NAME", "k8s-mini-lab"),
        "environment": os.getenv("APP_ENV", "local"),
        "version": os.getenv("APP_VERSION", "0.1.0"),
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

