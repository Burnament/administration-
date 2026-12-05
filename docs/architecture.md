# Organization architecture

Burnament is a federated model arena with a common experiment contract. Validated shared inputs feed parallel model tracks; each track prepares native inputs, runs and improves its model against a suite of competitions, and returns standardized evidence. Administration accepts eligible submissions, analytics judges and compares them, and the public dashboard presents the results with their provenance and limitations.

Administration orchestrates and oversees the whole process. It owns rules and coordination; it does not replace the data commons, run every model itself, or calculate the scientific scores. Model and contributor ownership remain distributed across repositories.

![Organization flow: administration directs validated shared inputs into parallel model tracks, accepts standardized returns, and passes eligible evidence to analytics and the public dashboard. A future registration repository submits reviewed enrollment records to administration.](assets/organization-architecture.svg)

*Solid arrows show the intended evidence flow. The registration path is proposed. The diagram describes the architecture; it does not imply that every engine, campaign or hosted integration is operational.*

## Repository map and ownership

| Repository or track | Owns | Hands off |
| --- | --- | --- |
| [administration-](https://github.com/Burnament/administration-) | Official rules, campaign definitions, source/version pins, common contracts, shared CI/CD, dispatch, budgets, eligibility, review and acceptance | Reviewed experiment requests to workers; accepted evidence inventories to analytics; public governance/provenance records |
| [data_supply](https://github.com/Burnament/data_supply) | Source catalog, common data requirements, bounded streaming/subsetting, input metadata, source/subset receipts and access constraints | Versioned common-input references and validation evidence; model-specific conversion stays with each model |
| [Model repositories](benchmark-goals.md#explore-the-project) | Native engine, model-specific input adapters and validation, parameter search/calibration, native execution, output adapters, costs and technical docs | Standardized predictions, full configuration/provenance, accounting, QA and a verified return receipt |
| [analytics](https://github.com/Burnament/analytics) | Board-specific eligibility, measurements, scoring, uncertainty, comparisons and reproducible score exports | Versioned scores, exclusions, source hashes and interpretation for publication |
| [public_dashboard](https://github.com/Burnament/public_dashboard) | Public navigation, model gallery, score presentation, provenance and explanatory context | A readable rendered view of source-owned evidence; no independent score editing |
| [fire-model-template](https://github.com/Burnament/fire-model-template) | Reusable model-repo structure, agent discovery and thin shared-workflow callers | A starter for a new participant, with no implied installed engine or accepted result |
| Future registration repository — **proposed, name undecided** | Entry applications, ownership declarations, contributor references and enrollment change history | Reviewed registration proposals to the admin-owned registries; registration alone grants no execution or scoring authority |

The initial twelve model tracks are ELMFIRE, FARSITE, FlamMap/MTT, WISE, Spark, PHOENIX RapidFire, Cell2Fire, WRF-SFIRE, CAWFE, QUIC-Fire, FIRETEC and the WFDS/FDS integration. The [goals page](benchmark-goals.md#explore-the-project) links every repository and technical site. These are independent implementations, not interchangeable names for one shared simulator.

## 1. Define and validate common inputs

Administration selects the campaign, competitions, data cutoff, admissible scenarios, observation holdouts, versions, seeds, cadence, measurement rules and resource/search budgets. Lock these before accepting ranked entries. A model improvement belongs to an identified version and a reproducible comparison, not a moving default branch.

The data commons discovers sources and supplies bounded streams or lazy subsets where possible. The common input envelope identifies source and version, spatial/temporal subset, CRS, units, no-data semantics, license/citation, access method and content/subset hashes. Validation checks availability, coverage, alignment, time semantics and required variables. A successful read or schema check does not establish legal rights or scientific suitability.

Each model then validates its native conversion: fuel categories, grids, weather, moisture, ignition semantics and solver-specific settings. Shared standards concern the meaning and provenance of inputs; they do not require every engine to consume the same binary file format. Common-case comparisons use the same agreed forcing and observation interpretation. Open-scenario capability competitions disclose scenario selection as part of the entry.

Keep predictive inputs separate from judging references. Historic FIRED perimeters and completed-fire VASE properties must not silently become forecast inputs. Streaming reduces unnecessary downloads; it does not waive access terms or observation holdouts. See [data curation](data-curation.md) and the [commons](https://burnament.github.io/data_supply/).

## 2. Run parallel model and improvement tracks

Each model repo receives a pinned experiment request and resolves authorized shared input references. Its adapter prepares native inputs, executes the real engine and converts results into the common output contract. Model tracks can run independently and, in the target campaign architecture, concurrently within common resource limits.

Within each track, models can optimize for different rewards: separate 1/2 and 2/3 scaling targets, historical prediction, simplicity/compute/data efficiency, largest simulated extent and fastest simulated expansion. These are separate competitions, not one hidden weighted objective. Calibration/search uses permitted development data and a complete attempt ledger; final holdouts remain reserved for judging. Record failures, seeds, search costs and parameter changes as well as successful predictions.

An optimization must not change the meaning of burned area, hide future observations, enlarge the ignition to inflate a score, or compare a cheap toy task with another model's historic reconstruction. Each board's locked rules define the task and aggregation. Engine-specific applicability and incomplete capabilities must be visible.

**Current boundary:** native smoke runners exist for selected engines, but the shared dispatch worker currently normalizes prepared outputs. The current coordinator handles one request at a time. Full campaign fan-out, queueing, cancellation, distributed budget enforcement and automatic model search are planned integrations, not completed behavior. A documented architecture is not execution evidence.

## 3. Submit standardized outputs and pass intake

A submission contains cumulative burned-area polygons at the scheduled simulation times, an explicit projected-metre CRS, the run manifest, geometry-derived metrics and QA. Provenance identifies engine/worker commits, executable/container digests, configuration, data sources and hashes, seeds, output conversion and measurement settings. Accounting identifies effective parameter dimensions, logical datasets/input bytes and measured compute with its hardware and scope; unknown values remain null.

The worker's return receipt binds the original request to its file inventory and hashes. Administration verifies identity, pinned versions, cadence, bundle integrity and recomputed measurements before copying an accepted return to a fresh destination. Tournament intake additionally requires the pinned rules acknowledgment, ratified policy and scoped review evidence. A rights or physical-validity attestation still needs a qualified reviewer; software checks only its structure and binding.

Rejected, failed, missing, deferred and accepted runs remain distinguishable. No smoke fixture becomes a prediction result through a label change. Accepted bundles need durable, immutable archival storage and catalog entries; expiring Actions artifacts are transport, not the final evidence archive. The [coordination guide](coordination.md) explains the present request/return implementation and remaining storage work.

## 4. Judge in analytics, then publish

Administration supplies a reviewed evidence inventory and campaign/rules pins. Analytics verifies eligibility again, computes board-specific scores from the underlying evidence, applies fixed event/replicate aggregation and uncertainty rules, and records exclusions. It compares candidates only where the task, observations and resource scope support that comparison. Largest/fastest simulation capability stays separate from historical accuracy; efficiency does not erase preparation or training costs.

Analytics exports scores and provenance. The dashboard imports those exports, labels freshness/cache/preview state, and presents the separate leaderboards, model links, limitations and unranked readiness tracker. It never promotes an engine name into a score or substitutes missing results with zeros. Fix an upstream evidence/scoring error at its owner, rerun affected comparisons, and publish a dated correction rather than editing the displayed rank.

The feedback loop returns scores, costs and diagnostics to model maintainers. A new model version can then be evaluated against the pinned baseline on the same task. Administration oversees protocol changes, review and appeals throughout. See [benchmark orchestration](benchmark.md), [rules](tournament-rules.md) and [current progress](project-progress.md).

## Future registration and federated contributors

The proposed registration repo would be a public entry point for teams who maintain a model in another GitHub repository. Entrants could submit a reviewed registration manifest or pull request identifying the model repository, maintainers, engine/version, license/access constraints, adapter/contract version, supported competitions, required resources and contributor metadata location. External repositories need not transfer ownership into the Burnament organization.

Registration should verify repository control through a challenge committed by an authorized maintainer or a scoped GitHub App installation, then run untrusted compatibility checks with no privileged credentials. Admin review promotes an application into the approved model registry and campaign roster. An application must not directly modify trusted workflows, obtain worker secrets or become score-eligible just by passing a format test. Cross-repository dispatch to outside organizations needs a scoped installation/authorization route; existing registry checks and credentials are not open enrollment.

### Federated credit, not a central copy of everyone's identity

Each participating repo should retain its own versioned contributor record. A future registration/collection protocol can resolve those records at pinned commits and maintain an admin-owned index of references and provenance. Proposed contributor records should support:

- Stable model/entry IDs, GitHub repository IDs to survive renames, and public contributor identifiers such as GitHub IDs or optional ORCID identifiers, with verification status stated explicitly.
- Declared roles for engine development, adapters, data curation, experiments, evaluation, documentation and review, including organization/team credit where appropriate.
- The source repo, metadata path, commit, record hash and effective version for every credited contribution. Distinguish an upstream engine author, current submitting team, dataset creator and evaluator.
- Consent and visibility choices, correction/removal routes, conflicting identity claims and reviewed identity merges. Do not infer a real-world identity or permission to publish private contact details from a commit email.

The public dashboard would display attributed contributions with their source/version. Contributors could correct their own source records; administration would re-collect reviewed updates and preserve historical attribution for already published results with a visible correction trail. Commit counts alone should not assign authorship, scientific credit or reward shares. AI assistance remains separately described by the existing sanitized prompt logs; it is not a substitute for contributor identity or human accountability.

### Proposed registration lifecycle

`application → ownership verification → compatibility checks → admin review → registered model → campaign-specific eligibility → accepted runs → analytics → dashboard`

Registration, contributor verification and campaign eligibility are separate states. Updates to maintainers, licenses, repository location or supported capabilities should create reviewed versioned events; suspension or withdrawal stops future eligibility without silently deleting historical results. Define review authority, identity/correction policy, appeal handling and privacy boundaries before launching the service.

**Not yet implemented:** no registration repository has been created; no enrollment API, contributor schema, identity proof, federation collector or external-repo permission system is claimed here. The [organization registry](https://github.com/Burnament/administration-/blob/main/config/organization.json) and existing model dispatch registry remain the current admin-owned controls. The registration design is a future extension to those controls, under administration oversight.
