# Benchmark-specific search orchestration

The first bounded native search is recorded in the [analytics exploration report](https://burnament.github.io/analytics/exploration/). It is not an accepted tournament campaign: rules/campaigns remain proposed/draft, and none of these probes enters official standings.

## Responsibility and flow

1. `automation/prepare_search_inputs.py` calls data supply's bounded lazy gridMET adapter. The initial search consumed three days, four variables and 48 cells per variable, not annual downloads. Its subset/catalog hashes and source selection are recorded without publishing raw arrays.
2. Model-owned `prepare_search.py` creates immutable native cases for independent ½, ⅔, largest, fastest and compute objectives. `automation/explore_models.py` dispatches local model entry points with time/CPU limits and stores per-attempt ledgers. It does not run untrusted shell strings or create acceptance records.
3. Model-owned adapters extract native clocks, units and burned-area semantics. Administration supplies the generic polygon/receipt export helper; analytics recomputes the metrics and validates geometry/accounting bindings. Source-specific interpretation stays with models.
4. `burnament_analytics.exploration` describes the probes separately from official scoring. Per-model refinement selections, unsuccessful proposals and replayed/superseded cohorts stay visible. The dashboard's official tables remain unchanged.

The final ledger contains **97 native executions: 93 completed and four failed**, with **72 selected diagnostic exports**. The native process CPU sum was about **491 seconds**, excluding preparation, builds, network and training. This is an observed local resource total, not a cross-model efficiency ranking.

## Search design and outcomes

The initial pass used two candidates per objective in ELMFIRE, FARSITE, Cell2Fire and WRF-SFIRE. Refinements kept each cohort's declared measurement horizon/cadence fixed; a longer WRF cohort was separately declared and applied uniformly rather than selecting a fit window after seeing a slope. Different models still have different exploratory tasks, so these values do not produce an overall leaderboard.

Cell2Fire's closest ⅔ probe reached an exponent near **0.66658**; ELMFIRE's closest ½ probe was about **0.52511**. An ELMFIRE fuel/direction variant increased newly burned area from 26,875 to 130,625 m² at the same 30-minute horizon. These are scenario/configuration findings, not established scientific improvements or historic predictive accuracy. Native code and configuration changes are identified in the model summaries.

Important corrections came from checking semantics: Cell2Fire output counters were replaced by a successful-ignition trace in an isolated build; WRF zero-valued ghost cells were excluded; FARSITE small point seeds did not spread, and a proposed resolution setting was rejected by the engine. The failed and zero-growth attempts are retained rather than hidden. WRF diagnostic-field suppression reduced a representative output from about 261 MB to 10 MB.

## What is still needed

Historical optimization requires aligned predictive fuel, forcing and ignition inputs plus held-out burn sequences. Do not tune against evaluation perimeters, replace fuel with undisclosed observations, or infer historical skill from a scaling match. Complete reviewed inventories and matched historical skill are also required before effective-parameter/data/ROI rankings.

WFDS currently verifies only a heat-transfer component and cannot supply a growing wildfire perimeter entry. WISE needs native x86_64 replay. Licensed/custodian engines remain deferred at investigator direction. Native smoke success, registration, a compelling figure and a target exponent are each separate from tournament eligibility.

Each working model's `docs/optimization.md` and `evidence/optimization-summary.json` record reproduction steps and local attempt hashes. Raw native evidence remains ignored locally and needs approved durable archival before official intake. [Architecture](architecture.md) · [Rules](tournament-rules.md) · [Maintenance](maintenance.md).
