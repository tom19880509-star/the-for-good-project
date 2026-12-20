"""Offline aggregate check of two specific MSD releases. Python 3.10+."""
import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile

from welfare import window_gap

MAY = "6144b3e7d85f814e5176f50cadbc50fb6d60e1e5f5779657ff0ec00e709999df"
JULY = "8f73b5d33cf319d22716d29a5658da667c7b9f03a40e97c74eb1cdeae97d6ae4"
AMOUNTS = ("AA", "AC", "AE", "AG", "AI")
HEADERS = ("Z", "AB", "AD", "AF", "AH")
QUARTERS = ("March 2023", "June 2023", "September 2023", "December 2023", "March 2024")


def first_sheet(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("Workbook changed. Check the revision and layout before comparing.")
    with ZipFile(path) as book:
        strings = ["".join(s.itertext()) for s in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
    rows = {}
    for row in sheet.findall(".//{*}row"):
        cells = {}
        for c in row:
            col = c.get("r").rstrip("0123456789")
            if col not in ("A", "B", *HEADERS, *AMOUNTS):
                continue
            value = c.findtext("{*}v")
            if value is not None:
                cells[col] = strings[int(value)] if c.get("t") == "s" else value
        rows[int(row.get("r"))] = cells
    return rows


def money(value):
    # Remove XML floating representation noise only for the cent-denominated table.
    amount = Decimal(value)
    cents = amount.quantize(Decimal("0.01"))
    if abs(cents - amount) >= Decimal("0.00001") or amount < 0:
        raise ValueError("Check amount precision or sign")
    return cents


def index(records):
    table = {}
    for label, value in records:
        key = label.strip()
        if not key or key in table:
            raise ValueError("Missing or duplicate label after trimming")
        table[key] = value
    return table


def compare(release, series):
    groups = {"five_only": 0, "one_only": 0, "both": 0, "neither": 0, "unavailable": 0}
    common = release.keys() & series.keys()
    for key in common:
        quarters = series[key]
        if len(quarters) != 5:
            raise ValueError("Five quarters required")
        five = window_gap(release[key], quarters)
        one = window_gap(release[key], quarters[-1:])
        if five is None or one is None:
            groups["unavailable"] += 1
            continue
        group = {(True, True): "both", (True, False): "five_only",
                 (False, True): "one_only", (False, False): "neither"}
        groups[group[five[1], one[1]]] += 1
    return {"matched": len(common), "may_only": len(release) - len(common),
            "july_only": len(series) - len(common), **groups}


def report(may_path, july_path):
    may = first_sheet(may_path, MAY)
    july = first_sheet(july_path, JULY)
    if ("1 January 2023 to 31 March 2024" not in may[1]["A"]
            or may[20]["B"] != "Amount Granted" or may[217]["A"].strip() != "Total"
            or "Auckland region" not in july[3]["A"]
            or tuple(july[32][k] for k in HEADERS) != QUARTERS
            or any(july[33][k] != "Amount granted" for k in AMOUNTS)
            or july[710]["A"] != "Total"):
        raise ValueError("Check table definitions")
    release = index((may[i]["A"], money(may[i]["B"])) for i in range(21, 217))
    all_rows = index((july[i]["A"], tuple(Decimal(july[i][k]) for k in AMOUNTS))
                     for i in range(34, 710))
    if any(x < 0 or x != int(x) for amounts in all_rows.values() for x in amounts):
        raise ValueError("Expected non-negative whole-dollar quarters")
    series = {k: v for k, v in all_rows.items() if sum(v) > 0}
    total = money(may[217]["B"])
    if sum(release.values()) != total or min(release.values()) <= 0:
        raise ValueError("Check coverage of the May release")
    published = sum(Decimal(july[710][col]) for col in AMOUNTS)
    row_sum = sum(sum(v) for v in series.values())
    return {**compare(release, series), "may_table_nzd": str(total),
            "july_five_quarter_totals_nzd": str(published),
            "july_row_sum_minus_totals_nzd": str(row_sum - published),
            "july_last_quarter_nzd": july[710]["AI"],
            "published_totals_difference_nzd": str(published - total)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("may", type=Path)
    parser.add_argument("july", type=Path)
    args = parser.parse_args()
    print(json.dumps(report(args.may, args.july), indent=2))
