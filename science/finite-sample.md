# Finite-sample bound with local memory

Under the [matching model](model.md), choose a uniform permutation of the $`N`$ right slots. For any $`0<\delta<1`$, put

```math
t=\sqrt{\frac{2\log(10/\delta)}{N}},\qquad E_N=3t.
```

```math
S_{\rm corrected}=\sqrt{(|I_0|-E_N)_+}+\sqrt{(|I_1|-E_N)_+},\qquad (u)_+=\max(u,0).
```

Reject the stated classical null when $`S_{\rm corrected}>1`$. The false-rejection probability is at most $`\delta`$, uniformly over the two emission histories and all allowed endpoint and central memory. All pairs enter the score. Larger samples reduce the correction without assuming stationarity or independence within either source stream.

## Averaging fresh settings in the two time orders

Fix $`s\in\{0,1\}`$ and let $`R_i=(-1)^{sx_i}A_i`$ and $`T_j=(-1)^{sz_j}C_j`$. Given $`\lambda`$ and the respective local past, their conditional means are

```math
a_i^{(s)}=\frac{A_i(0)+(-1)^s A_i(1)}2,\qquad
c_j^{(s)}=\frac{C_j(0)+(-1)^s C_j(1)}2.
```

Write $`M_s=N^{-1}\sum_i a_i^{(s)} B_{i,s} c_{\pi(i)}^{(s)}`$ for the random sum of conditional-mean products. With $`j=\pi(i)`$ in each summand, the difference decomposes exactly as

```math
N(I_s-M_s)=\sum_i (R_i-a_i^{(s)})B_{i,s} T_j
+\sum_i a_i^{(s)}B_{i,s}(T_j-c_j^{(s)}).
```

For the first sum, condition on $`\lambda,\pi`$ and the full Charlie setting tape. The weight $`B_{i,s}T_j`$ is now fixed. Revealing the Alice settings in increasing $`i`$ makes each term a martingale difference. Its conditional support has length at most $`2`$, since $`R_i`$ is a sign and $`|B_{i,s}T_j|\leq 1`$. For the second sum, condition instead on $`\lambda,\pi`$ and the full Alice setting tape. Now $`a_i^{(s)}B_{i,s}`$ is fixed, and revealing Charlie's settings in increasing $`j`$ gives the same bound. In particular, Charlie's terms are considered in Charlie's input order, regardless of the order in which the permutation appears in the sum.

For either sum divided by $`N`$, the conditional Hoeffding bound gives a two-sided tail at most $`2e^{-Nt^2/2}`$ beyond $`t`$. These bounds are uniform in the records conditioned on and therefore hold unconditionally. A union bound across both terms and both correlators gives $`|I_s-M_s|\leq 2t`$ for both $`s`$ except with probability at most $`8 e^{-Nt^2/2}`$.

## Averaging the realized response classes over the matching

At each slot exactly one of the two conditional means has unit magnitude and the other is zero. Let $`L`$ and $`R`$ be the sets of left and right slots of type $`0`$, respectively, and set $`u=|L|/N`$, $`v=|R|/N`$. Regardless of the values of $`B_{i,s}`$,

```math
|M_0|\leq \frac{|L\cap\pi^{-1}(R)|}{N},\qquad
|M_1|\leq \frac{|L^c\cap\pi^{-1}(R^c)|}{N}.
```

Condition on $`\lambda`$ and both endpoint setting tapes. The two sets are now fixed because neither can depend on the realized pairing. Under uniform pairing, the first intersection is hypergeometric with mean $`Nuv`$. Its normalized upper tail beyond $`uv+t`$ is at most $`e^{-2Nt^2}`$ by the bounded sampling-without-replacement inequality. For example, the intersection counts successes in $`|L|`$ draws without replacement from a binary population, so the exponent before weakening is $`-2N^2t^2/|L|`$ when $`|L|>0`$. Empty sets have zero fluctuation. The complementary intersection's deviation from $`(1-u)(1-v)`$ is exactly the same as the first deviation from $`uv`$, by inclusion and exclusion. Both bounds therefore hold simultaneously except with probability at most $`e^{-2Nt^2}`$.

Combining the two events gives $`|I_0|\leq uv+3t`$ and $`|I_1|\leq(1-u)(1-v)+3t`$, except with probability at most $`8e^{-Nt^2/2}+e^{-2Nt^2}\leq\delta`$. Cauchy–Schwarz gives $`\sqrt{uv}+\sqrt{(1-u)(1-v)}\leq1`$, proving the test. The independent Werner benchmark has $`I_s\to V/2`$ in probability for each $`s`$, so it passes with probability tending to one for fixed $`V>1/2`$ and fixed $`\delta`$.

The per-wing martingales handle the setting draws and the matching bound handles the response-class alignment. Earlier finite-data approaches treated memory for linear Bell statistics or network fidelity witnesses. Plávala uses independently chosen local copy selectors and a route-conditioned linear program for an input-free triangle network and leaves finite statistics and memory across rounds open. [Barrett et al. (2002)](https://doi.org/10.1103/PhysRevA.66.042111) · [Agresti et al. (2021)](https://doi.org/10.1103/PRXQuantum.2.020346) · [Plávala (2026)](https://arxiv.org/abs/2611.20866)
