"""Check the two published generation denominators in Hamdy (2026), page 3."""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP, localcontext
import json
from pathlib import Path

SOURCE = Path(__file__).with_name("generation.csv")
STEP = Decimal("0.01")


def compare(kwh=500_000):
    """Use the two published factors rounded to 0.01 g CO2e/kWh."""
    if type(kwh) is not int or not 1 <= kwh <= 1_000_000_000:
        raise ValueError("Enter a whole number from 1 to 1,000,000,000 kWh.")
    with SOURCE.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    if [x["boundary"] for x in rows] != ["all_generation", "thermal_only"]:
        raise ValueError("Expected one row for each generation boundary.")
    if len({(r["fiscal_year"], r["thermal_plant_scope1_tco2e"]) for r in rows}) != 1:
        raise ValueError("Both rows must use the same year and emissions total.")
    result = {"fiscal_year": rows[0]["fiscal_year"], "kwh": kwh}
    quantities = []
    with localcontext() as ctx:
        ctx.prec = 32
        ctx.rounding = ROUND_HALF_UP
        for row in rows:
            total = Decimal(row["thermal_plant_scope1_tco2e"])
            gwh = Decimal(row["generation_gwh"])
            if not (gwh.is_finite() and gwh > 0 and total.is_finite() and total > 0):
                raise ValueError("Source figures must be finite and positive.")
            # One tonne per GWh equals one gram per kWh.
            factor = (total / gwh).quantize(STEP)
            tonnes = factor * kwh / 1_000_000
            quantities.append(tonnes)
            result[row["boundary"]] = {"g_co2e_per_kwh": str(factor),
                                      "t_co2e": str(tonnes.quantize(STEP))}
        # Subtract before rounding the displayed tonne figures.
        result["difference_t_co2e"] = str((quantities[1] - quantities[0]).quantize(STEP))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("kwh", type=int, nargs="?", default=500_000, help="whole kWh")
    try:
        print(json.dumps(compare(p.parse_args().kwh), indent=2))
    except ValueError as exc:
        p.error(str(exc))
