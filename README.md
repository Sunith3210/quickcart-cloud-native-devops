<div align="center">

# QuickCart Â· Beyond Ordinary

**Premium technology storefront Â· Cloud-native delivery with Azure DevOps**

Enhanced and maintained by [Sunith3210](https://github.com/Sunith3210).

A modern Flask shopping demo with illustrated products, automated tests, an offline container build and Kubernetes deployment pipelines.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.1-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Linux-2496ED?logo=docker&logoColor=white)
![Azure DevOps](https://img.shields.io/badge/Azure_DevOps-YAML-0078D7?logo=azuredevops&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-AKS-326CE5?logo=kubernetes&logoColor=white)
![Tests](https://img.shields.io/badge/Local_tests-9%2F9_passed-16803C)

[Architecture](#architecture) Â· [Run locally](#run-locally) Â· [Docker](#docker-offline-dependency-build) Â· [Azure setup](#azure-devops-and-aks-setup) Â· [Validation](#validation-record) Â· [Troubleshooting](#troubleshooting)

</div>

![QuickCart premium storefront design preview](docs/storefront-preview.png)

*Design preview of the upgraded storefront. Product illustrations are conceptual artwork, not official product photographs or live inventory.*

## Overview

QuickCart is a premium technology storefront and cloud-native engineering demo that brings together responsive web design, automated testing, authenticated package management, containerization and Kubernetes delivery.

This edition combines a redesigned storefront with a Flask catalogue and JSON APIs, a nine-case regression suite, Azure Artifacts integration and manual CI/CD pipelines. Engineering improvements include nested application working directories, validated deployment parameters, strict shell error handling and resilient Kubernetes health probes.

> **Scope:** Local application, tests, YAML parsing and Docker execution have been validated. The modified Azure pipelines have not yet been executed against a live Azure Artifacts feed, ACR or AKS cluster. This is not a live commerce service or a production-ready payment platform.

## Features

| Storefront | Engineering |
| --- | --- |
| Premium minimalist, Apple-inspired layout | Flask 3.1.1 and Python 3.12 |
| Embedded SVG phone, tablet, laptop and accessory illustrations | Gunicorn 23.0.0 container runtime |
| Floating hero and hover transitions | Nine original Pytest regression cases |
| Responsive desktop and mobile layout | Azure Artifacts Python feed authentication |
| Four product categories and 16 original catalogue entries | Wheelhouse-based offline pip installation |
| Client-side product search and shopping bag | Build-ID image tagging and ACR publication |
| Local browser cart storage and subtotal | Parameterized manual CD to Dev or Prod |
| Version and host identification | Rolling updates and three probe types |
| Custom not-found page | Strict shell error handling and image-tag validation |

The shopping bag stores demo state in the browser; it does not create orders, collect payment details, reserve stock or synchronize carts across users or devices. The original catalogue prices are educational data, not current retail quotes. All required storefront assets are embedded in the application template, so the UI does not depend on an external image CDN at runtime.

## Architecture

```mermaid
flowchart TD
    A[GitHub repository / Azure Pipelines source] -->|Manually run CI| B[Test stage]
    F[Azure Artifacts Python feed] -->|Authenticated pip| B
    B --> C{All tests passed?}
    C -->|No| X[Skip BuildPush]
    C -->|Yes| D[Download Linux wheels]
    F --> D
    D --> E[Docker build using wheelhouse]
    E --> G[ACR: quickcart-web with CI Build ID]
    G --> H[Manually run CD with selected image tag]
    H --> I{Target environment}
    I -->|dev| J[AKS namespace quickcart-dev]
    I -->|prod| K[AKS namespace quickcart-prod]
    J --> L[LoadBalancer service port 80]
    K --> M[LoadBalancer service port 80]
```

### Delivery model

1. A developer changes code in the repository and selects the desired branch for a manual CI run.
2. CI restores Python packages, runs tests and publishes JUnit results.
3. A successful Test stage enables BuildPush. The build job downloads compatible wheel packages, builds the image, and pushes the image with the CI Build ID as its tag.
4. An operator manually starts CD with the published numeric image tag and either `dev` or `prod`.
5. CD verifies the image, connects to the AKS cluster, renders the image placeholder in the deployment manifest, applies resources, and waits for rollout completion.
6. To promote a validated image, manually run CD again with the **same CI image tag** and `prod`. The configuration does not enforce an automatic Dev-before-Prod gate; production approval checks may be configured separately.

Both YAML pipelines have `trigger: none` and `pr: none`. No GitHub Actions workflow or automatic pipeline-completion trigger is included. GitHub is the source host; Azure Pipelines is the CI/CD engine.

## Repository structure

```text
quickcart-cloud-native-devops/
â”œâ”€â”€ README.md                         # Project documentation
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ storefront-preview.png        # Illustrative UI preview
â””â”€â”€ QuickCart/                        # Application/build context
    â”œâ”€â”€ app.py                        # Flask backend, HTML/CSS/SVG/JS
    â”œâ”€â”€ requirements.txt              # Runtime dependencies
    â”œâ”€â”€ requirements-dev.txt          # Test dependencies
    â”œâ”€â”€ pytest.ini                    # Pytest discovery settings
    â”œâ”€â”€ tests/
    â”‚   â””â”€â”€ test_app.py               # Original regression tests
    â”œâ”€â”€ Dockerfile                    # Offline dependency installation
    â”œâ”€â”€ .dockerignore                 # Allowed files in Docker context
    â”œâ”€â”€ .gitignore                    # Generated and sensitive file exclusions
    â”œâ”€â”€ README.md                     # Application quick-start guide
    â”œâ”€â”€ k8s/
    â”‚   â”œâ”€â”€ deployment.yaml           # Two replicas, rolling update and probes
    â”‚   â””â”€â”€ service.yaml              # External service: 80 -> 8000
    â””â”€â”€ pipelines/
        â”œâ”€â”€ ci.yml                    # Tests, wheelhouse, Docker and ACR
        â””â”€â”€ cd-aks.yml                # Manual, parameterized AKS deployment
```

`wheelhouse/`, `.venv/`, test output and caches are generated locally and are intentionally not committed. All path-sensitive CI/CD steps use `$(Build.SourcesDirectory)/QuickCart` when the entire repository is checked out. The Azure pipeline YAML files live in the nested directory, not at repository root.

## Technology stack

| Component | Responsibility |
| --- | --- |
| Python 3.12 | Application runtime |
| Flask 3.1.1 | Web routes, templates and JSON APIs |
| HTML / CSS / SVG / JavaScript | Storefront and client-side interactions |
| Pytest | Regression testing; 9.2.0 used in the recorded local run |
| Gunicorn 23.0.0 | Linux WSGI server |
| Docker | Repeatable container packaging |
| Azure Artifacts | Authenticated Python package feed |
| Azure Pipelines | CI and CD orchestration |
| Azure Container Registry (ACR) | Versioned image storage |
| Azure Kubernetes Service (AKS) | Application orchestration |
| Azure Resource Manager connection | Azure authentication for pipeline tasks |

Runtime versions above reflect the current requirements; the development Pytest requirement is not pinned. Transitive dependencies and the Python base image tag are not locked to an immutable digest. Dependency updates should be audited and regression-tested before adoption.

## Run locally

### Prerequisites

- Git, Python 3.12 and pip.
- Docker Desktop in Linux-container mode for the Docker workflow only.
- Azure resources are not needed to run the local application or tests.

### 1. Clone the repository

```bash
git clone https://github.com/Sunith3210/quickcart-cloud-native-devops.git
cd quickcart-cloud-native-devops/QuickCart
```

### 2. Create an isolated Python environment

**Windows â€” Git Bash**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Linux / macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install and test

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -v
python -m compileall app.py tests
```

For local development this uses the configured pip index (normally public PyPI). The CI workflow separately uses the Azure Artifacts feed. Never embed feed tokens in requirements or source code.

### 4. Launch the storefront

```bash
python -m flask --app app run --port 8000
```

Open [http://localhost:8000/](http://localhost:8000/). Stop the development server with `Ctrl+C` before starting a Docker container using port 8000. Flask's development server is for local use; the Dockerfile uses Gunicorn.

### Endpoints

| Method | Path | Purpose | Expected status |
| --- | --- | --- | --- |
| GET | `/` | Home and collections | 200 |
| GET | `/mobiles` | Phone catalogue | 200 |
| GET | `/tablets` | Tablet catalogue | 200 |
| GET | `/laptops` | Laptop catalogue | 200 |
| GET | `/accessories` | Accessories catalogue | 200 |
| GET | `/api/products` | Full JSON catalogue grouped by category | 200 |
| GET | `/api/products/mobiles` | Example category API | 200 |
| GET | `/health` | Health and application version | 200 |
| GET | `/unknown` | Custom error page | 404 |
| GET | `/api/products/unknown` | JSON error for invalid category | 404 |

The default application version is `1.0`; the existing Python backend reads `APP_VERSION` from the environment when set. Image tags are CI Build IDs and are distinct from the application's display version.

Example health response:

```json
{"status":"healthy","version":"1.0"}
```

## Docker: offline dependency build

The Dockerfile installs from a local wheelhouse using `--no-index` and `--find-links`. The dependency-download step must occur **before** the build. This is offline *pip installation*, not a guarantee that the entire build or image pull is network-free.

### Windows PowerShell (tested)

Start Docker Desktop. Open PowerShell and change to the actual cloned application folder (adjust the path if cloned elsewhere):

```powershell
cd "$HOME\Downloads\quickcart-cloud-native-devops\QuickCart"
Get-Location
Get-ChildItem
docker version
```

The directory must contain `Dockerfile`, `app.py` and `requirements.txt`. Do not run the bind mount from `C:\Windows\System32`.

Download Linux-compatible wheels inside the same Python image used by the Dockerfile:

```powershell
New-Item -ItemType Directory -Force wheelhouse | Out-Null
docker run --rm --mount "type=bind,source=$($PWD.Path),target=/app" --workdir /app python:3.12-slim python -m pip download --only-binary=:all: --dest wheelhouse -r requirements.txt
Get-ChildItem wheelhouse
```

Build and start the container:

```powershell
docker build -t quickcart-web:1.0 .
docker run -d --name quickcart-local -p 127.0.0.1:8000:8000 quickcart-web:1.0
docker ps
docker logs quickcart-local
curl.exe http://localhost:8000/health
```

The loopback-only port binding above is recommended for local testing; the recorded lab used `-p 8000:8000`. Both expose the service on localhost, but the latter may also expose it on other host interfaces.

### Linux / macOS (Docker CLI equivalent)

From `QuickCart/`:

```bash
mkdir -p wheelhouse
docker run --rm --mount "type=bind,source=$(pwd),target=/app" \
  --workdir /app python:3.12-slim \
  python -m pip download --only-binary=:all: --dest wheelhouse -r requirements.txt
docker build -t quickcart-web:1.0 .
docker run -d --name quickcart-local -p 127.0.0.1:8000:8000 quickcart-web:1.0
curl http://localhost:8000/health
```

Use matching download/build architecture; AKS nodes in the intended lab are assumed to support the built image architecture. For cross-architecture builds, explicitly select the target platform and download compatible wheels. Regenerate the wheelhouse when changing dependencies or platforms.

### Stop local runtime

The commands below use the container name from the new quick-start example. For an existing container created under another name, use `docker ps -a` to find it and substitute that exact name.

```bash
docker stop quickcart-local
docker rm quickcart-local
```

Optionally remove only the demo image using `docker image rm quickcart-web:1.0`. No global Docker prune is required.

## Azure DevOps and AKS setup

> The following is a recreation guide, not evidence of a new Azure deployment. Creating an AKS node pool, ACR or public LoadBalancer may incur costs. These resources are not needed for local use.

### 1. Configure the required services

| Setting in the YAML | Default lab value |
| --- | --- |
| Azure DevOps project / feed | `QuickCart/quickcart-python` |
| ARM service connection | `sc-quickcart` |
| Azure resource group for AKS | `rg-aks-lab` |
| AKS cluster | `aks-quickcart` |
| ACR name | `quickcartacreas2026` |
| Container image repository | `quickcart-web` |
| Dev environment / namespace | `aks-dev` / `quickcart-dev` |
| Prod environment / namespace | `aks-prod` / `quickcart-prod` |
| Hosted agent | `ubuntu-latest` |

These names are configurable lab defaults, not proof that resources exist. ACR names are globally unique; substitute your own available registry name consistently in **both** pipeline files. The image URL construction assumes the registry uses the corresponding `<name>.azurecr.io` login server; confirm the actual login server (some registry configurations use a different hostname) and update image construction if needed.

### 2. Prepare the Azure Artifacts feed

1. In Azure DevOps, create or open the intended project. Connect the GitHub repository to Azure Pipelines with the appropriate GitHub authorization, or import the **entire** repository into Azure Repos without flattening `QuickCart/`.
2. In **Artifacts**, create a project-scoped Python-compatible feed named `quickcart-python`, or select your existing feed and edit `artifactFeeds` in both CI jobs.
3. Ensure the feed contains the required runtime and test packages, or configure PyPI as an upstream source so the feed can obtain missing versions.
4. Grant the build identity Feed Reader access for existing packages or Feed and Upstream Reader (Collaborator) if it must save new upstream versions. Review cross-project permissions if applicable.
5. The CI's `PipAuthenticate@1` runs independently in each job before pip commands. Authentication is provided by the pipeline, not a token stored in Git.

### 3. Prepare ACR, AKS and authentication

1. In Azure Portal, create/select the intended resource group, registry and AKS cluster. Choose sizes and regions appropriate to the subscription; confirm quota and cost first.
2. Ensure the AKS kubelet identity has image-pull permissions on the registry (for example, `AcrPull` in classic registry RBAC mode; use the corresponding repository reader permissions for ABAC-enabled registries).
3. In Azure DevOps **Project settings > Service connections**, create an Azure Resource Manager connection named `sc-quickcart`. Workload identity federation is preferred where supported. Scope it appropriately rather than granting unnecessary subscription-wide access.
4. Grant the connection identity the registry permissions required to push and check image metadata, obtain AKS user credentials and manage the intended Kubernetes resources. Azure resource permissions alone may not grant Kubernetes API access; configure AKS RBAC for namespaces, Deployments and Services as needed.
5. Ensure the build agent can reach the registry and AKS API endpoint. For a private cluster or registry, use an appropriately network-connected agent. Entra-enabled clusters require `kubelogin` on the deployment agent; install it if the agent image lacks it.
6. Under **Pipelines > Environments**, create `aks-dev` and `aks-prod`. The deployment jobs track these environments while Azure CLI applies resources to the actual Kubernetes namespaces. An environment may be created with Resource set to None for this deployment model. Authorize the specific pipeline to use the environments and service connection when prompted.

### 4. Create the CI pipeline

In Azure DevOps, choose **Pipelines > New pipeline**, select the GitHub repository (or the full Azure Repos import), then select the existing YAML file `QuickCart/pipelines/ci.yml`. Save and name the pipeline, for example `quickcart-ci`. Run it manually from the branch containing the corrected files.

| Stage / task | Purpose |
| --- | --- |
| `Test` | Checkout; select Python 3.12; authenticate feed; install packages; run Pytest |
| `PublishTestResults@2` | Publish JUnit XML from the QuickCart folder; fail on failed or missing results |
| `BuildPush` | Run only after `Test` succeeds |
| `PipAuthenticate@1` | Authenticate the separate build job to the Python feed |
| Wheel download | Populate `QuickCart/wheelhouse` with binary distributions |
| `AzureCLI@2` | Authenticate ACR, build in QuickCart context, push the image |

The image tag is `$(Build.BuildId)` from the CI pipeline. Save the numeric ID from a successful CI run. An unsuccessful test stage must not publish an image through the subsequent BuildPush stage; this is a configured behavior, not an intentionally failed CI experiment from this repository.

### 5. Create and run the CD pipeline

Create another pipeline using the existing file `QuickCart/pipelines/cd-aks.yml` and name it, for example, `quickcart-cd`. Select **Run pipeline** and enter a successful CI Build ID as the image tag. Choose `dev` first.

The corrected CD script validates the numeric tag, checks ACR image availability, fetches cluster credentials, handles managed Entra authentication when applicable, creates the namespace if necessary, renders `IMAGE_PLACEHOLDER` into a temporary Deployment manifest, applies both manifests, and waits up to 300 seconds for rollout.

After Dev validation, manually run the same CD pipeline with the same numeric image tag and environment `prod`. No second build is required for promotion. For a real release process, configure production approvals and enforce environment sequencing separately.

## Kubernetes deployment

The Deployment and Service names are both `quickcart-web`. The application runs on port 8000; the Service exposes port 80 with a matching `app: quickcart-web` selector.

| Configuration | Value |
| --- | --- |
| Replicas | 2 per deployed namespace |
| Rolling update | maxSurge 1 / maxUnavailable 0 |
| CPU request / limit | 100m / 500m |
| Memory request / limit | 128Mi / 256Mi |
| Image field | IMAGE_PLACEHOLDER (rendered by CD) |
| Startup probe | `/health`, timeout 5s, period 10s, threshold 12 |
| Readiness probe | `/health`, timeout 5s, period 5s, threshold 3 |
| Liveness probe | `/health`, timeout 5s, period 15s, threshold 5 |
| Service | LoadBalancer, port 80 -> 8000 |

Startup probes allow time for application initialization; readiness controls traffic eligibility; liveness can restart an unhealthy container. These settings improve tolerance for slow responses but cannot guarantee application availability under all load conditions. Two replicas on a single node do not provide node-level high availability.

### Verification after a future Azure deployment

Run only after the target cluster exists, you have authorized credentials, and CD has applied the manifests:

```bash
az aks get-credentials -g rg-aks-lab -n aks-quickcart --overwrite-existing
kubectl get deployments,pods,svc -n quickcart-dev -o wide
kubectl rollout status deployment/quickcart-web -n quickcart-dev --timeout=300s
kubectl get deployments,pods,svc -n quickcart-prod -o wide
kubectl get deployment quickcart-web -n quickcart-dev -o jsonpath='{.spec.template.spec.containers[0].image}'
kubectl get deployment quickcart-web -n quickcart-prod -o jsonpath='{.spec.template.spec.containers[0].image}'
```

Open the external IP of each Service in a browser and check `/health`. Use the actual resource names if changed. Do not directly apply the unrendered `deployment.yaml`, as `IMAGE_PLACEHOLDER` is not a usable image reference. LoadBalancer services expose the demo over HTTP unless TLS and additional access controls are configured.

### Rollback

If a future release fails, select a previous known-good, retained CI Build ID and rerun the manual CD pipeline for the affected environment. Validate rollout and health again. The cluster must be able to pull that image; don't delete rollback images prematurely.

## Validation record

Local evidence recorded on December 10, 2026, after the frontend and pipeline corrections:

| Check | Observed result |
| --- | --- |
| Original application regression tests | 9 passed, 1.05 seconds after UI upgrade |
| Browser requests | Home and category pages, `/health`, `/api/products`: HTTP 200; `/unknown`: expected 404 |
| Linux wheelhouse | 9 runtime dependency wheels downloaded |
| Docker build | 11/11 steps completed in 9.5 seconds |
| Offline pip install | Successful using `--no-index` |
| Local Docker image | Version 1.0 built successfully (local test tag) |
| Local container | Running Gunicorn on port 8000 |
| Container health response | `{"status":"healthy","version":"1.0"}` |
| YAML syntax | All 4 pipeline and manifest files parsed |
| Git whitespace check | `git diff --check` produced no errors |
| Live Azure Artifacts / ACR / AKS execution | Not performed for this repository after corrections |

### Repeat the YAML parsing check

With the virtual environment active and from `QuickCart/`:

```bash
python -m pip install pyyaml
python - <<'PY'
from pathlib import Path
import yaml
for folder in ('pipelines', 'k8s'):
    for file in sorted(Path(folder).glob('*.y*ml')):
        yaml.safe_load(file.read_text(encoding='utf-8'))
        print(f'PASS: {file}')
PY
```

This verifies YAML parsing only. Azure Pipelines expression/schema validation, live cloud authentication and Kubernetes server-side validation need their respective environments. The nine tests exercise Flask routes and the API, not every JavaScript interaction, cloud permission or failure condition.

## Troubleshooting

| Symptom | Cause / investigation | Resolution |
| --- | --- | --- |
| `requirements.txt` or Dockerfile not found in CI | Full repository has nested application folder | Use `$(Build.SourcesDirectory)/QuickCart` for application scripts |
| No published JUnit test results | Test XML written under QuickCart | Set `searchFolder` in PublishTestResults |
| `COPY wheelhouse/` fails | Packages not downloaded into build context | Generate wheels in QuickCart/wheelhouse first |
| Git Bash converts `/app` to `C:/Program Files/Git/app` | MSYS path conversion observed locally | Use the PowerShell Docker commands above |
| Permission denied writing `/app/wheelhouse` | PowerShell was in Windows System32 when mounting | Change to the actual QuickCart directory before running Docker; no administrator rights needed |
| Wrong wheel platform | Windows wheels used in Linux image | Download wheels inside matching Linux Python container |
| Port 8000 already in use | Flask or another container owns the port | Stop the relevant process or use a different host port |
| Feed authentication fails | Feed unavailable or build identity lacks permissions | Confirm `artifactFeeds`, upstream access and build-service role |
| ACR push or image lookup fails | Registry name, access or image tag issue | Check login server, permissions and CI tag |
| `kubelogin` or AKS authorization fails | Agent tool or RBAC prerequisites missing | Install kubelogin if required and verify Azure/Kubernetes permissions; do not suppress errors |
| CD cannot find manifests | Wrong checkout working directory | Use the nested QuickCart path |
| Pods are unready / restarting | Probe, application, CPU or memory issue | Inspect pod events, previous logs and `/health`; tune resources based on evidence |
| External IP pending | LoadBalancer provisioning or networking issue | Inspect Service events and Azure quota/network permissions |

The Git Bash conversion and incorrect PowerShell directory were actual local errors fixed during validation. The Azure-related troubleshooting entries are guidance for future runs, not claims that those failures were reproduced in this edition.

## Security and production considerations

- No feed credentials, PATs, private keys, virtual environments or generated wheels should be committed. `.gitignore` helps prevent accidental inclusion; it is not a secret scanner.
- The Docker context is allowlisted by `.dockerignore`, limiting it to the application, requirements, Dockerfile and wheelhouse.
- Use least-privilege Azure service connections and Kubernetes identities. Restrict production access and avoid public HTTP for real customer data.
- Before real production use, scan dependencies and images, pin/lock dependencies and base images, run the container as a non-root user, configure TLS, resource budgets, network policies, logging, monitoring, reliable rollout controls and approval checks. These are recommendations, not implemented guarantees.
- The demo has no customer authentication, payment processing, persistent database, order fulfillment or server-side shopping cart.

## Cleanup and costs

Local Docker testing needs no Azure subscription. If you create cloud resources later, retain necessary source and run evidence first, then delete only the dedicated lab resource group(s) and verify the AKS-managed node resource group is also removed. If you created a dedicated service connection, feed, organization or Entra identity, review and remove only those no longer needed. Do not delete shared infrastructure or an unrelated subscription. Check Azure Cost Management and Azure DevOps billing separately; past charges may appear after cleanup.

## Project provenance and contributions

- **Repository Owner & Maintainer:** [Sunith3210](https://github.com/Sunith3210). Originally adapted from an Azure DevOps training project by [Pallavi401097](https://github.com/Pallavi401097/AzureDevOps-CICD-Demo).
- **Project Development:** Premium storefront design, cloud-native CI/CD enhancements, Docker containerization, Kubernetes reliability improvements, automated testing and technical documentation.

Work on a separate branch, run regression tests and review the diff before opening a pull request. Respect the upstream project and its applicable licensing terms. No new license is asserted over inherited source code; obtain any necessary permissions before redistribution or commercial reuse. This project is not affiliated with Apple or the product brands referenced in the sample catalogue.

## References

- [Azure Pipelines â€” Python pip authentication](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/package/pip-authenticate?view=azure-devops)
- [Azure Artifacts â€” feed permissions](https://learn.microsoft.com/en-us/azure/devops/artifacts/feeds/feed-permissions)
- [AKS and ACR integration](https://learn.microsoft.com/en-us/azure/aks/cluster-container-registry-integration)
- [Kubernetes â€” liveness, readiness and startup probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)
- [Docker â€” bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)

---

<div align="center">

**QuickCart Â· From storefront design to container delivery**

Built for learning, validated locally, ready for further cloud integration testing.

</div>
