# FARSITE campaign review packet

Status: **prepared for review; not approved or dispatchable**. The [proposal JSON](https://github.com/Burnament/administration-/blob/main/config/campaign-proposals/farsite-20261206.json) records the exact candidate design and outstanding decisions. No credentials, institutional acceptance or reviewer signatures have been invented.

## Evidence available

FARSITE's [readiness record](https://burnament.github.io/farsite/competition-readiness/) covers the pinned public engine, actual native runs, fixed 24-hour/10-minute export, receipts and synthetic size coverage. A separately declared 60 km domain follows a preserved boundary-censored pilot. Three fuel scenarios have three seed variants each; identical geometry across seeds is disclosed, not promoted into 1,000 independent replicates. Native-container verification is separate from matched resource scoring.

Data supply's [historical workspace](https://github.com/Burnament/data_supply/tree/main/benchmarks/historical) supplies an event-specific development manifest and registered bounded FIRED/gridMET/LANDFIRE access. The local first-observation-initialized hindcast is explicitly developmental, not a held-out prediction. The seven-day attempt timed out at 240 seconds; the separately declared two-day prefix completed but clipped, with diagnostic mean IoU 0.13034 and worse area error than persistence. These are recorded failure signals, not rankable historical skill. Source unit, calendar, ignition, suppression and availability-cutoff assumptions require review.

## Decision checklist

- **Software rights:** exact public-fork revision, portability patch, compiler/system dependencies, notices and intended use/publication scope. Do not substitute the latest official installer terms.
- **Data rights:** exact FIRED archive, gridMET/LANDFIRE versions, citations and permitted subset/output sharing. A successful public read is not clearance.
- **Native execution:** independent replay of a selected case and container; inspect source/patch/binary/input/geometry hashes and retained failures. Review the historical timeout instead of omitting it.
- **Scenario validity:** synthetic versus historical interpretation, initial-state assimilation, coherent forcing versus daily disaggregation, ignition/domain caps, clipping, observation scale and applicability.
- **Accounting:** effective/default/fuel-coefficient inventory, logical sources, staged/transferred bytes and preparation/calibration/search/native/conversion costs. Unknowns stay null.

Reviewers must provide attributable evidence and hashes tied to each exact submission manifest. The existing intake validator continues to reject proposed rules, missing approvals and incomplete accounting. This packet makes approval work concrete; it does not waive those checks.

Before a ranked campaign, lock the common cohort and budgets, full worker/scoring/source commits, source/subset identities, measurement operator, hardware, replicates, deadlines, acceptance authority and durable storage. The new [scaling proposal](scaling-methods.md) is not yet implemented; select/version that methodology explicitly before launch. Publish a new reviewed campaign rather than retroactively declaring exploratory runs to be official.

## Long-duration target

The current target is at least 60 simulation days, with a distinct FIRED 429894 development case and verified large-domain inputs. The [JS2 runbook](js2-compute.md) records the concrete external compute path and missing runner registration. Short runs remain controls, not the target benchmark.
