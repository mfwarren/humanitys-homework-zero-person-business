"""Reproduce the launch example offline. Run from any directory with Python 3.10+."""
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


from decimal import Decimal

for row in rows("store.csv"):
    costs = sum(Decimal(row[k]) for k in ("refunds_usd", "variable_usd", "acquisition_usd", "model_usd"))
    labour = Decimal(row["human_minutes"]) * Decimal("0.50")
    contribution = Decimal(row["gross_usd"]) - costs - labour
    repeat = int(row["repeat_buyers"]) / int(row["customers"])
    print(f"{row['policy']} | gross USD {row['gross_usd']} | contribution USD {contribution:.2f} | repeat {repeat:.0%} | complaints {row['complaints']}")
