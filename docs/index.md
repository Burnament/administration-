<div class="eyebrow">BURNAMENT / ADMINISTRATION</div>

# Coordinate the tournament.<br>Keep the evidence.

This repository defines what participating models should do and verifies what comes
back. Each model keeps its own engine, inputs and runtime in an independent repository.

[Coordination guide](coordination.md){ .md-button .md-button--primary }
[Shared contracts](contracts.md){ .md-button }

## Requests flow out. Results return.

1. Review an experiment request in this repository.
2. Pin a registered model repository and its exact worker commit.
3. Dispatch its `tournament.yml` workflow with a unique transport ID.
4. Pull the completed artifact back into the admin workflow.
5. Verify identity, checksums, snapshot times, polygon QA and recalculated metrics.
6. Retain an acceptance record; archive and review before scientific analysis.

!!! info "Integration stage"
    The executable action currently normalizes prepared model perimeters. The smoke
    request uses synthetic squares. Actual engine execution, cloud infrastructure and
    durable lake publication are not configured services.

## Existing evidence

The proposal repository `CU-ESIIL/on_growth_and_form` contains earlier ELMFIRE cases,
arrival-time rasters and figures. Treat those runs as historical evidence with their
own provenance. [Read the import status](elmfire-history.md) before reusing them.
