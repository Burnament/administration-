# Benchmarking: case law and statutory context

Research date: **2026-12-05**. US focus, with Colorado institutional planning in mind. These are selected primary authorities, not a legal opinion, exhaustive survey or current citator certification. Courts, procedural posture and governing law matter. Counsel should check subsequent treatment and the actual agreements before relying on an entry.

## Direct software benchmark dispute

**People v. Network Associates, Inc., 195 Misc. 2d 384, 758 N.Y.S.2d 466 (N.Y. Sup. Ct., N.Y. County, Jan. 6, 2003).** The New York trial court enjoined deceptive software packaging/download language restricting publication of reviews and benchmark results. Its reasoning addressed the impression that external rules prohibited publication and the mismatch with the integrated license agreement. The court also required advance notice to the Attorney General before future restrictions. This is useful context for challenging deceptive restrictions, not a nationwide holding invalidating every negotiated benchmark clause. [Official opinion, volume pages 384–390](https://www.nycourts.gov/reporter/files/bv/195Misc2d.pdf#page=410).

## Contract terms can independently matter

**SAS Institute Inc. v. World Programming Ltd., 874 F.3d 370 (4th Cir. 2017), Nos. 16-1808/16-1857, Oct. 24, 2017.** The court affirmed license-contract liability involving reverse engineering and nonproduction restrictions under North Carolina law. It vacated the copyright judgment and directed dismissal of that claim as moot. This concerned competing software development, not ordinary publication of timing measurements. It illustrates why a copyright argument does not resolve contractual permission. Fourth Circuit authority does not itself settle Colorado law. [Opinion text](https://law.justia.com/cases/federal/appellate-courts/ca4/16-1808/16-1808-2017-10-24.html).

**Bowers v. Baystate Technologies, Inc., 320 F.3d 1317 (Fed. Cir. 2003), Jan. 29, 2003.** Applying First Circuit law on the relevant issues, the majority upheld a contractual reverse-engineering restriction against a copyright-preemption challenge; Judge Dyk dissented. It is a contract counterpoint, not a holding that black-box benchmarking is reverse engineering or that every EULA is enforceable everywhere. [Opinion text](https://law.justia.com/cases/federal/appellate-courts/F3/320/1317/615628/).

**Hancock v. American Telephone & Telegraph Co., 701 F.3d 1248 (10th Cir. 2012), No. 11-6233, Dec. 11, 2012.** The court upheld relevant clickwrap assent/forum-selection and arbitration outcomes under Florida and Oklahoma law. Its circuit includes Colorado, but the opinion does not decide Colorado benchmark-publication rights. Preserve what terms an installer presents and who accepts them; an automated install can still create a contract question. [Official opinion](https://www.govinfo.gov/content/pkg/USCOURTS-ca10-11-06233/pdf/USCOURTS-ca10-11-06233-0.pdf).

## Public source still carries conditions

**Jacobsen v. Katzer, 535 F.3d 1373 (Fed. Cir. 2008), No. 08-1001, Aug. 13, 2008.** The court treated relevant Artistic License requirements as enforceable copyright-license conditions and vacated/remanded the preliminary-injunction ruling. This was not a final liability judgment interpreting the GPL or AGPL. It supports keeping attribution, modification and distribution conditions in the compliance plan even where no purchase price is charged. [Opinion text](https://law.justia.com/cases/federal/appellate-courts/cafc/08-1001/08-1001-2011-03-27.html).

## Access and facts are separate issues

**Van Buren v. United States, 593 U.S. 374 (2021), No. 19-783, June 3, 2021.** The Supreme Court limited the CFAA's “exceeds authorized access” provision to obtaining information from off-limits computer areas, rather than improper purpose alone. It does not authorize bypassing access controls or eliminate contract, copyright or DMCA claims. Use approved accounts and installations. [Official opinion](https://www.supremecourt.gov/opinions/20pdf/19-783_k53l.pdf).

**Feist Publications, Inc. v. Rural Telephone Service Co., 499 U.S. 340 (1991), No. 89-1909, Mar. 27, 1991.** The Supreme Court rejected copyright in facts and required originality in compilation authorship; the telephone listings at issue did not qualify. This helps distinguish measured facts from protected expression. It does not settle software-output ownership, access contracts, foreign database rights or rights in maps/images. Publish independently computed measurements with clear provenance. [Opinion text](https://supreme.justia.com/cases/federal/us/499/340/).

## Statutes to discuss alongside the cases

- [15 USC 45b, Consumer Review Fairness Act](https://www.law.cornell.edu/uscode/text/15/45b) voids certain review restrictions in covered form contracts with individuals. Its definitions include performance assessments, but institutional procurement is not automatically covered. Confidentiality and other statutory exceptions remain relevant; do not assume a university or business agreement qualifies.
- [17 USC 107](https://www.law.cornell.edu/uscode/text/17/107) identifies criticism and research among possible fair-use purposes and requires a four-factor analysis. Nonprofit research alone is not a blanket exemption or a resolution of separate contract issues.
- [17 USC 105](https://www.law.cornell.edu/uscode/text/17/105) addresses US government works; determine authorship and third-party contributions rather than relying on a federal project label.
- [17 USC 1201](https://www.law.cornell.edu/uscode/text/17/1201) separately regulates circumvention. Interoperability and other exceptions have specific conditions; a benchmark is not an automatic exception.

## Research limits and next review

No claim is made that these cases are unmodified by later authority. The dossier has not researched every state's contract law, international database rights, export rules or every model's negotiated agreement. Obtain an updated citator check, institutional counsel review and exact vendor documents for the intended operators, deployment and publication plan. Record the resulting scoped decisions in the [license register](../licenses.md), without putting confidential agreements in public Git.
