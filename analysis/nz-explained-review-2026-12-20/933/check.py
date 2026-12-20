"""Check two unmodified EMI R_MSS_C CSV downloads. Python standard library."""
import csv
import sys

FOUR = {"MRPL": "Mercury", "GENE": "Genesis Energy",
        "CTCT": "Contact Energy", "MERI": "Meridian Energy"}


def check(path, date, expected_counts, expected_total):
    with open(path, encoding="utf-8-sig", newline="") as f:
        raw = [row for row in csv.reader(f) if row]
    start = raw.index(["Month end", "Region ID", "Region name", "Entity ID",
                       "Entity name", "ICP count", "ICP share (%)"])
    for pair in (["Retail entity", "Parent company"], ["Market segment", "All ICPs"]):
        if pair not in raw[:start]:
            raise ValueError(f"{path} has different parameters")
    rows = raw[start + 1:]
    data = {r[3]: r for r in rows}
    if len(data) != 43 or len(rows) != 43 or any(
            r[:3] != [date, "NZ", "New Zealand"] for r in rows):
        raise ValueError(f"{path} has different coverage")
    for code, name in {**FOUR, "RB00": "Direct purchasers/generators"}.items():
        if data[code][4] != name:
            raise ValueError(f"{code} has a different label")
    counts = [int(data[c][5]) for c in FOUR]
    n = sum(counts)
    total = sum(int(r[5]) for r in rows)
    rb = int(data["RB00"][5])
    for r in rows:
        if round(100 * int(r[5]) / total, 2) != float(r[6]):
            raise ValueError(f"Check the published share for {r[3]} in {path}")
    for label, base in [("all", total), ("excluding RB00", total - rb)]:
        print(f"{date} {label} {n:,} / {base:,} = {100 * n / base:.4f}%")
    if (counts, total, rb) != (expected_counts, expected_total, 39):
        raise ValueError(f"{path} differs from the 20 December review, check for revisions")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 check.py june.csv november.csv")
    check(sys.argv[1], "30/06/2026", [595626, 520026, 476499, 461350], 2367625)
    check(sys.argv[2], "30/11/2026", [600240, 524016, 483483, 445900], 2380097)
