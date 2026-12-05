# Request and return workflow

## Ownership

| Repository | Responsibility |
| --- | --- |
| `Burnament/administration-` | Model registry, experiment direction, canonical contracts, dispatch, intake and oversight; analytics owns judging and comparisons |
| All registered model repositories | Engine installation, inputs, model adapters, runs, polygon outputs, QA and model-specific website |
| `Burnament/data_supply` | Common data catalog, streaming access, source validation and receipts |
| `Burnament/analytics` | Board-specific scientific judging, comparisons and score exports |
| `Burnament/public_dashboard` | Public presentation of source-owned scores and context |
| `CU-ESIIL/on_growth_and_form` | Historical proposal and exploratory runs; reference source rather than a runtime dependency |

No submodules or sibling paths are required in deployed workflows. Contracts move through
reviewed version updates; requests go through workflow inputs; returned files come through
Actions artifacts. Large datasets and ensembles belong in object storage, not Git.

## Prepare and dispatch

Commit the worker implementation to its model repository and confirm `tournament.yml`
exists on the default branch. Pin a reviewed full worker commit in the admin request;
`target_ref` must resolve to it. The worker rejects a different execution commit, so a
moving branch fails safely instead of executing an unreviewed version.

Each request specifies an immutable request/run identity, campaign, model/scenario,
allowed action, purpose, prepared manifest and polygon paths, and exact snapshot times.
The target must appear in `config/registry.json`. Paths resolve inside the worker checkout;
absolute escapes, traversal and symlink escapes are rejected. There are no shell command
fields. Environment variables carry workflow JSON; request text is never shell-evaluated.

The coordinator checks the current worker ref before dispatching, then generates a unique
correlation ID per dispatch attempt and finds the matching
workflow run, checks its commit, waits for success and downloads only that attempt's artifact.
Never blindly retry after a timeout: inspect/cancel the recorded worker run first. A request
ID identifies an experiment; transport IDs distinguish attempts. A timed-out admin job does
not automatically cancel a worker job. Current jobs normalize small prepared files and have
bounded timeouts; cloud simulation jobs will need explicit cancellation and budget policies.

## Return and acceptance

The returned directory contains `manifest.json`, `perimeters.geojson`, `metrics.csv`,
`qa.json` and `receipt.json`. The receipt embeds the original request, its canonical JSON
SHA-256, worker repository/commit and file hashes. Admin recomputes polygon metrics and
checks QA/count/cadence against the request instead of trusting the receipt alone.
GitHub run metadata establishes origin for remote intake; local receipt hashes alone are
integrity checks, not cryptographic identity attestations.

Accepted files are copied to a fresh ignored `inbox/` directory with `acceptance.json`.
The admin workflow uploads this verified return as an artifact. It never commits generated
results or silently overwrites a prior return. Integration-test and historical-review
returns are explicitly excluded from the tournament pool. Tournament intake rejects
synthetic IDs and placeholder hashes; all returns still require scientific review before
claims or pooled comparisons. No automatic observed-fire accuracy claim is made.

## Credentials and operations

Use a scoped `BURNAMENT_WORKER_TOKEN` secret for the coordinator. Grant worker Actions
read/write and Contents read only on the required repositories; do not expose this secret
in pull request jobs. A GitHub App can mint short-lived equivalent installation tokens.
The worker requires no admin write token: admin pulls the results back. Protect reviewed
request changes and workflow files with required reviews and passing CI.

GitHub artifact retention is 30 days here. Before running campaigns, select a durable lake,
archive receipts/logs/bundles and create a catalog keyed by request/run/time and source
repository. The current coordinator processes one request at a time; campaign fan-out,
queueing, failure registry and lake publication are follow-up integrations.

Transport uses the documented [workflow dispatch](https://cli.github.com/manual/gh_workflow_run),
[run listing](https://cli.github.com/manual/gh_run_list) and
[artifact download](https://cli.github.com/manual/gh_run_download) commands.

## Shared inputs and model starter workflows

The [data commons](https://burnament.github.io/data_supply/) owns shared source
registrations, the twelve-model data requirements, bounded streaming and subset
receipts. Models own native input conversion; the commons does not dispatch engines
or accept predictions. Register only real model repositories as workers.

New template callers also delegate to admin-owned `model-worker.yml` and
`model-container.yml`, alongside quality and Pages definitions. The shared worker
retains the existing pinned `normalize` request, correlation validation and expiring
return artifact. It does not implement simulation or durable result storage. Publish
reviewed administration definitions before adopting those callers downstream; pin
reviewed shared-workflow and data-commons commits for campaigns. Local validation
does not establish hosted execution or scientific approval.

The [organization architecture](architecture.md) places this transport in the complete flow and describes proposed external registration and federated contributor tracking. Those future services are not part of the current dispatch implementation.
