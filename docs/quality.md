# Organization quality and AI oversight

Administration owns reusable CI/CD definitions and the organization inventory in
`config/organization.json`. Each repository keeps its source and its Pages site; small
caller workflows use admin's shared checks and delivery definitions. The model worker
and reviewed request/return contract remain separate from scoring.

## Ownership and release order

1. Publish the admin reusable workflows first, so other repositories can resolve them.
2. Publish analytics, its reviewed scoring protocol and public JSON export.
3. Publish model/template readiness files and their thin workflow callers.
4. Publish `public_dashboard`; its build imports public exports from analytics and admin.

All sites require GitHub Pages configured for GitHub Actions. The reusable delivery
workflow runs in the calling repository's context with its own Pages permissions.
Admin does not gain write access to every repo. Routine quality checks use read-only
contents access. Existing per-repository documentation is independently managed.

`organization.yml` runs a daily cross-repository check matrix, on manual dispatch, or
on an explicit `repository-updated` dispatch. It validates agent files/logs, runs tests,
checks strict docs builds and verifies analytics exports. Matrix results remain in the
Actions run; the summary artifact captures public AI-log and workflow observations.
No cross-repository dispatch credential is installed by this change.

## Evolving AI transparency statement

Every repo maintains canonical `AGENTS.md`, a discoverable `agent.md` pointer, and
append-only `PROMPT_LOG.jsonl`. See [agent readiness](agents.md) for the log fields.
Prompts are sanitized summaries, not raw chat transcripts. Do not log credentials,
personal information, unpublished manuscript text or restricted data.

```sh
python automation/org.py validate --root .
python automation/org.py collect --local-root .. --output reports/local-transparency
python automation/org.py collect --output docs/transparency
```

Public collection resolves each repo's default branch to a commit before reading the
three files, and records their content hashes. It also records up to 100 recent observable
Actions runs per repo, their conclusions/states, source commits and links. This is a
bounded snapshot, not a complete historical audit. Unavailable repos, malformed logs, missing guidance
and API errors remain visible; they are not silently counted as ready. Local previews
are marked working-tree snapshots, not proof of committed/public evidence.

The generated statement includes dates, task categories, prompt/output summaries,
self-reported validation, outcomes and human-review state. It plots recorded uses by
category and day and reported validation states. These are activity records, not
measurements of productivity, causal benefit, scientific accuracy or total historical
AI usage. Unknown model identity stays unknown. No missing token/cost data is guessed.

Admin Pages rebuilds every six hours, regenerates the statement, and publishes the
self-contained `transparency/transparency.json` feed and accompanying plots.
The public dashboard imports that feed for its transparency page and links back to
the operational source. Its cached fallback must visibly report stale or unavailable
upstreams, never quietly claim the latest state.

## Scientific oversight

Review run identity, provenance, input/engine rights, fixed resolution and boundary
convention, clipping and event lineage before acceptance. Analytics independently
rechecks returned geometry and applies its locked campaign. Review the number and
independence of events, excluded cases, shared area range, units, zero-intercept
normalization and uncertainty before approving public model results.

The registry `config/registry.json` remains the dispatch allowlist. The organization
inventory is descriptive and does not register or authorize workers. Scores and AI
summaries are derived evidence; neither automatically approves a scientific claim.


## Recovering a shared Pages failure

The 2026-12-04 rollout failed at test collection in fourteen downstream Pages builds:
the deployment workflow installed `.[dev]` but the inherited raster-importer tests
also require `elmfire` dependencies. Their separate quality-check workflows passed
because those already selected the declared extras correctly. Commit `c08e684`
corrects Pages to use the same dependency selector. Tests remain enabled.

After a shared workflow correction:

1. Confirm the correction is on admin `main` and its own checks/deployment pass.
2. Start a fresh downstream **Repository documentation delivery** run on `main`,
   or use **Re-run all jobs** on its previous run. Verify analytics first.
3. Repeat for the other affected repositories and check the complete build/deploy
   result, rather than assuming a successful local test means a successful rollout.

Do **not** choose only **Re-run failed jobs** for this recovery. GitHub reuses the
original reusable-workflow commit for failed-job/specific-job retries; a full rerun
resolves the referenced branch again. See [GitHub's rerun behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations#behavior-of-reusable-workflows-when-re-running-jobs).

Earlier failed runs remain in history after recovery. Distinguish old failures from
the latest run and its resolved workflow version; do not delete evidence or weaken
checks to obtain a green status. A connector reporting the user's repository write
permission does not guarantee the integration can publish files or start full runs.

Workflow implementation references: [reusable workflow configuration](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations) and [GitHub Pages workflow permissions](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
