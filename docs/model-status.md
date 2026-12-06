# Model competition status

**12 registered models · 0 fully ready.**

Updated: 2026-12-06T15:49:03.626724+00:00 · Source: local checkout preview. [Machine-readable snapshot](model-status.json).

Registration means a model track exists; it does not mean the engine works or that results are accepted. Fully ready requires a completed spread smoke and admin-reviewed data, rights and all-benchmark evidence for the exact source commit. CI is a separate software-health signal, not proof of scientific accuracy.

| Model | Overall state | Native engine | Data | Rights | All benchmarks | CI |
| --- | --- | --- | --- | --- | --- | --- |
| [elmfire](https://github.com/Burnament/elmfire) | partial: spread smoke | native-smoke-verified | pending | pending | pending | not collected |
| [farsite](https://github.com/Burnament/farsite) | partial: spread smoke | native-smoke-verified | pending | pending | pending | not collected |
| [flammap-mtt](https://github.com/Burnament/flammap-mtt) | setup / not assessed | build-or-platform-setup-needed | pending | pending | pending | not collected |
| [wise](https://github.com/Burnament/wise) | blocked: platform | blocked-platform-emulation | pending | pending | pending | not collected |
| [spark](https://github.com/Burnament/spark) | deferred: engine access | deferred-licensed | pending | pending | pending | not collected |
| [phoenix-rapidfire](https://github.com/Burnament/phoenix-rapidfire) | deferred: engine access | deferred-licensed | pending | pending | pending | not collected |
| [cell2fire](https://github.com/Burnament/cell2fire) | partial: spread smoke | native-smoke-verified | pending | pending | pending | not collected |
| [wrf-sfire](https://github.com/Burnament/wrf-sfire) | partial: spread smoke | native-smoke-verified | pending | pending | pending | not collected |
| [cawfe](https://github.com/Burnament/cawfe) | deferred: engine access | deferred-licensed | pending | pending | pending | not collected |
| [quic-fire](https://github.com/Burnament/quic-fire) | deferred: engine access | deferred-licensed | pending | pending | pending | not collected |
| [firetec](https://github.com/Burnament/firetec) | deferred: engine access | deferred-licensed | pending | pending | pending | not collected |
| [wfds](https://github.com/Burnament/wfds) | partial: component only | native-component-smoke-verified | pending | pending | pending | not collected |

## Missing parts and evidence

### elmfire

adapted idealized 64×64 constant-fuel smoke

- Review AGPL plus Commons Clause for the intended institutional/sponsored use.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- [Exploratory benchmark probes](https://github.com/Burnament/elmfire/blob/ec0d8d00472fdc13a62f08c235f24793323e3ff5/evidence/optimization-summary.json) exist; they do not establish historical skill or official eligibility.
- Smoke: completed; recorded 2026-12-05T16:33:29.146808+00:00.
- Inspected source: [ec0d8d00472f](https://github.com/Burnament/elmfire/tree/ec0d8d00472fdc13a62f08c235f24793323e3ff5).

### farsite

Pinned public fork; 24-hour constant-fuel review cohort and native Linux container verified; two-day initialized development hindcast completed but clipped.

- Execute the staged60-day case on an authorized JS2 runner; registration/storage/source publishing remain pending.
- Historical development inputs staged; initialized hindcast completion, units/time alignment and held-out cohort remain unreviewed.
- Approve exact public-fork/dependency/data rights and scenario validity.
- Complete effective parameter/default/fuel-coefficient and full resource inventory.
- Ratify common campaign, pin source versions and archive native/standardized artifacts durably.
- [Exploratory benchmark probes](https://github.com/Burnament/farsite/blob/6c5831972740554d0ea1aa251a0a875a86b0d016/evidence/optimization-summary.json) exist; they do not establish historical skill or official eligibility.
- Smoke: completed; recorded 2026-12-05T16:33:22.458489+00:00.
- Local checkout has uncommitted changes; this preview is not commit-pinned evidence.
- Inspected source: [6c5831972740](https://github.com/Burnament/farsite/tree/6c5831972740554d0ea1aa251a0a875a86b0d016).

### flammap-mtt

native engine/case not yet configured

- Approved distribution, installer terms and supported platform setup.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [46211c65aacc](https://github.com/Burnament/flammap-mtt/tree/46211c65aacc61671ed3cc6ac058c61067019a04).

### wise

Public 1.0.6-beta.6 amd64 package installed; CPU topology reports zero cores under local ARM emulation and adapted offline demo segfaults. Native x86_64 replay required.

- Native x86_64 replay; local ARM emulation failed.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [d4dfd8314418](https://github.com/Burnament/wise/tree/d4dfd8314418fddca7319adece3bc3d568a34087).

### spark

native engine/case not yet configured

- Approved engine package and access/procurement deferred at investigator direction.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [e992cb5b6e59](https://github.com/Burnament/spark/tree/e992cb5b6e59c940ddd247548c104e5fe814d6b4).

### phoenix-rapidfire

native engine/case not yet configured

- Approved engine package and access/procurement deferred at investigator direction.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [db61a99f69f6](https://github.com/Burnament/phoenix-rapidfire/tree/db61a99f69f639ae950b435c163920e2484bad58).

### cell2fire

upstream Sub40x40 one-realization smoke

- Verified CRS and ignition footprint satisfying the benchmark cap.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- [Exploratory benchmark probes](https://github.com/Burnament/cell2fire/blob/92eb28df35834b4a27dd14dec2e6d7c436b35bbe/evidence/optimization-summary.json) exist; they do not establish historical skill or official eligibility.
- Smoke: completed; recorded 2026-12-05T16:33:21.847926+00:00.
- Inspected source: [92eb28df3583](https://github.com/Burnament/cell2fire/tree/92eb28df35834b4a27dd14dec2e6d7c436b35bbe).

### wrf-sfire

Public Linux ARM64 build; adapted upstream hill ifire=1 SFIRE case shortened to 20 simulated seconds

- Valid initial burned snapshot for fastest-fire benchmark; historical adapter.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- [Exploratory benchmark probes](https://github.com/Burnament/wrf-sfire/blob/859ec6366f5510e48bcbb3f32a7e80a048d40203/evidence/optimization-summary.json) exist; they do not establish historical skill or official eligibility.
- Smoke: completed; recorded 2026-12-05T19:33:32.837067+00:00.
- Inspected source: [859ec6366f55](https://github.com/Burnament/wrf-sfire/tree/859ec6366f5510e48bcbb3f32a7e80a048d40203).

### cawfe

native engine/case not yet configured

- Approved engine package and access/procurement deferred at investigator direction.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [8f33191ed2ef](https://github.com/Burnament/cawfe/tree/8f33191ed2efb57a6a478339e8ca090e01c64fae).

### quic-fire

native engine/case not yet configured

- Approved engine package and access/procurement deferred at investigator direction.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [7260b75d5a8b](https://github.com/Burnament/quic-fire/tree/7260b75d5a8b5cb88d6ca0bde86c43f9e5751d6d).

### firetec

native engine/case not yet configured

- Approved engine package and access/procurement deferred at investigator direction.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Inspected source: [89dcec77c8b1](https://github.com/Burnament/firetec/tree/89dcec77c8b1daca81d7d82960b62c865c11086d).

### wfds

FDS 6.11.2 vegetation-convection component smoke; not a full legacy WFDS spread adapter

- Complete wildfire spread adapter; current evidence is a heat-transfer component only.
- Aligned historical fuels, weather, ignition and held-out burn sequences.
- Reviewed effective parameter/data inventory and matched benchmark outputs.
- Version-specific engine, dependency and dataset rights review for deployment and publication.
- Smoke: completed; recorded 2026-12-05T16:33:38.568331+00:00.
- Inspected source: [1cf8464fe293](https://github.com/Burnament/wfds/tree/1cf8464fe2930364f9b9c7ec978348ddf406a1c8).

## How this stays current

The model rows come from `config/organization.json` entries with role `model`. Registering a new model there automatically adds a row on the next build; missing profiles remain visible as not assessed. The existing Pages schedule refreshes this report every six hours, on main-branch pushes, manual runs and `repository-updated` dispatches. Refreshes publish to the admin website without committing generated snapshots back to Git.

Model owners maintain `config/native.json`, `evidence/native-smoke.json` and optional exploratory summaries. Administration maintains `config/model-status-reviews.json` for missing parts and the data/rights/all-benchmark review gates. Approval requires status `approved`, full `source_commit`, `reviewer`, `reviewed_at` and an HTTPS `evidence_url` in each gate; a changed model commit invalidates that approval. Review links must document the campaign, scenarios, benchmark outputs and permitted use scope. This roster reports review records, not legal adjudication or tournament acceptance.

Run `python automation/model_status.py` for a sibling-checkout preview, or add `--online` for public commit-pinned evidence and CI. Missing files, inaccessible repos and collection errors never become a passing readiness state. A historical smoke receipt remains dated evidence, not a fresh replay. Inspect the timestamp before relying on a saved snapshot.

[Launch readiness](project-progress.md) · [Rights register](licenses.md) · [Benchmark goals](benchmark-goals.md)
