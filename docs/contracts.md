# Canonical shared contracts

Administration is the authority for contract changes. The authoritative versioned
schemas are packaged in `src/firebench/schemas/`:

- `run.schema.json`: code/image/input provenance, realized parameters, CRS and execution metadata.
- `request.schema.json`: admin experiment instruction, pinned target and expected snapshots.

The `firebench` modules in this repository validate requests and independently verify
returns. Model repositories vendor a reviewed compatible snapshot so they can install
and run independently. Avoid editing the contract in a model repo without proposing
that change here. Publish contract changes with changelog entries and coordinated
adoption PRs. Runtime dependency on another checkout is unnecessary.

Contract version is `1.0.0`. The initial snapshot was developed in `Burnament/elmfire`
and established here as canonical during this local setup. It is not a published release;
commit/review both repositories before dispatching. Never invent an upstream commit SHA.

Read the full [run and metrics contract](contract.md). Breaking fields, units, geometry
measurement rules or table changes require a new contract version and an explicit
aggregator migration. Request action `normalize` accepts already prepared snapshots;
future `simulate` actions need explicit schemas, input streaming, execution and failure tests.
