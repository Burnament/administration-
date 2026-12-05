# Benchmark orchestration

The [analytics benchmark strategy](https://burnament.github.io/analytics/benchmark/)
defines separate scaling, historical-sequence and exploratory representation tracks.
Administration coordinates execution and accepts bundles; it does not calculate
scientific scores. Shared worker contracts remain unchanged.

## Local review bundle

With sibling `administration-`, `analytics` and `public_dashboard` checkouts and the
analytics dev/ELMFIRE dependencies installed:

```sh
python automation/benchmark.py --root .. --output /tmp/benchmark-review-001 --build-sites
```

Choose a new output directory. This recomputes analytics publications, evaluates
historical references, imports both authoritative exports into the dashboard,
builds the two sites and records source commits, dirty flags and export hashes.
Generated publications in the working checkouts are refreshed; no observations
are downloaded and no engine is dispatched. Dirty working trees are explicitly
marked previews. The manifest never claims deployment.

**Build benchmark review bundle** in admin Actions does the same with two required
full reviewed source SHAs, tests and an uploaded artifact. It is intentionally a
review build. Publish source changes through each repository's normal review process.
Shared workflow changes require administration review before rollout.

## Automated public refresh

The admin-owned reusable `deploy-pages.yml` now recomputes scaling and historical
exports during analytics Pages builds. The dashboard's existing six-hour Pages
schedule imports those public exports and builds the presentation. Source receipts,
accepted bundles and reference manifests must already exist in the analytics checkout;
artifact retention is not durable evidence storage. Large evidence needs an explicit,
rights-reviewed durable staging mechanism before it can participate in hosted builds.
Upstream fetch failure leaves a visibly cached dashboard snapshot.

No model rankings are created from the draft empty inventories. Real benchmarking
requires curated observations, accepted engine runs, reviewed information cutoffs,
locked campaigns and an independent test split. See the [data inventory](data-curation.md).
