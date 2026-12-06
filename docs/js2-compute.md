# JS2 external compute

Administration orchestrates; the existing JS2 host runs the CPU-native FARSITE container; models export results; analytics judges. GitHub-hosted runners do not run the long simulation.

## Prior pattern and current availability

The [ESIIL HDR/Imageomics hackathon](https://github.com/CU-ESIIL/HDR-ML-Hackathon-2026) links to [`process_training.yml`](https://github.com/jeffgillan/HDR-SMood-Challenge-sample/blob/691015769b1f3d2dd748d8dbf4ec9012c8016003/.github/workflows/process_training.yml). That workflow targets a self-hosted JS2 runner labelled `HDR-runner-gpu` and transfers training artifacts to CyVerse. This implementation reuses the architecture, with a fixed FARSITE CPU entry point and explicit job/input hashes. It does not reuse GPU training commands, credentials, shared users' output folders or destructive shared-cache cleanup.

Browser inspection on 2026-12-06 found **no organization self-hosted runners and no FARSITE repository runners** in Burnament. The hackathon runner's registration in another repository does not make it available here. No runner was registered or permissions expanded by this work. Host/account or an operator is still needed.

## Concrete pieces prepared

- `.github/workflows/js2-farsite.yml`: manual admin dispatch, identity preflight, reviewed full model commit, self-hosted CPU worker, native image build, bounded simulation and small evidence return.
- `automation/js2_farsite.py`: stage only declared files, hash every input, reject changed cases and path escapes, require at least 60 simulation days, run a fixed container entry point and preserve job results.
- `automation/js2_native_measure.py`: measure native Linux CPU/wall/RSS and executable/source identity inside the container. Preparation, image building, storage and transfer costs remain separate, not zero.
- FARSITE `config/long-campaign.json`: 60-day development rollout of FIRED 429894, with 61 reference snapshots across its 65-day observed duration, a 90 km domain, bounded tile/weather access and a local verified staging preview.
- FARSITE `automation/export_js2.py`: verify completion/job/input identities, create a native receipt and stream standardized review geometry back toward analytics. No return automatically becomes an accepted score.

A 60-day simulation is not a 60-day wall-clock allocation. The proposed job cap is 8 CPU quota, 32 GiB memory and 42 wall-clock hours; the workflow allows 48 hours for build, run and return. Operators must confirm those limits fit the allocation. The self-hosted Actions limit is currently five days per job; truly longer wall-clock jobs need detached submission/status/collection instead of keeping an Actions job open. [GitHub limits](https://docs.github.com/en/actions/reference/limits).

## Operator setup — existing host only

1. Use an existing approved JS2 host/account with Docker and adequate persistent storage. FARSITE is CPU-based; it does not need the hackathon's A100 GPU.
2. The host operator registers an authorized self-hosted runner for Burnament with labels `self-hosted`, `linux`, `x64`, `burnament-js2`, restricted to the reviewed admin workflow. Registration creates new persistent access and must be approved by the relevant host/org owner; never paste its token into Git or a prompt log. The default workflow does not trigger on pull requests or arbitrary pushes.
3. Configure admin repository variables `JS2_JOB_ROOT` (absolute persistent volume path) and `JS2_ENABLED=true` only after verifying the runner can access the approved inputs/results volume. Do not point it at another user's hackathon folder. Configure actual durability/backup separately from disposable VM scratch.
4. Publish and review the model/control changes. Stage from the reviewed model version, with the same exact case and source inputs. The local preview uses an older HEAD plus uncommitted preparation and is deliberately not dispatchable; it must be restaged with the published full model commit.

```sh
python automation/js2_farsite.py stage \
  --case /path/to/prepared/case.json --engine-root /path/to/input-root \
  --output /persistent/root/incoming/JOB-ID --model-commit FULL_MODEL_COMMIT
```

The command prints the SHA-256 of `job.json`. `--preview` creates a non-dispatchable package for inspection. `verify --allow-preview` can inspect that package locally; the workflow never accepts previews.

5. Dispatch **Run reviewed FARSITE job on JS2** from admin with the published model SHA, staged job ID and job digest. The JSON contains no arbitrary executable/script commands. The worker verifies immutable inputs before building or executing. Submit one campaign at a time; this workflow is not a general batch scheduler.
6. Review `job-result.json`, `native-process.json` and logs on success or failure. `COMPLETE` is written only for native success with required outputs. Archive selected heavy artifacts to an authorized persistent/CyVerse destination, verify checksums, then publish any completion/catalog record. No storage transfer or public release happens merely because a job ran.

## Acceptance remains separate

This path executes **unranked development jobs**. It neither ratifies the tournament nor bypasses source/data rights, scenario validity or accounting reviews. The previous short diagnostics, full-event timeout and clipped prefix remain in FARSITE evidence. Large-domain, long-duration completion, uncensored output and matched-cohort performance still have to be demonstrated. Do not fabricate checkpoints or concatenate restarted independent fires: restart capability has not been established for this native fork.

[Long-run model preparation](https://burnament.github.io/farsite/js2-compute/) · [FARSITE review packet](farsite-approval.md) · [Model status](model-status.md)
