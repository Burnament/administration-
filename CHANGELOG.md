# Changelog

## 0.1.0 — 2026-12-04

- Establish administration as the authority for experiment requests, registry and shared contracts.
- Add independent request validation, pinned worker dispatch, bounded polling, artifact return
  and checksum/geometry/metric verification before acceptance.
- Keep model repositories independent and preserve the proposal repository as historical evidence.
- Add synthetic integration request, mocked transport/rejection tests, CI and coordination docs.
- Document blocked historical file reads, unconfigured cloud/lake integration, artifact retention
  and required worker/token setup. No remote workflow dispatched or repository pushed.
- Local verification: 56 administration/shared-tool tests with mocked GitHub transport,
  independent metric recalculation and rejection paths; no live cross-repository dispatch.
