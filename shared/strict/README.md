# Strict value

**What it asks.** The headline value of each company weighs three whole cases. In the bull case everything goes right at once, and in the bear case everything goes wrong. The strict figure asks what the company is worth if inputs that nothing ties together are drawn apart, each with the same case odds. Good and bad luck then partly cancel, and very high values become rarer.

The headline stays the published value. Any stock on Watch, or closer to buying, also shows the strict figure beside it.

## What is tied, and why

Inputs on one line always come from the same case. Separate lines are drawn apart.

| Company | Tied together | Why |
|---|---|---|
| CAI | Test volumes, unit costs, pharma income, cost of the data theft | Cost per test falls with volume. The theft can cost both money and customers |
| | Prices from insurers | Set by Medicare's formula and by insurers |
| | New tests: relapse and screening | They need their own trials and coverage |
| LPTH | Camera, glass and defence programmes, with their costs | Same plants, same glass, same defence buyers |
| | Drone lenses | Another market and customer |
| | Lockheed missile | One Army decision |
| EOS | Kuwait, MARSS, damages | MARSS delivers Kuwait. Other countries wait to see if it works |
| | Weapon stations | German, Australian and Gulf vehicle orders |
| | Lasers | Dutch follow-on order and the UAE venture |
| ASTS | Satellites, launches, build cost, grant | More launches bring cost down |
| | Phone use and pay per user | One rival, SpaceX, affects both |
| | Government work | Another buyer |
| BEAM | BEAM-302, four draws: price; approval odds, date and trial cost; patient pool; rivals | A trial result does not set the price, the number of patients or what rivals do |
| | Risto-cel, three draws: market, price, approval | As above |
| | The two small drugs, one draw | Little value |
| CRSP | Casgevy uptake and spending | Clinics and spending grow together |
| | Each drug family (liver editing, zugo-cel, CTX611): odds, dates and uptake | The same technology carries them, and a better result sells better |
| | Eight price draws: Casgevy (with its cost of goods) and each programme | Insurers decide each one alone |

Some inputs are not drawn, because they follow from the rest:

- CAI, LPTH, EOS and ASTS: overhead, working capital and sale multiples follow the sales of the mix. Long-run margin follows its last-year margin.
- ASTS: loans and share sales come from the case nearest in year-five sales. No mix is worth less than the bear case, which is a rescue bid.
- BEAM: company costs follow the case. CRSP: they follow liver editing.

## How to run

```
python3 shared/strict/strict.py [CAI LPTH EOS ASTS]
python3 shared/strict/beam.py
python3 shared/strict/crsp.py
```

Each takes under 20 seconds and writes `companies/T/strict.json`, in the company's own currency (EOS: Australian dollars). Add `--tests` to try other ties. That writes nothing. Run a script again after its company is rebuilt.

Inputs come from each `model.py`, and `evaluator.py` works out the workbook's own formulas. `beam.py` and `crsp.py` hold a faster second version of the drug formulas.

**Checks.** Every run first reproduces the published bear, base and bull values and both buying ranges. `beam.py` and `crsp.py` also compare 3,000 random mixes with the workbook formulas. On any mismatch the script stops with an error and writes nothing.

**Buying ranges** use the rule in `shared/MODEL_GUIDE.md`, "Two prices". The year-five price is weighted over the mixes too (for BEAM and CRSP, over the 3,000 random mixes). ASTS sells shares as its price falls, so its published range is lower than the engine's. The strict range is scaled by the same two ratios, low and high. The share-sale loop itself is not rerun.

## Weak spots

- **The true odds probably sit between the two figures.** Good managers, easy money or a weak economy move many inputs together, and the strict figure ignores that. The headline ties everything, which is too much.
- What is tied is my judgment, not a measurement. It can decide the signal: on 24 December 2026, tying CAI's prices to its volumes gave Watch, not Avoid.
- One outside check, CAI only: 9 of 119 similar firms (8%) grew as fast as the bull case. The headline assumes 20%, the strict version about 3%.
- Each input still has only three levels, with the odds of the whole cases. Those odds were chosen for whole cases, not for single inputs.
- Costs and multiples in a mix lie on a line between the three cases. No one has studied each mix as a plan of its own.
- BEAM and CRSP keep company costs tied to a case, so some mixes pair a large budget with weak drugs.
- Strict is not a floor. It is an average, and the bear case is still far lower.
