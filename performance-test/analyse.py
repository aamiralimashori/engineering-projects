"""Compare two invented temperature series. No production limits or data are used."""

import argparse
import csv
from math import isfinite
from pathlib import Path

SAMPLE = Path(__file__).with_name("readings.csv")
STEP = 2
LOW, HIGH = 3.5, 4.5
NEEDED = 3
RUNS = ("steady", "interrupted")


def read_runs(path=SAMPLE):
    runs = {name: [] for name in RUNS}
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        if rows.fieldnames != ["minute", *RUNS]:
            raise ValueError("Expected columns minute,steady,interrupted")
        previous = -1
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"Wrong number of columns at line {rows.line_num}")
            minute = int(row["minute"])
            if minute <= previous or minute % STEP:
                raise ValueError("Minutes must increase on a two-minute schedule")
            for name in RUNS:
                raw = row[name].strip()
                value = float(raw) if raw else None
                if value is not None and not isfinite(value):
                    raise ValueError("Use a blank for missing measurements")
                runs[name].append((minute, value))
            previous = minute
    return runs


def first_window(readings):
    """Return the end of the earliest complete in-band window, or None."""
    count = 0
    previous = None
    for minute, value in readings:
        if previous is not None and minute - previous != STEP:
            count = 0
        previous = minute
        count = count + 1 if value is not None and LOW <= value <= HIGH else 0
        if count == NEEDED:
            return minute
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=SAMPLE)
    args = parser.parse_args()
    try:
        data = read_runs(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for name, samples in data.items():
        end = first_window(samples)
        result = "no complete window" if end is None else f"{end} min"
        print(f"{name:12} {result}")
