# python-fawkes-path

A deliberately minimal FastAPI service. It is **not** a Fawkes product feature — it exists to be run through the Fawkes Internal Developer Platform's full pipeline (CI build/lint/scan/test, GitOps continuous delivery, and observability) so the platform's own machinery can be validated end-to-end against a real, tiny, disposable example.

Desired-state Kubernetes manifests for this service live in a separate repo: [uFawkes/python-fawkes-path-gitops](https://github.com/uFawkes/python-fawkes-path-gitops), synced by ArgoCD.

## Endpoints
- `GET /` — hello-world response with the running version
- `GET /health`, `GET /ready` — liveness/readiness
- `GET /info` — service metadata
- `GET /metrics` — Prometheus metrics
- `GET /demo/span` — emits a sample OpenTelemetry trace span

## Where it runs
| Environment | Address |
| --- | --- |
| Staging | <https://python-fawkes-path-staging.apps.platform.ufawkes.dev> |
| Production | <https://python-fawkes-path-prod.apps.platform.ufawkes.dev> |

The Fawkes platform sets these addresses and their certificates from its own configuration ([uFawkes/fawkes#3738](https://github.com/uFawkes/fawkes/issues/3738)), so they aren't in the GitOps repo.

## Local development
```
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
pytest tests/unit
```

## CI/CD
Built and validated via [Tekton](https://tekton.dev) Pipelines running in the Fawkes cluster (see [uFawkes/fawkes#1659](https://github.com/uFawkes/fawkes/issues/1659) and related issues), not GitHub Actions. On a successful build, the pipeline opens a PR against [uFawkes/python-fawkes-path-gitops](https://github.com/uFawkes/python-fawkes-path-gitops) to bump the deployed image tag; ArgoCD syncs it to the cluster.

Every push to `main` is built and promoted to staging by the Fawkes golden path.
