# The ten questions a hostile reviewer asks

**How to use this:** ask them in this order. Every answer is one or two lines and points at a screen or a file, so the answer is always *"let me show you"*, never *"we believe"*.

---

### 1. Is this legal advice?

**No — it computes a default and says so.** Every share screen carries *"Default position under the Code as it stands, not a ruling"*, the rule book carries `lawyer_checked: false`, and tiers 3 and 4 refuse to file.
**Show:** the shares screen; `backend/rules/up_v1.yaml:9`.

### 2. What happens when s.108 changes?

**The rule is data, not code.** `rules/up_v1.yaml` holds the clause order, citations and disclaimer; a change is a new versioned file, and `status` already distinguishes `current_default` from `proposed`.
**Show:** `docs/legal/s108-sources.md` — the amendment history and the pending Allahabad High Court batch.

### 3. Who is liable if the share is wrong?

**Not answered, and we won't pretend it is.** The design pushes the decision to a human (the operator), prints that it is a default, and gives each heir their own private view plus a free-legal-aid pointer — but liability between operator, platform and family is unallocated.
**Say plainly:** "This is the first thing a real deployment has to settle, and it needs a lawyer, not code."

### 4. Why not just use Bhulekh?

**Bhulekh tells you what the record says. It does not tell you whether the record is right, or what to do about it.** Mutation is not title: the app reads the record, checks its arithmetic, compares it against the other papers, and then decides whether this is paperwork or a dispute.

### 5. What happens with no internet?

**The demo runs with the wifi off.** Tesseract is local; the vision reader falls back to recorded readings and labels them `RECORDED` on screen; the Hindi voice is the macOS offline voice.
**Show:** run it with the network off, or play the recorded run.

### 6. What stops the operator from lying?

**Three things, and one thing it does not stop.** Every move writes an `events` row and the database refuses `UPDATE` and `DELETE` on that table; each heir answers on their own link and sees only their own share; an approval is bound to the exact draft it approved, so a later "yes" under pressure cannot close an objection. **It does not stop an operator photographing a forged khatauni** — the app checks the record's internal consistency, not its authenticity.

### 7. How is this different from a CSC agent filling a form?

**A form-filler starts where the family already knows what to file.** This decides *routine or dispute* first, and in the dispute case it files nothing. The value is the refusal, not the form.

### 8. What does it cost per case?

**We have not priced it, and won't invent a number.** The marginal cost is two API calls and a few seconds of Tesseract; the real cost is the operator's time. Pricing needs a real CSC's volumes.
**Say plainly:** "Not measured. That is a limit in `docs/limits.md`."

### 9. What happens to the family's photos?

**Encrypted with Fernet, EXIF stripped by re-encoding, Aadhaar reduced to four digits, and the key comes from `KHATA_KEY` or a `0600` file beside them — so anyone who can read the disk can read both.** A production key belongs in a KMS.
**Show:** `backend/app/photos.py:28`.

### 10. Show me a family that is not Ram Pal.

**Six scenarios, covering all four tiers.** `married_daughter_only`, `what_if_area_differs_from_map`, `what_if_spoken_split`, `what_if_sunita_objects` (an objection → Tier 3, nothing filed), `what_if_will_appears` (a will → Tier 4, stop).
**Show:** the scenario list; load `what_if_will_appears` and let it refuse.

---

## What we are not claiming

- Not field-tested. No family, tehsil, bank or lawyer has used it.
- One state, one record format, printed records only.
- Three numbers are still guesses: the tehsil's paper list, normal stage days, and a bank's checklist and LTV.
- The share rule is the current default under challenge, not a settled position.

## Questions we could not answer, and who could

| Question | Who |
|---|---|
| Is a minor heir's guardian share a Tier 1 case or Tier 4? | A UP revenue lawyer |
| What does a mutation actually cost and how long does it take? | One tehsil, one visit |
| Will a bank accept this valuation PDF? | One branch manager |
| Would a CSC operator pay for this, and per case or per month? | Three CSC operators |
