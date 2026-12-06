# Project progress and launch readiness

Snapshot: **2026-12-05**. This page describes repository work and observed checks. It does not assert deployment, scientific validation, legal approval or a completed tournament. [Benchmark goals](benchmark-goals.md) explains the invitation; [official rules](tournament-rules.md) supplies the fine print.

## What is implemented

| Area | Repository-owned implementation | Current limit |
| --- | --- | --- |
| Organization and agents | Admin role registry, agent guides, sanitized append-only prompt logs, shared quality/Pages/worker/container workflows | Source changes require review/publishing; moving workflow refs are not final campaign pins |
| Run exchange | Pinned requests, normalized polygons, receipts, checksum/identity verification, immutable acceptance destinations | Shared worker normalizes prepared output; native simulation and adaptation remain model-owned |
| Scaling | Analytics anchored log–log fits, independent 1/2 and 2/3 boards, fixed measurement protocol, coverage rules and uncertainty | Draft campaign, no accepted real-model scaling cohort |
| Historical sequences | Exact-time geometry comparison, persistence baseline, cumulative observation sequences and held-out interpretation | Observation curation, rights, scenario identity and native hindcasts remain to be completed |
| Efficiency | Separate parameter/fitted-dimension, CPU/wall, dataset-count/input-byte and skill-yield boards, plus Pareto comparison | No complete reviewed matched cohort; declared command flags are not a full effective parameter inventory |
| Largest / fastest | Separate geometry-derived stress scores, horizon/cadence/domain/ignition checks, budgets and search-ledger reconciliation | Proposed scenarios/budgets; no accepted extreme entries; bounded unranked native searches are recorded separately |
| Data commons | `data_supply` catalog and twelve-model input inventory, bounded VASE/FIRED access, terrain STAC/COG windows and lazy gridMET subsets | Asset-specific rights, definitive event joins and production storage still need review |
| Public presentation | Source/provenance imports, scaling/historical views, efficiency boards and unranked native tracker, largest/fastest views | Local previews; no new hosted deployment is claimed |
| Template | Explicit model identity, safe preview/apply adoption, shared CI/CD callers, data-common links, native reporter and rules discovery | Deliberately contains no installed engine or scientific result |
| Rules and rights | Authoritative rulebook, machine intake policy, full generated offline copies, license register and primary-source case-law dossier | Rules proposed, rights review pending, procurement still deferred for selected engines |

## Data work and evidence

The model audit groups the native input needs for all twelve repositories. The maintained commons is [data_supply](https://github.com/Burnament/data_supply); admin's [curation audit](data-curation.md) preserves the original repository snapshot. Commons APIs prefer a mounted lake or bounded remote access, preserve source/subset receipts, and do not silently bulk-download datasets into Git.

Live checks exercised local and HTTP-range Fire VASE rows, cumulative FIRED event polygons, a bounded 3DEP terrain window and a small lazy gridMET subset. VASE's local and remote subset hashes agreed. Oversized/boundary-crossing requests are rejected rather than silently expanding the download. The inspected VASE lake is a specific version, not an assertion that it is the latest corrected study. Completed-fire features stay on the evaluation side of the prediction boundary. FIRED dates are observation dates, and reference/data licensing is still an explicit curation task.

## Native model readiness

| Model | Observed local state | Interpretation |
| --- | --- | --- |
| ELMFIRE | Pinned native build and adapted idealized 64×64 smoke completed | Positive arrival cells; current pinned license has AGPL text plus Commons Clause, correcting earlier EPL description |
| Cell2Fire | Pinned native build and upstream 40×40 sample completed | Burn grids produced; modern Eigen required C++17 build flags |
| FARSITE | Public fork built with recorded portability patch; shortened flatland smoke completed | Arrival/perimeter outputs produced; not the latest official distribution |
| WFDS slot | Official FDS 6.11.2 vegetation-convection component completed | Component heat-transfer smoke, not a complete legacy WFDS wildfire adapter |
| WRF-SFIRE | Pinned Linux ARM64 build and shortened upstream hill SFIRE case completed | `ifire=1`, 20 simulated seconds, native initialization plus simulation; historical adapter still pending |
| WISE | Public Linux package installed; local ARM emulation reports zero CPU cores and demo crashes | Native x86_64 replay required; no successful simulation claimed |
| FlamMap / MTT | Approved distribution/platform setup not completed | Do not substitute a different engine and retain its name |
| Spark, PHOENIX RapidFire, CAWFE, QUIC-Fire, FIRETEC | Deferred at investigator direction pending access/procurement | Missing costs/results remain unknown and unranked |

Successful native smoke receipts are kept as sanitized metadata in the owning model repository; raw engine caches and smoke outputs remain ignored local artifacts. Admin's `collect_native.py` can stage local metadata or fetch commit-pinned public profiles/receipts. Analytics exports the unranked tracker and the dashboard renders it. Different smoke workloads/hardware are deliberately not a speed ranking.

## Automation and review workflow

`automation/benchmark.py` recomputes scaling, historical, efficiency and stress exports in analytics, imports the results into the dashboard, builds the sites when requested, and writes a manifest of source commits, dirty state and export hashes. It does not run fire engines or deploy the preview. Shared Pages workflows recompute the appropriate source or imports at publication; source-pinned public native metadata collection is included in analytics delivery.

Shared quality/Pages installation invokes rules-reference checks. `automation/sync_rules.py` maintains full offline rulebook copies and digests in model repositories; agents can discover the whole rule suite from a single checkout. Admin intake checks rule acknowledgment, ratification and manifest-bound review scopes. Analytics checks rules acceptance again along with its board-specific geometry/provenance gates. These checks verify evidence structure, not the truth of a license claim or physical validity of a scenario.

## What remains before a real tournament

1. Review and publish coordinated source changes; verify hosted CI/Pages and pin reviewed workflow, rules and scoring commits.
2. Finish the public engine platform gaps and procure approved packages for deferred engines. Preserve exact EULAs, component terms and written comparative-publication permissions.
3. Curate observations and streamable predictive inputs with confirmed rights, citations and scenario/event mappings. Prepare model-native inputs without leaking future observations.
4. Complete each effective parameter/data inventory and resource scope. Build and independently replay native-to-polygon adapters on the common scenarios.
5. Ratify budgets, deadlines, review/appeal authority and campaign settings. Lock scenario hashes, hardware and replicates. Keep search attempts/failures in complete ledgers.
6. Accept real bundles, archive them durably, evaluate matched cohorts, inspect uncertainty and publish appropriately qualified ranks. Keep empty boards honest until those conditions hold.

Software test results are recorded in repository prompt logs and CI; they do not establish fire-model accuracy. No scores, approvals, costs or scientific improvements have been invented to fill these gaps.

## Architecture and future enrollment

The [architecture section](architecture.md) documents the complete cross-repository evidence flow, parallel model/improvement tracks, ownership boundaries and proposed registration/contributor federation. Registration and identity/credit collection remain design work; no new registration service or repository has been created.

## Cross-repository cleanup

The [maintenance audit](maintenance.md) records registry/worker/CI corrections, Docker-context exclusions, site payload reductions and documentation reconciliation across all 17 registered repositories. `automation/check_connections.py` verifies the local handoffs without claiming hosted execution.

## Native search follow-through

[Benchmark-specific optimization](optimization.md) records 97 actual native executions, four failures and 72 geometry-checked diagnostic exports across four spread integrations. No probe is promoted into official standings. The [analytics record](https://burnament.github.io/analytics/exploration/) retains configurations, hashes, observed costs and unfulfilled historical/ROI requirements.

## Living model status

The [model status table](model-status.md) is generated from the role registry, model-owned native evidence and admin review gates. It lists new registrations automatically, exposes missing parts and collection errors, and keeps software CI health separate from benchmark readiness. Admin Pages refreshes public commit-pinned evidence every six hours and on update events.
