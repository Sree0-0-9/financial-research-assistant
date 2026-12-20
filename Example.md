# Research note | Revenue growth and margin

**Source:** [Fictional financial statements](facts.csv), FY2025 and FY2026. Figures in NZD thousands. This is a local calculation, not the output of a live Claude model.

| Issuer | Revenue | Direct costs | Gross profit | Gross margin | Evidence |
| --- | ---: | ---: | ---: | ---: | --- |
| Koru Parcel 2025 | 12,000 | 8,400 | 3,600 | 30.0% | K01, K02 |
| Koru Parcel 2026 | 13,800 | 10,350 | 3,450 | 25.0% | K03, K04 |
| Tide Timber 2025 | 9,500 | 7,030 | 2,470 | 26.0% | T01, T02 |
| Tide Timber 2026 | 9,800 | 6,958 | 2,842 | 29.0% | T03, T04 |

Koru generated an additional NZ$1.8m in sales but incurred NZ$1.95m more direct costs. Tide's sales rose NZ$300k and its costs fell NZ$72k. Ask for a volume and unit cost breakdown before attributing either result to pricing.

**Reproduce:** run `python research.py "Compare revenue, cost, gross profit and gross margin"`. This exercise compares two periods only.
