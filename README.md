# Burnament administration

The tournament control repository. Administration owns reviewed experiment requests,
the model registry, shared contracts and result acceptance. Models remain separate
repositories; they own their engines, containers, input adapters and run outputs.

```text
administration- / reviewed request + pinned worker commit
    → model repository / tournament.yml
    → result bundle + receipt / GitHub Actions artifact
    → administration- / verified return + acceptance record
    → durable data lake and reviewed cross-model analysis (not yet configured)
```

[Model status table](docs/model-status.md) · [Automatically refreshed status site](https://burnament.github.io/administration-/model-status/)

## Local checks

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
mkdocs build --strict
```

`requests/integration-smoke.json` is a synthetic integration test. Replace its zero
`target_commit` with the reviewed full SHA of the model repository after committing
and publishing its worker workflow. Keep `target_ref` pointing to a branch/tag at that
SHA. The zero placeholder deliberately cannot dispatch. `config/registry.json` permits
only explicitly registered model repositories.

```sh
burnament-admin validate requests/integration-smoke.json
# Explicitly starts a GitHub workflow; requires gh and a scoped GH_TOKEN:
burnament-admin run requests/integration-smoke.json --output inbox/smoke-001
```

Alternatively run **Coordinate tournament request** in Actions. Configure
`BURNAMENT_WORKER_TOKEN` with Actions read/write and Contents read on participating
worker repositories. Prefer short-lived GitHub App installation tokens at scale; the
starter accepts a fine-grained token stored as a secret. Do not pass it to the worker.
The coordinator dispatches, waits up to 30 minutes, downloads a named artifact and
recomputes metrics before accepting. A failed/expired/mismatched run is rejected.
The ordinary per-repository `GITHUB_TOKEN` does not provide cross-repository authority.

See [the coordination guide](docs/coordination.md), [contract ownership](docs/contracts.md)
and [existing ELMFIRE evidence](docs/elmfire-history.md). Shared schema snapshots are
under `src/firebench/schemas/`; each model adopts reviewed contract versions through PRs.

This first executable action is **normalize**: validate and return prepared perimeter
snapshots. It does not provision cloud resources, fetch real inputs or run a simulator.
Real simulation actions require model-specific adapters and tests. Artifacts expire;
archive accepted returns into durable object storage before retention ends.


## Organization responsibilities

The public front door and leaderboard presentation live in
[public_dashboard](https://github.com/Burnament/public_dashboard).
[Analytics](https://github.com/Burnament/analytics) owns scoring and evaluation.
Administration owns reusable CI/CD, orchestration, communication, acceptance and
[quality/AI transparency oversight](docs/quality.md). Each model owns its own site.
See [agent readiness](AGENTS.md) and `config/organization.json` for the repository map.

## Benchmark readiness

See [benchmark orchestration](docs/benchmark.md) for automated review/site builds and [the twelve-model data curation inventory](docs/data-curation.md) for shared and native input requirements.

Shared input discovery and bounded source reads now belong to [data_supply](https://github.com/Burnament/data_supply). The model template adopts admin-owned quality, Pages, worker and container definitions; see [coordination](docs/coordination.md) for rollout order.

## Goals, rules and current work

[Benchmark goals](docs/benchmark-goals.md) introduces the open arena and what each competition rewards. [Project progress](docs/project-progress.md) records implemented data streams, template/agent readiness, native checks, analytics and dashboard automation, with explicit launch gaps. [Official rules](docs/tournament-rules.md) and the [license/case-law dossier](docs/licenses.md) contain the detailed eligibility and rights-review context.

[Organization architecture](docs/architecture.md) explains validated shared inputs, parallel model tracks, standardized submissions, judging/publication, and the proposed future registration and federated contributor flow.
