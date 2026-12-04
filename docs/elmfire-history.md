# Reuse earlier ELMFIRE work

The shared local proposal repository is `CU-ESIIL/on_growth_and_form`. Relevant paths:

- `simulations/fire_poc/src/fire_poc/`: case writer, engine runner, forcing and plotting code.
- `simulations/fire_poc/outputs/extreme_panel/scenarios/`: historical scenario runs.
- `simulations/fire_poc/outputs/extreme_panel/scenarios/baseline/case/outputs/`: an arrival
  raster pair named `time_of_arrival_0000001_0043830.bil` / `.hdr` and `fire_size_stats.csv`.
- `simulations/fire_poc/outputs/extreme_panel/scenarios/*/case/manifest.json`: original metadata.
- `docs/fire-poc-workflow.md`: narrative of the existing workflow and its limitations.

The directory inventory and workflow description were readable on 2026-12-04. Attempts
to read runner/plotting source, baseline manifest, raster header and panel status returned
OneDrive `Operation timed out`, including a retry with expanded filesystem access.
Therefore arrival units, raster metadata, actual run completion and provenance have **not**
been independently verified in this integration. Do not infer them from file names.

Make the relevant files available offline before importing. In the ELMFIRE repository,
install `.[elmfire]` and run its `python -m elmfire_adapter` importer on the exact chosen
raster, declaring arrival units and snapshot seconds. The importer uses the affine/CRS
metadata, preserves cell-edge boundaries, records source hashes and flags domain-edge
contact. It stages polygons plus an import report, not an approved tournament bundle.

Review all accompanying files, forcing, parameters, engine version, projection, units,
software/data rights and historical input provenance. An old native run may have no
container digest; do not invent one to satisfy a new schema. Retain incomplete runs as
historical-review material until provenance is reconstructed, or rerun them reproducibly.
No archived data or proposal code has been copied into a model repository automatically.
