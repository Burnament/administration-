# Burnament: an open arena for fire models

**Build a model. Show what it can do. Show what it costs. Improve it against a common benchmark.**

Burnament is being built as an open arena where fire scientists, AI researchers and computer scientists can compare fire models with transparent tasks, reproducible measurements and separate leaderboards. Physics-based, empirical, cellular, statistical, machine-learning and hybrid approaches can contribute through the same output contract. Engine and dataset licenses still govern access; participation does not require publishing material we have no right to share.

The reward is visible, evidence-based recognition for different strengths. A small, fast model can earn credit for useful inference with little compute or data. A complex model can demonstrate capabilities that justify its cost. Improvements should be measurable against a pinned baseline rather than asserted from an attractive visualization. There is no announced cash prize or single overall winner.

## What can your model win at?

| Competition | What earns recognition | What the result tells us |
| --- | --- | --- |
| Closest to **1/2** scaling | Best match to the 1/2 perimeter–area exponent under the common protocol | How closely simulated geometry follows one scaling reference |
| Closest to **2/3** scaling | Best match to the 2/3 exponent on its own board | How closely it follows the other reference; neither target is a universal definition of accuracy |
| Historical fire prediction | Strong agreement with held-out burned-area sequences and improvement over persistence | Predictive skill on the evaluated fires and forcing regime |
| Simple, fast and good | Fewer effective parameters, less compute, fewer datasets or fewer input bytes for useful predictions | Where a model offers better skill per measured resource, with separate cost boards |
| Largest simulated fire | Most newly burned area at a fixed simulated horizon within the rules | Extent capability under a bounded scenario search |
| Fastest simulated expansion | Greatest fixed-interval increase in equivalent burned radius | Bulk expansion capability, distinct from local head-fire speed and historical accuracy |

Representation and AI-embedding tests are an exploratory extension. Fire VASE can help compare shape/development representations; FIRED can supply reference event polygons after source, identity and rights review. These ideas are not yet ranked competitions. Completed-fire information must not leak into a forecast's inputs.

## Why three communities belong here

**Fire research:** compare growth geometry and historic burn sequences, expose applicability limits, and distinguish improved prediction from changing resolution, inputs or observation conventions.

**AI research:** test learned and hybrid systems against established simulators, evaluate generalization with held-out events, and report the full parameter, data and inference-cost footprint. Training and preparation costs need their own declared accounting; a cheap inference call does not erase them.

**Computer science:** investigate simulation algorithms, numerical methods, systems performance, uncertainty and reproducibility. Common hardware and task definitions make speed and efficiency claims meaningful; separate capability tests allow algorithms to reveal different strengths.

## Bring a model into the arena

1. Start from the [model template](https://github.com/Burnament/fire-model-template), or adapt an existing repository. Read the [official rules](tournament-rules.md) and [rights dossier](licenses.md).
2. Pin a genuine engine and reproduce a documented native case. Get shared inputs through the [data commons](https://github.com/Burnament/data_supply), using bounded streams where feasible.
3. Return cumulative burned polygons, provenance, configuration, seeds and resource accounting through the versioned model contract. Keep incomplete quantities explicitly unknown.
4. Enter a locked campaign, obtain the required scoped reviews, and let [analytics](https://github.com/Burnament/analytics) recompute the scores. Review the [public dashboard](https://burnament.github.io/public_dashboard/) for published comparisons and limitations.
5. Improve one component, preserve the old version and rerun the same task. Report the change in skill and cost together. Separate exploration from final held-out evaluation.

## Explore the project

[Administration and rules](https://github.com/Burnament/administration-) · [Analytics and scoring](https://github.com/Burnament/analytics) · [Public dashboard](https://github.com/Burnament/public_dashboard) · [Data supply](https://github.com/Burnament/data_supply) · [Model template](https://github.com/Burnament/fire-model-template).

The initial model roster is an integration roadmap, not a list of validated benchmark entrants:

| Model repository | Technical site |
| --- | --- |
| [elmfire](https://github.com/Burnament/elmfire) | [Guide](https://burnament.github.io/elmfire/) |
| [farsite](https://github.com/Burnament/farsite) | [Guide](https://burnament.github.io/farsite/) |
| [flammap-mtt](https://github.com/Burnament/flammap-mtt) | [Guide](https://burnament.github.io/flammap-mtt/) |
| [wise](https://github.com/Burnament/wise) | [Guide](https://burnament.github.io/wise/) |
| [spark](https://github.com/Burnament/spark) | [Guide](https://burnament.github.io/spark/) |
| [phoenix-rapidfire](https://github.com/Burnament/phoenix-rapidfire) | [Guide](https://burnament.github.io/phoenix-rapidfire/) |
| [cell2fire](https://github.com/Burnament/cell2fire) | [Guide](https://burnament.github.io/cell2fire/) |
| [wrf-sfire](https://github.com/Burnament/wrf-sfire) | [Guide](https://burnament.github.io/wrf-sfire/) |
| [cawfe](https://github.com/Burnament/cawfe) | [Guide](https://burnament.github.io/cawfe/) |
| [quic-fire](https://github.com/Burnament/quic-fire) | [Guide](https://burnament.github.io/quic-fire/) |
| [firetec](https://github.com/Burnament/firetec) | [Guide](https://burnament.github.io/firetec/) |
| [wfds](https://github.com/Burnament/wfds) | [Guide](https://burnament.github.io/wfds/) |

## Where we are today

As of **2026-12-05**, the repository-based scoring, rules, data streams and dashboard views have local implementations and software checks. Five public-engine/component smoke cases have executed; other engines still need platform setup or licensed access. The rules and campaigns remain proposed/draft, no accepted historical model cohort is ranked, and hosted rollout has not been verified for these changes. A smoke pass is not scientific validation. The [project progress record](project-progress.md) identifies completed work, evidence and remaining launch steps.
