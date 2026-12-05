# Software rights and tournament strategy

Research snapshot: **2026-12-05**. Status: **legal review pending**. This is a US-focused research dossier for planning with counsel, not permission to use every listed engine. Colorado is the working institutional context; governing law, contracting party and execution location still need confirmation. No citator service or exhaustive subsequent-treatment review was available.

A public benchmark can involve several distinct acts: obtaining and running an engine, modifying it, using cloud workers, distributing a container or source, publishing measurements, and republishing native outputs or input data. Approval for one act does not establish approval for the others. A successful native smoke check establishes execution only.

## Version-specific license register

This register describes the inspected source revision, not every product with the same name. Full dependency and release-package notices remain to be inventoried. Benchmark publication and deployment approval remain pending for every entry.

| Model | Inspected source and terms | Tournament action / unresolved scope |
| --- | --- | --- |
| ELMFIRE | [Pinned LICENSE.md](https://github.com/lautenberger/elmfire/blob/f4927b7ce68cb74eb0eb117085cc920782c8644e/LICENSE.md): AGPL-3.0 text with Commons Clause v1.0; [commercial terms](https://github.com/lautenberger/elmfire/blob/f4927b7ce68cb74eb0eb117085cc920782c8644e/COMMERCIAL_LICENSE.md) | Corrects earlier EPL-2.0 description for this revision. Review commercial/sponsored use, hosted service, modification and interaction between the added condition and AGPL; do not describe it simply as unrestricted open source. |
| Cell2Fire | [GPL-3.0 license](https://github.com/cell2fire/Cell2Fire/blob/b860bcc57757172d20371dd4cca93f0ad8a6c598/LICENSE) | Assess notices and corresponding-source obligations before conveying engine binaries or images; record sample-data rights separately. |
| FARSITE | [Federal-work notice and external BSD contributions in public fork](https://github.com/mbedward/farsite/blob/4537d60ab013fa91d0b49d8efb385ffb1b3ddd13/LICENSE) | Tested public fork, not a claim about the latest official executable/EULA. Preserve contribution notices and disclose portability changes. |
| WFDS slot | [FDS 6.11.2 NIST notice](https://github.com/firemodels/fds/blob/8e4c2c4a479a37f42f6e1142ea6580f0eb64ac1b/LICENSE.md) | Selected FDS vegetation component, not a verified full legacy WFDS integration. Retain notice, acknowledge NIST, identify modifications and avoid endorsement claims; dependencies need separate review. |
| WRF-SFIRE | [Pinned WRF/UCAR notice](https://github.com/openwfm/WRF-SFIRE/blob/9801186f3ef8a500ec106aecfdcb051c4d1e38db/LICENSE.txt) | Root notice alone does not settle SFIRE contributions, NoahMP submodule or linked dependencies. Complete component review before redistribution. |
| WISE | [Application AGPL-3.0 text](https://github.com/WISE-Developers/WISE_Application/blob/9612e2bc29c7c78080d5a30c79894480156ce0cd/LICENSE) | Public Linux package selected for technical checks; application, modules, packaged libraries, modifications and network interaction need review. |
| FlamMap / MTT | Exact approved installer and EULA not recorded | Platform/package setup pending. Do not infer terms from FARSITE or government affiliation. |
| Spark | Exact procurement agreement not supplied | Deferred at user direction; request explicit benchmark/publication and CI/cloud rights. |
| PHOENIX RapidFire | Exact custodian agreement not supplied | Deferred; obtain permitted users, scenarios, publication and redistribution terms. |
| CAWFE | Exact custodian package and terms not supplied | Deferred; identify component licenses and approved compute environment. |
| QUIC-Fire | Exact release/access agreement not supplied | Deferred; review access, commercial/academic scope and disclosure restrictions. |
| FIRETEC | Exact custodian package and terms not supplied | Deferred; obtain execution, compute and publication permissions. |

Local SHA-256 fingerprints of inspected license files are retained in [the source register](legal/license-register.json). These are observations, not SPDX adjudications or legal clearance. Public repository visibility is not itself a license grant.

## Practical publication and deployment strategy

1. Keep a rights record for each exact engine version, package, patch, dependency and dataset. Record the accepting institution/person, date, EULA version, governing law, license period, permitted machines and funding context. Store confidential agreements outside public Git; publish only approved summaries and document hashes.
2. For purchased/custodian engines, seek written permission for automated comparative testing, named public rankings, reproducible methodology, adverse results, output excerpts and independent publication without a vendor veto. Explicitly cover cloud/CI, containers, concurrency, remote users and sponsored research. A draft request scope is below.
3. Keep engine installation separate from public metrics. Public workers should obtain engines only by an authorized route. Do not publish proprietary binaries, keys or restricted datasets in build layers or artifacts. For GPL/AGPL components, review the actual conveyance and network obligations before choosing an image/service architecture; numerical outputs are not automatically licensed as program source merely because the program produced them.
4. Publish exact versions, tasks, hardware, uncertainty, failures and limitations. Describe a model as best **on the named test**, and keep extreme synthetic behavior separate from historical predictive skill. Use names for identification without implying vendor or agency endorsement; separately review logos and trademark presentation.
5. Review rights again when changing engine version, operator, sponsors, hosting model or output distribution. Track permission as pending/approved/limited/declined with scope and evidence; do not convert missing evidence into an automatic approval.

### Draft permission scope for procurement

Request permission for Burnament and its identified institutional operators to install and execute the specified version on the listed local/cloud workers; automate repeated simulations; compare it with named competitors; publicly identify the version and publish favorable or unfavorable measurements, methodology and approved output excerpts; archive reproducibility metadata; and retain rights to existing publications after expiry. Ask whether source patches, containers, remote access, commercial sponsorship, user uploads, geographic datasets or redistribution require separate permission. This is a negotiation checklist, not an executed agreement or finished contract clause.

## Data and outputs require their own review

The data commons records sources and access methods. Streaming avoids unnecessary copies but does not remove access terms, attribution, database rights or sovereignty obligations. The cached Fire VASE archive does not itself establish reuse rights for its FIRED polygons or every embedded source. FIRED asset-level license/citation and VASE archive redistribution scope still need confirmation. Keep raw data, observation polygons, derived metrics and generated maps distinct in rights records; AI embeddings can inherit access and redistribution constraints from their inputs.

US government works can fall outside federal copyright under [17 USC 105](https://www.law.cornell.edu/uscode/text/17/105), but contractor work, third-party contributions and transferred copyrights require separate analysis. Government association alone is insufficient.

## Legal context and counsel questions

The [case-law dossier](legal/case-law.md) includes a directly relevant software benchmarking dispute, contract counterexamples, open-license enforcement, clickwrap assent and data copyright. It supports investigating permissions rather than assuming that either all benchmark restrictions are valid or all are void.

Ask counsel to confirm: institutional contracting authority and governing law; applicability of consumer-review protections to the actual contracting party; enforceability of each benchmark/confidentiality clause; ELMFIRE's added condition and commercial scope; GPL/AGPL obligations for the proposed architecture; output/data/map rights; trademark wording; and whether any access controls or export restrictions affect the selected package. No circumvention is part of this implementation.
