Sweden's birth rate fell to 9 per 1,000 people in 2025, the lowest in 277 years of records and about a quarter of its level in the 1750s. Sweden has counted its people every year since 1749, one of the longest unbroken population records in the world, and this dataset gives that record from 1749 to 2025: population, births, deaths, immigration, emigration, new citizens, marriages and divorces, with rates per 1,000 people and figures for men and women.

## What stands out

- **The 1773 famine killed twice as many as were born**: 105,000 deaths against 51,000 births, a death rate of 52 per 1,000, the worst year on record.
- **About 1.4 million Swedes emigrated between 1851 and 1930**, most of them to America, when the country had 3 to 6 million people. In 1887 alone, 51,000 left.
- **Immigration peaked in 2016** at 163,000, during the refugee arrivals from Syria and elsewhere; in 2025 it was 89,000.

## Data

- `data/population.csv`: one row per year, 1749 to 2025: end-of-year population; births, deaths, immigrations, emigrations, new citizens, marriages and divorces; births minus deaths; and rates per 1,000 people.
- `data/population-by-sex.csv`: population, births, deaths, immigrations and emigrations for men, women and the total.

Migration is recorded from 1851 (emigration) and 1875 (immigration), divorces from 1831 and new citizens from 1900; earlier years are blank. Rates per 1,000 people are our own calculation, using the average of the population at the start and end of each year. From 2025 Statistics Sweden adds a small random adjustment to every figure to protect privacy, so totals can differ slightly from the sum of men and women.

## Source and licence

Statistics Sweden (SCB), [Population and population changes in Sweden by sex, 1749-2025](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/) (table BE0101G/BefUtvKon1749), through its [open data API](https://www.scb.se/en/services/open-data-api/) (table updated 24 February 2026, retrieved 20 December 2026). Statistics Sweden publishes its open data under CC0: free to use, share and adapt. Please credit Statistics Sweden.

## Upkeep

Updated annually. Statistics Sweden adds each year's figures in February; a GitHub Actions job checks monthly, rebuilds the files with `python3 scripts/build.py`, runs a data check (no empty, much smaller or reshaped files, no lost years) and commits to the main branch if it passes. The figures quoted above are from the data published in February 2026.
