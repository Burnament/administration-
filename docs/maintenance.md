# Keep the arena small and connected

The architecture has five responsibilities: administration coordinates, data supply supplies, models execute, analytics judges, and the dashboard presents. Maintain those boundaries before adding another service, data copy or workflow.

## Source audit — 2026-12-05

All 17 repositories returned by the Burnament GitHub organization search matched the local role registry. The local consistency audit found and corrected these gaps:

| Finding | Change |
| --- | --- |
| Dispatch allowed only ELMFIRE while the roster contained twelve models | Dispatch allowlist now matches the model-role registry; registration does not establish native readiness or ranking eligibility |
| Twelve model workers duplicated administration's worker implementation | Model repos now use thin callers to the shared pinned-normalization worker and container smoke definitions |
| Data supply inherited a model submission worker | Replaced it with manual role guidance; data supply cannot impersonate a competing model |
| Push-triggered CI and Pages both ran full quality checks | PR/manual CI and main-branch Pages now divide the work; Pages validates prompt logs, rule copies and tests before deployment |
| Analytics/dashboard automatically built generic model containers | Those contract-tool container checks are now manual; scientific engine validation stays with models |
| Docker contexts did not exclude local native engines | Added `.local` and generated review/cache exclusions across the organization |
| Inherited concept artwork/brand payloads shipped with every site | Excluded unused payloads from published sites while preserving source/history |
| Model front doors contradicted successful native receipts | Linked current model-owned native status; a smoke remains distinct from a historical adapter |
| Inherited logo partials led to an unrelated front door | Home links now resolve within the owning site |

The common v1 contract code and schema snapshots were identical across all 17 checkouts. These copies and their tests are intentional reproducibility scaffolding until a separately versioned shared package is adopted. The complete offline rulebooks are also intentional: agents must be able to read the rules from a single model checkout. Do not delete either merely to reduce file count.

## Check connections

With the registered sibling checkouts present and admin development dependencies installed:

```sh
python automation/check_connections.py --root .. --output /tmp/burnament-connections.json
python automation/check_rules_reference.py --root ../MODEL
python automation/org.py validate --root ../MODEL
```

The read-only connection audit checks registry agreement, common contract drift, model identity, shared worker delegation, role separation and Docker cache exclusions. It checks local source consistency, not hosted CI, data accessibility, licensing or scientific accuracy. Run each changed repository's appropriate tests and strict site build as well.

The daily organization oversight workflow remains an independent drift check, capped at four parallel repositories. PR checks gate review; Pages checks gate publication. The dashboard's six-hour rebuild refreshes static snapshots; visible-browser polling refreshes overview figures from published analytics. These operate at different stages rather than competing to own the scores.

## Maintenance rules

- Update the source owner, then its consumers. Never patch dashboard scores to hide an analytics or intake problem.
- Keep one editable data catalog in data supply. Admin's old curation inventory is a dated audit, not a competing live catalog.
- Preserve immutable run evidence, failed attempts, source pins and append-only logs. Retire unused presentation assets from delivery without rewriting evidence history.
- Prefer a shared workflow plus a small caller. Pin reviewed commits for actual campaigns; `main` callers are development defaults, not immutable experiment provenance.
- Keep scenario selection, calibration and holdouts explicit. A higher exploratory score is not permission to weaken the official window, change observations or relabel a smoke run.
- Keep deferred engines and missing datasets visible. Unknowns are not zeros and registration is not acceptance.

[Architecture](architecture.md) · [Current progress](project-progress.md) · [Rules](tournament-rules.md)

Optimization scripts use explicit `native` extras for their model-owned preparation/export dependencies and the active interpreter rather than a workstation-specific environment path. Search receipts stay outside the official acceptance inventory, even where an exploratory exponent closely matches a reference.

The seven official Actions tag references used by these workflows were also resolved through GitHub’s primary API on 2026-12-05. `config/action-reference-audit.json` records the observed commits. This checks that referenced tags exist; it does not prove hosted execution or freeze a moving tag for a campaign.
