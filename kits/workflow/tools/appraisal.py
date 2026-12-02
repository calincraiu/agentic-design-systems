# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""A tool: turns a tower's floor area into the developer's money. Built from tools/appraisal.md."""
import argparse

parser = argparse.ArgumentParser(description="Does a tower make money? The developer's numbers, from its floor area.")
parser.add_argument("--gfa", type=float, required=True, help="Gross floor area, in m2 (more than 0, up to 200000).")
parser.add_argument("--efficiency", type=float, default=0.8, help="Share of floor area that can be sold (0.5 to 0.95, default 0.8).")
parser.add_argument("--unit-size", type=float, default=80, help="Average flat, in m2 (30 to 200, default 80).")
parser.add_argument("--build-cost", type=float, default=6500, help="Building cost, $ per m2 of floor area (1000 to 20000, default 6500).")
parser.add_argument("--sale-price", type=float, default=17000, help="Sale price, $ per m2 sellable (1000 to 50000, default 17000).")
parser.add_argument("--land-cost", type=float, default=45_000_000, help="What the plot cost, in $ (0 to 1000000000, default 45000000).")
args = parser.parse_args()

if not 0 < args.gfa <= 200_000:
    parser.error("floor area must be more than 0 and at most 200000 m2")
if not 0.5 <= args.efficiency <= 0.95:
    parser.error("efficiency must be between 0.5 and 0.95")
if not 30 <= args.unit_size <= 200:
    parser.error("unit size must be between 30 and 200 m2")
if not 1000 <= args.build_cost <= 20_000:
    parser.error("build cost must be between 1000 and 20000 $ per m2")
if not 1000 <= args.sale_price <= 50_000:
    parser.error("sale price must be between 1000 and 50000 $ per m2")
if not 0 <= args.land_cost <= 1_000_000_000:
    parser.error("land cost must be between 0 and 1000000000 $")

sellable = args.gfa * args.efficiency
flats = int(sellable // args.unit_size)
build = args.gfa * args.build_cost
value = sellable * args.sale_price
profit = value - build - args.land_cost
on_cost = profit / (build + args.land_cost) * 100

print(f"Sellable area: {sellable:.0f} m2")
print(f"Flats: {flats}")
print(f"Build cost: ${build / 1e6:.1f}m")
print(f"Sales value: ${value / 1e6:.1f}m")
print(f"Land: ${args.land_cost / 1e6:.1f}m")
print(f"Profit: ${profit / 1e6:.1f}m")
print(f"Profit on cost: {on_cost:.1f} %")
