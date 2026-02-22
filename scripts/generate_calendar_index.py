#!/usr/bin/env python3
"""Generate a compact BS month-days lookup table from data/calendar/years/*.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS_DIR = ROOT / "data" / "calendar" / "years"
OUTPUT_FILE = ROOT / "data" / "calendar" / "bs-month-days.json"

MONTH_KEYS = [
    "Baishakh",
    "Jestha",
    "Ashadh",
    "Shrawan",
    "Bhadra",
    "Ashwin",
    "Kartik",
    "Mangsir",
    "Poush",
    "Magh",
    "Falgun",
    "Chaitra",
]

DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def parse_day_number(raw: str) -> int | None:
    cleaned = raw.strip().translate(DEVANAGARI_DIGITS)
    if not cleaned:
        return None
    return int(cleaned) if cleaned.isdigit() else None


def main() -> None:
    years_data: dict[str, list[int]] = {}

    for year_file in sorted(YEARS_DIR.glob("*.json")):
        year = year_file.stem
        with year_file.open("r", encoding="utf-8") as f:
            payload = json.load(f)

        month_lengths: list[int] = []
        for month_key in MONTH_KEYS:
            cells = payload.get(month_key, [])
            days = {
                day_num
                for cell in cells
                if (day_num := parse_day_number(str(cell.get("np", "")))) is not None
            }
            month_lengths.append(max(days) if days else 0)

        years_data[year] = month_lengths

    output = {
        "anchor": {
            "bs": {"year": 1970, "month": 1, "day": 1},
            "ad": "1913-04-13",
        },
        "months": MONTH_KEYS,
        "years": years_data,
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
        f.write("\n")

    print(f"Generated {OUTPUT_FILE.relative_to(ROOT)} for {len(years_data)} years.")


if __name__ == "__main__":
    main()
