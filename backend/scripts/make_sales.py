"""Invent land sales in 7 invented villages. Same seed, same file every time."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
VILLAGES = {  # name: (circle rate per ha, neighbours)
    "कल्पितपुर": (1_000_000, ["नमूनापुर"]),
    "नमूनापुर": (900_000, ["कल्पितपुर"]),
    "मिसालगंज": (1_400_000, []),
    # Four made-up villages for the high-confidence demo families (no neighbours, so they
    # never change Ram Pal's 2-sale Low demo or the other existing scenarios).
    "समृद्धिपुर": (1_100_000, []),
    "हरितपुरा": (950_000, []),
    "फसलपुर": (1_250_000, []),
    "काल्पनिकनगर": (1_050_000, []),
}
# Recent sales are chosen by hand so the demo matches the pitch:
# Ram Pal's village has 2 (page 8: "2 sales -> confidence Low"),
# the other has 4 in 2023-26 (page 7: "Medium, 4 sales, 2023-26, same village").
# The four new villages each have 7 recent sales with a tight price spread, so the
# four high-confidence demo families score 10/10 (High).
RECENT = [  # village, date, area, price per ha for an irrigated plot on a road, irrigated, road
    ("कल्पितपुर", date(2025, 2, 11), 0.5, 1_150_000, True, False),
    ("कल्पितपुर", date(2026, 4, 3), 0.7, 1_250_000, True, True),
    ("मिसालगंज", date(2023, 12, 12), 0.6, 1_300_000, False, True),
    ("मिसालगंज", date(2024, 5, 20), 0.9, 1_600_000, True, True),
    ("मिसालगंज", date(2024, 10, 8), 0.4, 1_900_000, False, False),
    ("मिसालगंज", date(2026, 3, 15), 0.8, 2_100_000, True, False),
    # समृद्धिपुर: 7 sales, all irrigated, same village, within 2 years, ~3% price spread
    ("समृद्धिपुर", date(2025, 1, 18), 0.60, 1_240_000, True, True),
    ("समृद्धिपुर", date(2025, 4, 22), 0.45, 1_270_000, True, False),
    ("समृद्धिपुर", date(2025, 7, 9), 0.85, 1_300_000, True, True),
    ("समृद्धिपुर", date(2025, 10, 14), 0.50, 1_285_000, True, True),
    ("समृद्धिपुर", date(2026, 1, 27), 0.70, 1_320_000, True, False),
    ("समृद्धिपुर", date(2026, 5, 19), 0.40, 1_345_000, True, True),
    ("समृद्धिपुर", date(2026, 9, 8), 0.95, 1_360_000, True, True),
    # हरितपुरा: 7 sales, all irrigated, same village, within 2 years, ~3% price spread
    ("हरितपुरा", date(2025, 2, 5), 0.75, 1_075_000, True, True),
    ("हरितपुरा", date(2025, 5, 12), 0.55, 1_095_000, True, False),
    ("हरितपुरा", date(2025, 8, 21), 1.10, 1_110_000, True, True),
    ("हरितपुरा", date(2025, 11, 18), 0.60, 1_100_000, True, True),
    ("हरितपुरा", date(2026, 2, 9), 0.90, 1_135_000, True, False),
    ("हरितपुरा", date(2026, 6, 3), 0.45, 1_155_000, True, True),
    ("हरितपुरा", date(2026, 9, 17), 1.20, 1_170_000, True, True),
    # फसलपुर: 7 sales, all irrigated, same village, within 2 years, ~3% price spread
    ("फसलपुर", date(2025, 1, 25), 0.45, 1_415_000, True, True),
    ("फसलपुर", date(2025, 4, 30), 0.65, 1_440_000, True, False),
    ("फसलपुर", date(2025, 7, 17), 0.80, 1_460_000, True, True),
    ("फसलपुर", date(2025, 10, 27), 0.50, 1_450_000, True, True),
    ("फसलपुर", date(2026, 1, 15), 0.75, 1_495_000, True, False),
    ("फसलपुर", date(2026, 5, 6), 0.35, 1_520_000, True, True),
    ("फसलपुर", date(2026, 9, 29), 1.05, 1_540_000, True, True),
    # काल्पनिकनगर: 7 sales, all irrigated, same village, within 2 years, ~3% price spread
    ("काल्पनिकनगर", date(2025, 2, 14), 0.50, 1_195_000, True, True),
    ("काल्पनिकनगर", date(2025, 5, 27), 0.70, 1_215_000, True, False),
    ("काल्पनिकनगर", date(2025, 8, 11), 0.60, 1_230_000, True, True),
    ("काल्पनिकनगर", date(2025, 11, 6), 0.95, 1_220_000, True, True),
    ("काल्पनिकनगर", date(2026, 2, 24), 0.55, 1_260_000, True, False),
    ("काल्पनिकनगर", date(2026, 6, 16), 0.80, 1_280_000, True, True),
    ("काल्पनिकनगर", date(2026, 10, 2), 1.10, 1_295_000, True, True),
]


def multiplier(irrigated: bool, road: bool) -> float:
    return (1.15 if irrigated else 1) * (1.10 if road else 1)


def row(village, day, area, price, irrigated, road) -> list:
    yes = {True: "yes", False: "no"}
    return [village, day.isoformat(), area, int(round(price, -3)), yes[irrigated], yes[road]]


def main() -> None:
    rng = random.Random(2026)
    DATA.mkdir(exist_ok=True)
    with (DATA / "circle_rates.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["village", "rate_per_ha", "neighbours"])
        w.writerows([v, rate, ";".join(near)] for v, (rate, near) in VILLAGES.items())
    rows = []
    for village, (rate, _) in VILLAGES.items():
        for _ in range(10):  # too old to count
            irrigated, road = rng.random() < 0.6, rng.random() < 0.5
            day = date(2020, 1, 1) + timedelta(days=rng.randrange(0, 1000))
            area = round(rng.uniform(0.2, 1.6), 2)
            rows.append(row(village, day, area, rate * rng.uniform(0.8, 1.0) * multiplier(irrigated, road) * area, irrigated, road))
    for village, day, area, per_ha, irrigated, road in RECENT:
        price = per_ha * multiplier(irrigated, road) / multiplier(True, True) * area
        rows.append(row(village, day, area, price, irrigated, road))
    with (DATA / "sales.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["village", "date", "area_ha", "price", "irrigated", "road_access"])
        w.writerows(sorted(rows, key=lambda r: (r[0], r[1])))
    print(f"{len(rows)} sales written to {DATA / 'sales.csv'}")


if __name__ == "__main__":
    main()
