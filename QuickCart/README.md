# QuickCart application — Developer quick start

This directory is the application root and Docker build context for the QuickCart educational storefront. The complete [project README](../README.md) contains the architecture, Azure Artifacts and AKS configuration, validation evidence, troubleshooting, credits and security notes.

![Storefront preview](../docs/storefront-preview.png)

## Run the Flask application

From this `QuickCart/` directory in Windows Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -v
python -m flask --app app run --port 8000
```

For Linux/macOS, use `python3.12 -m venv .venv` and `source .venv/bin/activate` instead.

Visit http://localhost:8000/ for the store, `/health` for application health, `/api/products` for the JSON catalogue, and `/mobiles`, `/tablets`, `/laptops` or `/accessories` to browse products. `/unknown` intentionally returns HTTP 404. Stop the Flask server before running Docker on the same port.

## Build and run the offline Docker image

Use **PowerShell** on Windows. Start Docker Desktop in Linux-container mode and change to this application folder first. The example assumes the repo is in Downloads:

```powershell
cd "$HOME\Downloads\quickcart-cloud-native-devops\QuickCart"
New-Item -ItemType Directory -Force wheelhouse | Out-Null
docker run --rm --mount "type=bind,source=$($PWD.Path),target=/app" --workdir /app python:3.12-slim python -m pip download --only-binary=:all: --dest wheelhouse -r requirements.txt
docker build -t quickcart-web:1.0 .
docker run -d --name quickcart-local -p 127.0.0.1:8000:8000 quickcart-web:1.0
curl.exe http://localhost:8000/health
```

The Dockerfile requires Linux-compatible wheel files. Do not use a Windows wheelhouse or run the bind-mount command from System32. The dependency download needs network access, while pip installation inside the image uses the downloaded wheelhouse without querying PyPI.

Stop and remove the test container when finished. If using a different container name, substitute that name:

```bash
docker stop quickcart-local
docker rm quickcart-local
```

## Pipeline entry points

| File | Purpose |
| --- | --- |
| [pipelines/ci.yml](pipelines/ci.yml) | Manual CI, tests, Azure Artifacts authentication, wheelhouse download and ACR push |
| [pipelines/cd-aks.yml](pipelines/cd-aks.yml) | Manual deployment of the selected numeric CI image tag to Dev or Prod |
| [k8s/deployment.yaml](k8s/deployment.yaml) | Deployment with two replicas and health probes; image placeholder rendered by CD |
| [k8s/service.yaml](k8s/service.yaml) | LoadBalancer service, port 80 to 8000 |

All pipeline paths assume checkout of the full repository, with this nested QuickCart folder. Azure services and credentials must be configured before running the pipelines. Refer to the [Azure setup guide](../README.md#azure-devops-and-aks-setup).

## Local validation summary

Nine original Pytest tests passed after the storefront update, all four YAML files parsed, and the offline Docker image built and responded successfully to `/health`. The modified cloud pipelines have not been executed live. See the [recorded results](../README.md#validation-record).

Maintained by [Sunith3210](https://github.com/Sunith3210). See the [project provenance and contributions](../README.md#project-provenance-and-contributions) section for source history. The shopping bag and catalogue are educational demonstrations, not a real store.
