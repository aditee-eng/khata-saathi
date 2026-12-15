# Limits — what this is not

**One page, deliberately uncomfortable.** Every line below is something the demo cannot prove. Nothing here is hidden on stage; the demo script points at it when a judge asks *"what's wrong with it?"*

Date: **14 December 2026**. Product: Khata Saathi, Tech4Bharat 2026 submission.

---

## 1. What we did not do

**We could not run a field test.** No family, tehsil clerk, lekhpal, bank manager or lawyer used this, and none was available before submission. So the product's central claim — *"most of these are routine, not disputed"* — is a **hypothesis**, not a result. What we did instead was make the hypothesis falsifiable: the app decides routine-vs-dispute with fixed rules, prints the rule it used, and refuses to file when a fact is contested. If the hypothesis is wrong, the refusal is where it shows up, cheaply.

**Three phone calls would replace three guesses.**

| # | The guess | What we invented | What one phone call replaces it |
|---|---|---|---|
| 1 | **The tehsil's paper list** per filing type | The checklist in `backend/config/` and the Papers tab | One call to a tehsil *naib-tehsildar* or a lekhpal: "for a succession mutation after a death, what exactly do you ask for, and in what form?" |
| 2 | **Normal stage days** after filing | `backend/config/stages.yaml` — every `expected` day is a placeholder | One call to the same tehsil: "how many days does each stage normally take, and what makes it run late?" |
| 3 | **A bank's checklist and LTV** | `backend/config/bank_checklist.yaml`, `ltv: 0.6` | One call to one branch manager: "against agricultural land, what do you ask for, and what share of a conservative value will you lend?" |

A fourth number is also flagged, though it is not in the three above: **settlement costs** (stamp duty ₹5,000, registration ₹1,000 in `backend/config/settlement.yaml`) are placeholders for a UP sub-registrar, not a quote.

All four are marked `[TO VALIDATE]` in the code and on screen. **Nothing in this repo closes them** — a document cannot; only the calls can.

## 2. Simulated, not integrated

| Simulated | Why it is not real | What would close it |
|---|---|---|
| Land record lookup | No Bhulekh API contract, no data-sharing permission | A Bhulekh/DILRMP integration agreement and an API key; or an operator who photographs the record, which is what the demo does instead |
| Filing at the tehsil | No e-filing access for a private product | An empanelled CSC/vendor channel, or a human courier step made explicit in the workflow |
| Stage updates | One scripted delay, not a live status feed | A status API, or the operator marking each stage as it happens |
| OTP / SMS | Codes are shown in the UI and logged | A DLT-registered SMS sender (TRAI rules) — real cost and paperwork |
| WhatsApp | Copy-paste text, no Business API | WhatsApp Business API approval and a number |
| The bank | One PDF in the lender's shape | A branch accepting the file; the valuation is an aid to their own valuer, never a substitute |

Each sits behind an adapter. The logic behind them is real and tested; the connection is not.

## 3. Coverage

| Limit | Consequence | What would close it |
|---|---|---|
| **One state: Uttar Pradesh** | The rule book is `up_v1.yaml`; no other state's succession law is modelled | A second rule book per state, with a lawyer's check for each |
| **One record format: printed khatauni** | No computerised print-out layouts, no Bhulekh screenshots, no Urdu or English records | More labelled samples; the readers are layout-driven, so this is data work, not a rewrite |
| **Heirs under 18 are not handled** | There is no age field on a person, so the app cannot tell a minor heir from an adult: it would give the minor the same share and wait for them to agree on their own phone. Only the operator spotting a child stops it | A UP revenue lawyer's opinion on the guardian's share and who signs, then an age field, a guardian role and tests |
| **Only s.108(2) clauses (a)–(d), with s.108(1), are modelled** | A widow who had already remarried before the succession is excluded (s.108(1)(iv)), but the sections around it — a woman's inherited interest passing on death, marriage or remarriage (s.109), and the preference rules (s.110, s.112) — are not applied. Female heirs carry a "may end under s.109" flag instead of an answer | Lawyer review of ss.109–112, then new clauses and tests |
| **Third gender heirs cannot be entered** | The official s.108 text names a third gender spouse, issue and sibling (inserted by U.P. Act 28 of 2020). The app has no such kind, so such an heir cannot be added at all: no share, no notice, no `needs_lawyer` — the case simply cannot be run | A lawyer's view on how the section applies, then a `kind` in the rule book, a relation in `shares.py`, notice copy and tests |
| **Clauses (e)–(o) of s.108 not modelled** | Remote collaterals return `needs_lawyer` instead of a guess | Same as above — extend the YAML, keep the refusal as the fallback |
| **No survey-map (naksha) reading** | The app checks the record's written extents, and flags a disagreement between readers or between papers, but it does not read khasra maps or decide boundaries; boundary disputes stop at Tier 4 | A map reader and a survey-office data source; until then, boundaries stay a revenue-authority question |
| **English and Hindi only** | The interface is English with Hindi content; there is no translation layer, so adding a language is UI work, not a switch | A language pass (string catalogue + fonts) with someone who speaks the target language |

## 4. Legal

- **Shares are a default position, not a ruling.** `backend/rules/up_v1.yaml` carries `lawyer_checked: false`. The clause order and quotations were checked against the official consolidated text and India Code on 14 Dec 2026 (`docs/legal/s108-sources.md`); **no lawyer has read them.**
- **The rule is under live challenge.** A batch of petitions challenges ss.108, 109 and 110 as discriminatory. The Allahabad High Court (Lucknow Bench) ordered the State to answer, found its affidavit "woefully lacking", and imposed ₹50,000 costs on 6 Aug 2026. **No judgment was found up to 14 Dec 2026.** If the Court strikes the section down, the shares the app prints change — the rule book is versioned data, so that is a new YAML file, not a code change.
- **Liability is unallocated.** Between the operator, the platform and the family, nobody has agreed who is responsible for a wrong share. This needs a lawyer and a contract, not code.
- **Not legal or financial advice.** No output may be used as one.

## 5. Evidence and security

- **The reading table is measured on recorded AI answers, not a complete live run.** On 14 Dec 2026 the live reader reproduced the same totals on every photo the free Groq tier allowed before its limit ran out (11 of 24 in the final paced run, 20 of 24 earlier), and read the demo photo live. A full live re-measure needs a paid tier or a fresh daily quota. The comparison logic, the arithmetic checks and the refusal to guess are real code; the stored answers are fixtures in `data/recorded/`.
- **No cost-per-case number exists.** We did not price it and will not invent one. The marginal cost is two API calls and a few seconds of Tesseract; the real cost is the operator's time, and that needs a real CSC's volumes.
- **Encryption protects a stolen backup, not a compromised server.** The Fernet key comes from `KHATA_KEY` or a `0600` file beside the photos — so anyone who can read the disk can read both. A production key belongs in a KMS.
- **No penetration test, no load test.** The append-only event log and the approval gate are tested; the deployment is not hardened.

## 6. What we deliberately did not build

- **No minor-heir path.** It touches share and triage logic, and guessing it the night before a demo is how prototypes become wrong quietly.
- **No new features after the rule verification.** The value was in removing credibility risks, not adding screens.

---

**If a judge asks "what's real?":** the reading, the rules, the checks, the approval gate and the log are real; the government and bank connections are labelled adapters; the field test is the thing we do next, and the three calls above are how it starts.
