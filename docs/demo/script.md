# Demo script — 3:30 (cut list takes it to 2:30)

**Record with the wifi off.** Nothing in this script depends on a live call, and saying so on camera is worth more than any feature.
**If `.env` holds a Groq key, move it aside first** (`mv .env .env.off`): with a key set and no network, each photo read tries Groq for up to 60 s before falling back, and the explanation does the same. Without the key the recorded answers are instant and the screen says `RECORDED`. Put it back after the recording.
**What you need open:** `http://localhost:8100`, signed in as `anita` / `2468`. One extra window for the heir's phone page. A second tab on the scenario list.

**Length:** 3:30 as written. If the submission caps the video at 3:00, take cut items 1–3 and tighten the papers beat — do not shorten the disagreement or Sunita's page.

**Rule for the whole recording:** every number you say is either on screen or comes from `docs/legal/s108-sources.md` or the README evidence table. Nothing else.

---

## 0:00 — The problem (25s)

**Screen:** the case list. Do not click yet.

> "A farming family's land is still in the name of a father who died in 2019. The bank won't lend against it. Nobody can tell them whether fixing it is routine paperwork or a real dispute — so they pay a middleman per trip, and find out about the mistake after the rejection.
> Our hypothesis: most of these are routine. They're just unexplained."

## 0:25 — The photo, read twice (40s)

**Click:** *Ram Pal, from the photo*.

> "The operator photographs the khatauni. Two readers check it separately — a vision model and an OCR scanner."

**Pause on the disagreement panel.**

> "The AI reads 0.3500. The scanner reads 0.8500, because of this pen mark. **That's the point.** A single AI would have written 0.85 and nobody would have known."

**Click:** confirm 0.3500.

> "The operator decides. Not the model."

## 1:05 — Explain, then triage (30s)

**Play the Hindi read-aloud** (~5s only, then continue).

> "The record is explained in Hindi, from the confirmed reading — never from the photo."

**Click:** *Triage*. Answer all five "no".

> "Five questions and the family tree. **Fixed rules, not AI.** All no → Tier 1, routine."

## 1:35 — Shares (35s)

**Click:** *Shares*.

> "Widow, two sons, one unmarried daughter — a quarter each. Default under section 108, not a ruling."

**Point at Sunita.**

> "Sunita is married, so under the rule as it stands she gets nothing. The app says so **to her, privately**, with the free legal aid number."

**Beat.**

> "And that rule is under challenge in the Allahabad High Court right now. The State was ordered to answer, and fined fifty thousand rupees for not doing it."

## 2:10 — Papers (25s)

**Click:** *Papers*.

> "Every paper checked against every other. रामपाल here, 'Ram Pal Singh' there — same name under schwa deletion, so it drafts a same-person affidavit. The family register is missing, so it asks for it."

## 2:35 — Consent (25s)

**Open the heir window.**

> "Each heir gets their own link. Suresh is in Surat. He sees only his own share, and his own name."

**Enter the code, agree.**

> "A separate approval, bound to this exact draft."

## 3:00 — File, then the new record (25s)

**Click:** approve → file.

> "Filing needs every precondition — every heir answered, a share-holder approved, no open objection. The machine checks; the operator cannot skip it."

**Cut to Tracking, stage runs late.**

> "A stage runs seven days late, so it drafts the follow-up letter."

**Cut to the new-record check.**

> "The new khatauni comes back with a clerk's mistake. It's refused."

**Cut to Valuation.**

> "Two nearby sales, so the value is a range with **low** confidence. Never one guess. One PDF for the bank."

## 3:30 — Close (20s)

**Cut to:** `what_if_will_appears` → Tier 4.

> "And when there is a will, or a fraud, or an objection — it stops. Nothing is filed. **Knowing where to stop is the feature.**"

**Final line, to camera:**

> "AI reads and explains. Plain code decides. 422 tests. Six families. One state, made-up data, nothing here is legal advice."

---

## Cut list (gets you to 2:30)

Cut in this order, and only if you need the time:

1. Hindi read-aloud (keep the caption "explained in Hindi").
2. New-record refusal — say it in one line instead.
3. The follow-up letter beat — one line: "a late stage drafts the letter".
4. Suresh's OTP — show the page, skip the typing.

**Never cut:** the 0.3500/0.8500 disagreement, Sunita's private page, the Tier 4 refusal.

## Say this, not that

| Say | Not |
|---|---|
| "Two readers, compared" | "Our AI is accurate" |
| "Default under the Code, not a ruling" | "It calculates the legal shares" |
| "No field test yet" | "Validated with farmers" |
| "Filed at the tehsil is simulated" | "We file it" |
| "422 automated tests" | "Production ready" |

## If a judge interrupts

- **"Is this real?"** → "The reading, the rules, the checks and the log are real. Filing, SMS, WhatsApp and the bank are adapters, labelled on screen. Six months to swap them."
- **"Why won't ChatGPT do this?"** → "It would read the photo. It wouldn't refuse to file. The refusal is the product."
- **"Show me another family."** → the scenario list, `married_daughter_only` or `what_if_will_appears`.
- **"What's wrong with it?"** → "No field test, no minors, three guessed numbers, and the section is under challenge. It's all in `docs/limits.md`."
