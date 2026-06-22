from pathlib import Path

import yaml


def main() -> int:
    manifest_dir = Path("k8s")
    files = sorted(manifest_dir.glob("*.yaml"))
    if not files:
        raise SystemExit("no Kubernetes manifests found")

    for file in files:
        documents = list(yaml.safe_load_all(file.read_text(encoding="utf-8")))
        if not any(document for document in documents):
            raise SystemExit(f"empty manifest: {file}")

        for document in documents:
            if not document:
                continue
            if "apiVersion" not in document or "kind" not in document:
                raise SystemExit(f"invalid Kubernetes manifest: {file}")

    print(f"validated {len(files)} manifest files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

