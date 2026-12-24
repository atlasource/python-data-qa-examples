# How to deduplicate four CSV rows without losing an order line
# Por qué dos pedidos pueden necesitar tres filas
import csv
from io import StringIO

raw = """order,line,sku,qty
A,1,007,2
A,2,011,1
B,1,007,1
A,1,007,2
"""
kept = {}
for row in csv.DictReader(StringIO(raw)):
    key = row["order"], row["line"]
    if key in kept and kept[key] != row:
        raise ValueError(f"Conflicting versions of {key}")
    kept[key] = row

assert len(kept) == 3
assert kept["A", "1"]["sku"] == "007"
print(sum(int(row["qty"]) for row in kept.values()))
