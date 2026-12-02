# Appraisal: does a tower make money?

## Who asks, and why
A developer deciding whether a tower is worth building. They know their own numbers (what the land cost, what building costs, what flats sell for); they want the floor area of a design turned into money, the same way for every option, so the options can be compared.

## Inputs

| Name | Unit | Allowed range | Default | Meaning |
|---|---|---|---|---|
| `--gfa` | m² | more than 0, up to 200,000 | (required) | Gross floor area: the tower tool's `gfa_m2` |
| `--efficiency` | | 0.5 to 0.95 | 0.8 | Share of the floor area that can be sold; the rest is cores, corridors and walls |
| `--unit-size` | m² | 30 to 200 | 80 | Average sellable area of one flat |
| `--build-cost` | $ per m² | 1,000 to 20,000 | 6,500 | Cost to build one square metre of floor area |
| `--sale-price` | $ per m² | 1,000 to 50,000 | 17,000 | What one square metre of sellable area sells for |
| `--land-cost` | $ | 0 to 1,000,000,000 | 45,000,000 | What the plot cost |

The defaults are the developer's own assumptions (see `clients/developer.md`), not market data. Change them when the client does.

## What it does
1. Sellable area = floor area × efficiency.
2. Flats = sellable area ÷ unit size, **rounded down** (a part flat can't be sold).
3. Build cost = floor area × build cost per m².
4. Sales value = sellable area × sale price per m².
5. Profit = sales value − build cost − land cost.
6. Profit on cost = profit ÷ (build cost + land cost) × 100.

## Output
```
Sellable area: 3840 m2
Flats: 48
Build cost: $31.2m
Sales value: $65.3m
Land: $45.0m
Profit: $-10.9m
Profit on cost: -14.3 %
```
Areas to the nearest m², money in millions of dollars to one decimal place, profit on cost to one decimal place.

## It refuses when
- The floor area is 0 or less, or more than 200,000 m².
- Any other input is outside its range.

## Test cases

| Inputs | Expected output |
|---|---|
| `--gfa 4800` (the default 12-floor tower) | 3840 m² sellable, 48 flats, build $31.2m, sales $65.3m, profit **$-10.9m**, **-14.3 %** |
| `--gfa 16000` (40 floors) | 12800 m² sellable, 160 flats, build $104.0m, sales $217.6m, profit $68.6m, **46.0 %** |
| `--gfa 20000 --efficiency 0.7` | 14000 m² sellable, 175 flats, build $130.0m, sales $238.0m, profit $63.0m, **36.0 %** |
| `--gfa 4800 --land-cost 0` | profit $34.1m, 109.2 % |
| `--gfa 5000 --efficiency 1.2` | refuses: efficiency outside 0.5 to 0.95 |

## What it can't tell you
Fees, finance, taxes, time, or how fast the flats would sell. Whether the floor area is any good to live in: a deep, dark floor counts the same as a bright one. Whether the city would allow it.
