# Does the result depend on station order?

Each detector faced the same 200 shuffled layouts per setting. Positive values are simulated joint-fault seconds saved by TabPFN. Percentiles describe layout sensitivity on fixed recordings. They are not confidence intervals for real factories.

| Scenario | Carts | Wins / 200 | Mean saved (s) | 5th pct | 95th pct |
|---|---|---|---|---|---|
| drift | 1 | 172 | 8.7 | -2.9 | 20.1 |
| drift | 2 | 197 | 19.7 | 4.0 | 34.3 |
| drift | 4 | 200 | 36.7 | 18.5 | 54.2 |
| drift | 8 | 200 | 46.4 | 38.5 | 53.1 |
| mixed | 1 | 100 | -0.2 | -5.5 | 4.7 |
| mixed | 2 | 108 | -0.4 | -12.8 | 9.0 |
| mixed | 4 | 128 | 2.8 | -15.9 | 20.4 |
| mixed | 8 | 167 | 8.9 | -8.4 | 23.0 |

[Try the interactive demo](https://himanshu748.github.io/tabpfn-workshop/crew/) · [Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)
