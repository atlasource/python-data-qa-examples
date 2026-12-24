# When saving 14 hours a month still loses money
# Cuándo ahorrar 14 horas al mes sigue costando dinero
from decimal import Decimal as D

hours = D(12 - 3) * 120 * D("0.8") / 60
assert hours == D("14.4")
for share in [D("1"), D("0.1")]:
    monthly = hours * 20 * share - 40
    year_one = monthly * 12 - 400
    print(f"{monthly:.2f} | {year_one:.2f}")
