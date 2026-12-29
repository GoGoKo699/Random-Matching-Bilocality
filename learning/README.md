# Learning route for private matching

An entanglement-swapping experiment combines two sources at a center station. Its usual bilocal witness uses a product law for the hidden source variables. This project asks what the same pair of correlators can establish when the sources may share a clock, a history, or another preloaded record. Its protocol keeps the full block of pair measurements and privately chooses which stored arms to measure together.

## Educational anchor

Armin Tavakoli, Alejandro Pozas-Kerstjens, Ming-Xing Luo and Marc-Olivier Renou, *Bell nonlocality in networks*, **Reports on Progress in Physics 85**, 056001 (2022). The section labels below follow the [open arXiv v3, revised 5 April 2022](https://arxiv.org/html/2104.10700v3), which matches the [published review](https://doi.org/10.1088/1361-6633/ac41bb).

| Read | Bring to this project |
| --- | --- |
| [§I.2, Networks beyond the standard Bell scenario](https://arxiv.org/html/2104.10700v3#S1.SS2) | Separate the observable network topology from the independent hidden variables conventionally assigned to its sources. Use [M01–M05](MILESTONES.md#m01-two-sources-and-three-stations). |
| [§II.2.1, Nonlocality and the Bell state measurement](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1), equations (9)–(13) | Follow the two linear correlators, the source factorization used in the square-root bound, and the quantum benchmark from a complete Bell-state measurement. Use [M06–M08](MILESTONES.md#m06-two-correlators-and-a-nonlinear-score) and [M19](MILESTONES.md#m19-quantum-visibility-after-re-pairing). |
| [§V.2, Direct tests](https://arxiv.org/html/2104.10700v3#S5.SS2) and [§VI.3, Relaxing source independence](https://arxiv.org/html/2104.10700v3#S6.SS3) | Relate measurement implementation and source assumptions to the experimental interface. Use [M10](MILESTONES.md#m10-the-operational-and-statistical-question) and [M29](MILESTONES.md#m29-the-physical-interface-and-attribution). |

## From the review to the block test

| Review convention | Project convention | Meaning |
| --- | --- | --- |
| Output bits with signs obtained by the map $`a\mapsto(-1)^a`$ | Signed records $`A_i,C_j`$ and $`B_{i,0},B_{i,1}`$ | The four Bell labels can be expressed as the joint signs of two commuting parities. The project labels $`Z\otimes Z`$ by $`s=0`$ and $`X\otimes X`$ by $`s=1`$. |
| $`I_+,I_-`$ as population combinations in equation (9) | $`I_0,I_1`$ as all-trial empirical moments | The two moments use the corresponding plain and setting-parity-weighted products. The sampled pair is $`(i,\pi(i))`$. |
| BRGP score in equation (11) | $`S=\sqrt{\lvert I_0\rvert}+\sqrt{\lvert I_1\rvert}`$ | Same square-root score, evaluated on a complete block. The test subtracts a finite-sample margin inside both square roots. |
| Source variables with a product law | An arbitrary preloaded record $`\lambda`$ and fresh setting and matching choices | State the timing restrictions before applying the classical bound. These restrictions are independent of the number of stored pairs. |

The [matching model](../science/model.md#conditions-on-the-classical-devices) gives the causal rules and the synchronized construction. The [finite-sample proof](../science/finite-sample.md) uses two conditional setting averages and overlap concentration for the realized response types. The [full-erasure account](../science/erasure.md) and [switch-depth proof](../science/switching-depth.md) supply the remaining statistical and physical resource statements. The [private-menu proof](../science/routing-randomness.md) asks how often one classical response schedule can align the two type cuts when the devices know a public list of possible routes. M17 and M29 connect this question to the population witness in review §II.2.1. The finite-block and routing steps come from the project.

Follow the [30-milestone map](MILESTONES.md) for the complete sequence. The [worked example](WORKED_EXAMPLE.md) follows four pairs through the cut calculation, then applies the same scoring rule to an erased quantum benchmark and to a biased three-route menu.

## When the route and sources are dependent

Revisit §VI.3 with a third random variable, the routing permutation. The two source records can already share a schedule. The extra question is how much that schedule tells us about the permutation. In [the leakage proof](../science/matching-information.md), the two review correlators force both diagonal fractions of the type table to be large. Hypergeometric counting converts that demand into bits. In a two-slot perfect simulation, each fair list alone hides the routing bit. Seeing both reveals it whenever the first list is nonconstant, half the time. This is the distinction behind M29 and M30.
