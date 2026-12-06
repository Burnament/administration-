<p align="center"><img src="https://github.com/Burnament.png" width="96" alt="Burnament"></p>

# Burnament
### An open benchmark for improving fire models.

Burnament is an open fire-model benchmark. Its competitive arena produces transparent, reproducible rankings that help researchers measure model capability, compare approaches and track improvements. We bring fire science, artificial intelligence and computer science together to benchmark how models grow, how well they predict observed fires, and how much complexity, compute and data they need.

[Explore the benchmark](https://burnament.github.io/public_dashboard/) · [Benchmark goals](https://burnament.github.io/administration-/benchmark-goals/) · [Rules](https://burnament.github.io/administration-/tournament-rules/) · [Architecture](https://burnament.github.io/administration-/architecture/)

## What earns a place on the board?

| Competition | What we compare |
| --- | --- |
| Shape: ½ | Agreement with a ½ perimeter–area scaling exponent |
| Shape: ⅔ | Agreement with a ⅔ perimeter–area scaling exponent, on a separate board |
| Historical prediction | Agreement with observed burn sequences and reference polygons |
| Simplicity and efficiency | Parameters, compute, data requirements and the predictive skill returned |
| Largest simulated fire | Newly burned area within a shared, fixed simulation horizon |
| Fastest simulated fire | Equivalent-radius expansion under a shared measurement cadence |

Each benchmark competition has its own objective. Rankings are intended to make model improvements measurable across versions and approaches, under the same declared conditions. Results carry provenance, declared resource use and validation evidence so readers can see what was measured and under which conditions.

**The arena is under development.** Current native-model searches are exploratory; they are not accepted tournament rankings. Proposed rules, engine access and historical evaluation gaps are documented openly. Largest and fastest competitions concern simulated behavior under benchmark constraints.

## One commons. Independent models. Transparent judging.

[Administration](https://github.com/Burnament/administration-) coordinates rules, campaigns and acceptance. [Data supply](https://github.com/Burnament/data_supply) provides standardized, validated inputs with streaming access where possible. Each model runs in its own repository and returns standardized outputs. [Analytics](https://github.com/Burnament/analytics) evaluates accepted entries; the [public dashboard](https://github.com/Burnament/public_dashboard) presents results and context.

**Model tracks:** [ELMFIRE](https://github.com/Burnament/elmfire) · [Cell2Fire](https://github.com/Burnament/cell2fire) · [FARSITE](https://github.com/Burnament/farsite) · [FlamMap MTT](https://github.com/Burnament/flammap-mtt) · [WISE](https://github.com/Burnament/wise) · [WRF-SFIRE](https://github.com/Burnament/wrf-sfire) · [WFDS](https://github.com/Burnament/wfds) · [CAWFE](https://github.com/Burnament/cawfe) · [QUIC-Fire](https://github.com/Burnament/quic-fire) · [FIRETEC](https://github.com/Burnament/firetec) · [Spark](https://github.com/Burnament/spark) · [PHOENIX RapidFire](https://github.com/Burnament/phoenix-rapidfire).

Integration readiness varies by engine. Some tracks await licensed or custodian-supplied access; inclusion here does not imply endorsement or a working tournament entry.

## Help build the benchmark

Improve an adapter, propose a test, document a dataset or challenge an evaluation method. Start with the [agent and repository map](https://burnament.github.io/public_dashboard/agents/) and the [model template](https://github.com/Burnament/fire-model-template). Discuss rules and new model entry proposals through [administration issues](https://github.com/Burnament/administration-/issues). A dedicated external registration service is planned.

**Simple, fast and good — with the evidence to show it.**
