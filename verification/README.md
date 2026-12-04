# Exact verification

Run both checks from the repository root with Python 3.10 or later. The scripts use only the standard library and exact integer and rational arithmetic.

```bash
python3 -B verification/run_all.py
```

The runner compares the computed results with the committed [reference outputs](expected/). A failed assertion, a missing reference, a changed result, or optimized Python mode makes the command exit with an error. The default run leaves the references untouched. After a reviewed change to a calculation, regenerate its reference output with `python3 -B verification/run_all.py --record` and inspect the diff.

| Check | Finite evidence | Proof |
| --- | --- | --- |
| [Bell measurement and classical models](verify_distribution.py) | Computes 1,600 quantum probabilities from the two link contractions and checks both witness moments. Compares all 64 signed probability cells of the synchronized classical model with the ideal benchmark. Checks 4,080 cells in 51 erasure cases, including four points on the threshold. | [Model](../science/model.md), [erasure](../science/erasure.md) |
| [Matching and switching](verify_switching.py) | Checks the hypergeometric law and complementary cut identity over all 120 matchings for 16 cut pairs. Enumerates 4,096 patterns of an eight-slot coordinate switch network and checks all 49,152 single-switch transpositions. Checks the support obstruction on 97 routes across four depths. | [Finite sample](../science/finite-sample.md), [switching depth](../science/switching-depth.md) |

The [finite-sample proof](../science/finite-sample.md) covers arbitrary block sizes and permitted local memory. The [depth proof](../science/switching-depth.md) establishes the expander construction and the general support obstruction. The calculations here test finite identities in those arguments. They supply no empirical loss or performance data.
