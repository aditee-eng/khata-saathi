"""How good are the two readers, and does comparing them catch the mistakes? Uses the 24 labelled records."""

import json
import os
import time
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

from app import env  # .env, so a script sees the same key as the server
from app import groq
from app.extract.compare import compare, tidy
from app.extract.ocr_reader import OcrReader
from app.extract.schema import EMPTY, ReadKhatauni
from app.extract.vision_reader import GroqReader, ReaderUnavailable, read_with_ai

LABELLED = Path(__file__).resolve().parents[2] / "data" / "samples" / "labelled"


def fields(k: ReadKhatauni) -> dict[str, str | None]:
    """Plots are named by their number, so row order doesn't matter."""
    out = {f: tidy(getattr(k, f), f) for f in ("village", "khata_no", "total_area_ha", "remarks")}
    for i, o in enumerate(k.owners):
        out |= {f"owners[{i}].{f}": tidy(getattr(o, f), f) for f in ("name", "father_name", "share")}
    for i, p in enumerate(k.plots):
        out |= {f"plots[{i}].{f}": tidy(getattr(p, f), f) for f in ("khasra_no", "area_ha")}
    return out


def score(pause: float = 0.0, retry_wait: float = 0.0) -> dict:
    """Score all labelled photos. No sleeping by default: pacing belongs to main(), not to tests."""
    ocr = OcrReader()
    tally: dict[str, Counter] = defaultdict(Counter)
    unflagged_wrong, sources = [], Counter()
    pictures = sorted(LABELLED.glob("*.png"))
    for n, png in enumerate(pictures):
        if n and pause:
            time.sleep(pause)  # free-tier burst limits: one picture every 15s, no fallback surprise
        truth = fields(ReadKhatauni.model_validate_json((LABELLED / f"{png.stem}.truth.json").read_text(encoding="utf-8")))
        image = Image.open(png)
        try:
            ai = read_with_ai(image)
            if ai.source != "LIVE" and groq.has_key():
                if retry_wait:
                    time.sleep(retry_wait)  # a burst limit is not an answer: give the live reader one more try
                ai = read_with_ai(image)
                if ai.source != "LIVE":
                    try:  # say why the live reader was not used, so a mixed run cannot pass as a live one
                        GroqReader().read(image)
                    except ReaderUnavailable as e:
                        print(f"{png.stem:22} fallback reason: {e}", flush=True)
            sources[f"{ai.source}: {ai.detail}"] += 1
            print(f"{png.stem:22} {ai.source}", flush=True)
            a = ai.khatauni
        except ReaderUnavailable as e:
            sources[f"none: {e}"] += 1
            print(f"{png.stem:22} NONE", flush=True)
            a = EMPTY
        b = ocr.read(image)
        for name, got in (("AI reader", fields(a)), ("Text scanner", fields(b))):
            for f, right in truth.items():
                tally[name]["right" if got.get(f) == right else "blank" if got.get(f) is None else "WRONG"] += 1
        results = {r.field: r for r in compare(a, b)}
        for f, right in truth.items():
            r = results.get(f)
            if r is None or r.flagged:
                tally["Both, compared"]["sent to a person"] += 1
            elif r.value == right:
                tally["Both, compared"]["filled in, right"] += 1
            else:
                tally["Both, compared"]["filled in, WRONG"] += 1
                unflagged_wrong.append(f"{png.stem} {f}: {r.value} should be {right}")
        tally["kind " + png.stem.split("_")[1]]["fields"] += len(truth)
        tally["kind " + png.stem.split("_")[1]]["sent to a person"] += sum(results[f].flagged for f in truth if f in results)
    return {"tally": {k: dict(v) for k, v in tally.items()}, "unflagged_wrong": unflagged_wrong, "sources": dict(sources)}


def main() -> None:
    env.load_env()
    s = score(pause=float(os.environ.get("ACCURACY_PAUSE_SECONDS", "15")), retry_wait=30)
    for name, counts in s["tally"].items():
        print(f"{name:20}", ", ".join(f"{k} {v}" for k, v in counts.items()))
    print("AI answers came from:", s["sources"])
    print(f"Wrong and NOT flagged: {len(s['unflagged_wrong'])}")
    for x in s["unflagged_wrong"]:
        print("  ", x)


if __name__ == "__main__":
    main()
