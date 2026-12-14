# s.108, U.P. Revenue Code 2006 — sources and status

**Accessed:** 14 December 2026. **Checked by a lawyer:** no. **Who should check:** a UP revenue lawyer before any real use.

This note exists because the app computes default shares from s.108(2)(a), and "married daughter gets nothing" is the most consequential sentence it prints. It must rest on the official text, not on a deck.

---

## 1. What the section says

**U.P. Revenue Code, 2006 (U.P. Act No. 8 of 2012), s.108 — General order of succession to male bhumidhar, asami or government lessee.**

Sub-sections (1)(i)–(iv), verbatim from the State's consolidated text:

> (i) the heirs specified in any one clause of sub-section (2) shall take simultaneously in equal shares;
> (ii) the heirs specified in any preceding clause of sub-section (2) shall take to the exclusion of all heirs specified in succeeding clauses, that is to say, those in clause (a) shall be preferred to those in clause (b), those in clause (b) shall be preferred to those in clause (c) and so on, in succession;
> (iii) if there are more widows than one … all such widows together shall take one share;
> (iv) the widow or widowed mother or the father's widowed mother or the widow of any predeceased male lineal descendant … shall inherit only if she has not remarried.

Sub-section (2), clauses (a)–(d) (the ones the app walks), verbatim:

> (a) Widow, or third gender spouse, unmarried daughters, third gender issue and the male lineal descendants in the male line of descent per stirpes:
> **Provided** that the widow, unmarried daughters, third gender issue and sons howsoever shall inherit per stirpes the share which would have devolved upon the predeceased son had he been alive;
> (b) Mother and father;
> (c) Married daughter;
> (d) Brother, unmarried sister, third gender sibling being respectively the son and daughter, third gender issue of the same father as the deceased, and son, unmarried daughter, third gender issue of predeceased brother, the predeceased brother, having been the son of the same father as the deceased.

Clauses (e)–(o) continue down to remote collaterals. The app does not model them; it reports `needs_lawyer` instead of guessing.

**Sources**

| Purpose | Source | Note |
|---|---|---|
| Consolidated text of s.108 | `https://vaad.up.nic.in/pdf/Revenue_code_2006_englist_hindi_updated.pdf` (UP Revenue Department) | Header: *Last Updated: 05-03-2021*; bilingual; s.108 at p.50 |
| Same text, single page | `https://indiankanoon.org/doc/193621385/` | Headnote: *Substituted by U.P. Act No. 4 of 2016, dated 11.3.2016* |
| Amendment history | `https://www.indiacode.nic.in/handle/123456789/17001` (India Code, UP) | Record last updated 19 Oct 2026 |
| Latest amending Act | U.P. Act No. 20 of 2026 (UP Revenue Code (Amendment) Act, 2026), gazette 31 Aug 2026 | Amends **s.80(8) only** — land-use change declarations. **s.108 untouched.** |

## 2. Amendment history of s.108

| Act | Effect on s.108 |
|---|---|
| **U.P. Act No. 4 of 2016** (dated 11.3.2016), s.83 | Substituted the whole section. This is the substitution that moved "married daughter" from clause (d) into clause (c). |
| **U.P. Act No. 28 of 2020**, s.9 | Inserted "third gender" as heir and spouse throughout. |
| U.P. Act No. 20 of 2026 | **No change** to s.108. |

**Consequence for the app:** the deck's clause letters were right. `rules/up_v1.yaml` cites (a) widow + unmarried daughters + male lineal descendants, (b) mother and father, (c) married daughter, (d) brother and unmarried sister — and the official text matches that order.

## 3. Litigation — the rule is under challenge, not amended

A batch of petitions challenges ss.108, 109 and 110 as discriminatory against married and widowed daughters (Articles 14, 15, 21):

- Lead PIL filed **2019** (Siddhartha Shukla); connected matters include **PIL No. 856 of 2021** (Skand Bajpai) and a petition by **Poulomi Pavini Shukla** in person. Reported as five pleas.
- **12 January 2026** — Allahabad High Court (Lucknow Bench), Justices Rajan Roy and Abdhesh Kumar Chaudhary: the State's counter-affidavit is *"woefully lacking in necessary averments… Only legislative history of the provision has been given."* The State admitted a Cabinet sub-committee was constituted in **2018** to consider equal rights for unmarried, married and widowed daughters, that **no meeting was ever held**, and that it is being reconstituted. The Court directed the ACS/Principal Secretary (Revenue) to file a personal affidavit and answer whether the State has a stand on constitutionality.
- **6 August 2026** — the Court ordered the ACS (Revenue) to appear, imposed **₹50,000 costs** on the State for not complying with its order of 16 December 2025, and listed the matter for **12 August 2026**.
- **No judgment found** up to 14 December 2026. **No amendment on the substance** has been enacted.

Sources: LiveLaw, 15 Jan 2026 (`livelaw.in/.../up-revenue-code-allahabad-high-court-woefully-lacking-affidavit-women-succession-rights-in-agriculture-land-519168`); Hindustan (Live Hindustan), 6 Aug 2026 (`livehindustan.com/national/story-high-court-orders-action-on-revenue-code-inheritance-laws-201786032342377.html`).

## 4. What the app therefore prints, and why

- `status: current_default` — correct: the section is in force and applies until a court holds otherwise.
- `lawyer_checked: false` — correct: no lawyer has read this note.
- The heir who is excluded is told, privately, that the rule is **challenged in the Allahabad High Court** and where free legal aid is.
- Shares are described as a **default position, not a ruling**.

## 5. What remains [TO VALIDATE]

1. Whether the batch was decided after September 2026 — **re-check before any real use**.
2. Whether any interim order affects a pending mutation while the petitions are pending.
3. ss.110 and 112 (preference to male heirs and unmarried daughters; effect of a widow's remarriage) — the app does not model these; a lawyer should say whether they change the four-tier triage.
4. Third gender heirs are named in this section (spouse, issue, sibling) but the app has no kind for them, so such a case cannot be entered at all — see `docs/limits.md`.
5. The tehsil's own practice where the recorded holder died before 2016 (pre-Act text applied to the succession, not the filing).
