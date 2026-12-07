# How many private routing bits does one block need?

Bob can publish a menu of permutations before the experiment and privately draw one index after the endpoint records are sealed. A common schedule can know every route on the menu. How many choices protect the [two-correlator test](model.md) against that schedule?

Fix an additive margin $`0\lt t\le 1/64`$ and a false-rejection level $`0<\delta\le 1/4`$. Reject the classical model on a single block when

```math
S_t=\sqrt{(|I_0|-t)_+}+\sqrt{(|I_1|-t)_+}>1.
```

Let $`K_*(N,t,\delta)`$ be the least number of distinct permutations with positive probability in a public route distribution that keeps the rejection probability at most $`\delta`$ for every allowed classical device. The draw is independent of both fresh setting tapes and the preloaded records. Every pair is scored.

**Private routing cost.** For all sufficiently large $`N`$ at fixed $`t,\delta`$, there are absolute constants such that

```math
\frac{1}{768\,\delta t^2}\ \le\ K_*(N,t,\delta)\ \le\ \frac{32}{\delta t^2}.
```

Thus the minimum fixed-length fair-bit budget is $`\log_2(1/\delta)+2\log_2(1/t)+O(1)`$ per block. The upper bound chooses a uniform index from a power-of-two menu. The lower bound allows arbitrary weights. This counts the fresh private index drawn **after** a public table has been fixed. Each block also uses $`2N`$ fresh endpoint setting bits, $`2N`$ stored central qubits and $`N`$ central measurements. The table may depend on $`N,t,\delta`$. Writing its permutations literally uses up to $`KN\lceil\log_2 N\rceil`$ public bits. The construction charges neither a wiring-depth budget nor a time limit for finding and verifying the table. A fixed pairwise switch layout has its own [depth law](switching-depth.md).

## One menu for all classical response tapes

Fix the shared record and both endpoint setting tapes. Their two type-zero sets $`L,R`$ are now fixed, since the endpoints cannot see the route. Write $`a=|L|/N`$, $`c=|R|/N`$. For each route define $`D_0,D_1`$ as the fractions of pairs of types zero–zero and one–one, respectively. Both excesses coincide:

```math
D_0-ac=D_1-(1-a)(1-c).
```

Under a uniform permutation, sampling without replacement gives $`\Pr[D_0-ac>t/2]\le p=\exp(-Nt^2/2)`$. Draw $`K`$ independent uniform permutations **when designing the table**, where $`K`$ is the smallest power of two at least $`16/(\delta t^2)`$. Put $`q=\lceil\delta K/2\rceil`$. For this cut, the chance that at least $`q`$ table positions are bad is at most $`\binom Kq p^q\le(eKp/q)^q`$. There are $`4^N`$ ordered cuts. If

```math
Nt^2\ge 32\log(16/\delta),
```

then $`eKp/q\le e^{-Nt^2/4}`$ and $`q\ge 8/t^2`$. The chance of a table failing any cut is at most $`\exp[N(\log 4-2)]<1`$. Hence a deterministic table exists in which every cut has fewer than $`q`$ bad positions. One finite procedure enumerates tables and checks all cuts. Repeated entries can be implemented by different labels for the same physical permutation.

Fix such a table before the devices play. A uniform private index now fails the cut bound with probability less than $`\delta/2`$, even conditional on the realized type tapes. Separately, the [two setting martingales](finite-sample.md#averaging-fresh-settings-in-the-two-time-orders) give $`|I_s|\le D_s+t/2`$ for both correlators except with probability $`8e^{-Nt^2/32}\le\delta/2`$. The setting proof fixes the route and the *opposite* wing's settings in each time order. Combining these events gives

```math
S_t\le\sqrt{ac}+\sqrt{(1-a)(1-c)}\le1.
```

Bob may use the entire route and the shared hidden state to choose his parity signs.

## One classical schedule against the heaviest routes

Take any route law with support $`K`$. Put $`k=\lfloor 1/(192t^2)\rfloor`$ and $`m=\min(k,K)`$. Select the $`m`$ most probable routes. The following preloaded response schedule uses only the public table and independent local settings during play.

1. In Alice's slots, draw independent fair type signs $`X_i\in\{-1,+1\}`$. A plus sign means type zero.
2. For Charlie slot $`j`$, collect the **distinct** Alice preimages under the selected routes. Let $`Y_j`$ be their majority sign, breaking ties with a preloaded independent fair sign.
3. A type-zero endpoint returns $`+1`$. A type-one endpoint returns $`(-1)^x`$ for its own setting $`x`$. Bob returns $`+1`$ for both parities on every pair.

For a neighborhood of size $`d\le m`$ write $`H_d`$ for the sum of its independent signs. Each preimage has the same expected correlation with its majority, and their summed product with the majority is $`|H_d|`$, including ties. Thus every selected edge has

```math
\mathbb E[X_iY_j]=\mathbb E|H_d|/d\ge 1/\sqrt{3d}\ge 8t .
```

Indeed, $`\mathbb E H_d^2=d`$ and $`\mathbb E H_d^4=3d^2-2d`$. Hölder gives $`\mathbb E H_d^2\le(\mathbb E|H_d|)^{2/3}(\mathbb E H_d^4)^{1/3}`$. Counting distinct preimages keeps this argument valid when several permutations share an edge.

Fix one selected route $`\pi`$, and write $`r=N^{-1}\sum_i X_iY_{\pi(i)}`$. The two mean signs $`\bar X,\bar Y`$ have expectation zero. Changing one Alice sign affects at most $`k`$ Charlie signs, hence at most $`k+1`$ summands in $`r`$. Changing one tie coin affects at most one summand. For each of $`r,\bar X,\bar Y`$, the sum of squared bounded-difference constants is at most $`4B/N`$ with $`B=(k+1)^2+1`$. With probability at least $`1-5e^{-Nt^2/(8B)}`$, we have $`r\ge7t`$ and $`|\bar X|,|\bar Y|\le t/2`$. The same-type fractions for this route are then

```math
D_0=\frac{1+r+\bar X+\bar Y}{4},\qquad
D_1=\frac{1+r-\bar X-\bar Y}{4},\qquad
\min(D_0,D_1)\ge\frac14+\frac{3t}{2}.
```

Conditional on the types and this route, each empirical correlator averages independent bounded contributions, with mean $`D_s`$. The permutation uses every setting once. Both empirical moments are within $`t/4`$ of their means except with probability $`4e^{-Nt^2/32}`$. Therefore the actual scored record on a selected route rejects with probability at least $`1-\eta_N`$, where

```math
\eta_N=5e^{-Nt^2/(8B)}+4e^{-Nt^2/32}.
```

Averaging over the private route, the false-rejection probability is at least $`(1-\eta_N)P_{\rm top}`$, where $`P_{\rm top}`$ is the total mass of the selected routes. The randomized preloaded record already belongs to the null, and some fixed record attains at least this average. Take $`N`$ large enough that $`\eta_N\le1/2`$. If $`K\lt k`$, all routes are selected and the test fails its confidence requirement. Otherwise $`P_{\rm top}\ge k/K`$ and soundness requires $`K\ge k/(2\delta)\ge1/(768\delta t^2)`$. For fixed $`t`$ the bound on the heaviest mass tends to $`\delta`$ as the block grows.

## Quantum signal at fixed tolerance

For independent Werner links of visibility product $`V`$ and independent complete central success probability $`p_{\rm det}`$, the two means on every route are $`p_{\rm det}V/2`$. Their empirical values concentrate as the block grows. For this fixed positive margin, rejection tends to certainty when $`p_{\rm det}V>1/2+2t`$. Taking $`t`$ smaller recovers sensitivity closer to the [intrinsic full-erasure threshold](erasure.md); it increases the required menu and buffer size. The support converse concerns this witness and its fixed correction. It leaves open the randomness required by different statistics, correlated routing across blocks, and constraints on physical wiring.

[Finite menu checks](../verification/README.md) · [Closest mixing-family and network results](../references/RELATED_WORK.md)
