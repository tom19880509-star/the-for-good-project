"""Recalculate FY2024/25 OIA costs using TBL Appendix 1. Python 3, standard library."""
import hashlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile


def rows(book, index, strings):
    root = ET.fromstring(book.read(f"xl/worksheets/sheet{index}.xml"))
    result = {}
    for row in root.findall(".//{*}row"):
        record = {}
        for cell in row.findall("{*}c"):
            value = cell.findtext("{*}v")
            if value is None:
                continue
            if cell.get("t") == "s":
                value = strings[int(value)].strip()
            record[cell.get("r").rstrip("0123456789")] = value
        result[int(row.get("r"))] = record
    return result


path = Path(sys.argv[1])
if hashlib.sha256(path.read_bytes()).hexdigest() != "b03d7b28929dba8d1858a9466278c2e48b18b34ea0c1ecf0c1d9586d4ab45d1f":
    sys.exit("Different workbook. Check its version and layout before reusing this calculation.")
with ZipFile(path) as book:
    shared = ET.fromstring(book.read("xl/sharedStrings.xml"))
    strings = ["".join(t.text or "" for t in item.findall(".//{*}t")) for item in shared]
    psc, rates, fy = [rows(book, index, strings) for index in (2, 3, 14)]

agencies = range(2, 105)
names = {fy[i]["A"] for i in agencies}
assert len(names) == 103
# Label matches for the June half-year only. Keys are rows in 14.FY2025.
june_labels = {
    38: "Crown Law Te Tari Ture o te Karauna",
    39: "Ministry of Disabled People – Whaikaha",
    61: "Ministry for Women Manatū Wāhine",
    78: "Independent Monitor of the Oranga Tamariki System",
}
for label, count, half in (("EB", "EC", "B"), ("EL", "EM", "J")):
    data = {r[label]: int(r[count]) for i, r in psc.items()
            if i > 9 and label in r and r.get(count, "").isdigit()}
    mapped = {i: fy[i]["A"] for i in agencies}
    if half == "J":
        mapped.update(june_labels)
    assert set(mapped.values()) == set(data) and len(data) == 103
    for i in agencies:
        assert data[mapped[i]] == int(fy[i][half]), (half, i)
    print(half, sum(data.values()))

counts = {i: int(fy[i]["B"]) + int(fy[i]["J"]) for i in agencies}
assert all(counts[i] == int(fy[i]["R"]) for i in agencies)
top = sorted(counts, key=counts.get, reverse=True)[:3]
assert top == [2, 3, 4]


def report(column, values, total_row):
    subtotal = sum(values[i] for i in top)
    total = sum(values.values())
    assert abs(total - float(fy[total_row][column])) < 0.01, column
    print(f"{column} {subtotal:,.2f} / {total:,.2f} = {subtotal / total:.2%}")


report("R", counts, 106)
complex_rate = float(rates[21]["C"])
for col, mix_row in zip("STUVWX", (None, None, 28, 28, 31, 31)):
    routine_rate = float(rates[25 if col in "SUW" else 24]["C"])
    costs = {}
    for i in agencies:
        # Note 2.1 groups rows 2–7 separately. C is each group's majority weight.
        routine_group = i <= 7
        weights = rates[mix_row if routine_group else mix_row + 1] if mix_row else {"C": 1, "D": 0}
        routine, complex_ = "CD" if routine_group else "DC"
        unit = float(weights[routine]) * routine_rate + float(weights[complex_]) * complex_rate
        costs[i] = counts[i] * unit
        assert abs(costs[i] - float(fy[i][col])) < 0.01, (i, col)
    report(col, costs, 105)
    if col == "W":
        second = sorted(costs, key=costs.get, reverse=True)[1]
        print("Second by cost in W", fy[second]["A"], f"{costs[second]:,.2f}")
