# How much of the matching must leak?

[Experiment](model.md) · [Erased data law](erasure.md) · [Private routing menus](routing-randomness.md)

A fixed pair of binary lists rarely agrees unusually well after a uniform shuffle. A controller with partial information about the shuffle can choose better lists. How much information buys a complete classical imitation?

## The resource and the answer

Keep the [timing and isolation rules](model.md) with one explicit relaxation. The uniform permutation $`\Pi`$ may be correlated with the joint preloaded record $`\Lambda`$. Include all common and local randomness in this record, adding independent seeds for fresh coins. The two setting tapes are independent fair bits independent of $`(\Pi,\Lambda)`$. Endpoints use only their records and local histories. Bob may use the matching and record but sees neither tape nor endpoint results.

Require the quantum [full data law](erasure.md) conditional on every permutation and settings string, including failures and independence across matched pairs. Put $`w=pV`$, $`u=\max(1/2,w)`$ and let $`h_2`$ be binary entropy in bits. For blocks of length $`N`$,

```math
 \lim_{N\to\infty}\frac1N
 \inf_{\rm exact} I(\Pi;\Lambda)=1-h_2(u).
```

The same lower bound holds for vanishing total variation of the entire joint experiment including permutation and settings. With independent shared randomness and a fixed-length message about the route sent to the devices before settings, the infimum asymptotic bits per pair for **vanishing error** is also this number. This last claim allows an arbitrarily small rate overhead. Exact fixed-length compression is a separate question.

The resource concerns the **joint** record. Each list alone in the construction is independent of the matching. A [public menu](routing-randomness.md) instead changes the law of the matching while keeping its index secret.

## Exact construction

Conditioned on the permutation, sample independent pairs of types $`(U_i,T_{\pi(i)})`$. The first type is a fair bit, and the second copies it with probability $`u`$ and flips it otherwise. Load both lists in local order. Supply independent fair signs $`\alpha_i,\gamma_j`$. At matched positions suppress indices and set $`A=\alpha(-1)^{Ux}`$, $`C=\gamma(-1)^{Tz}`$. Bob also has these lists and signs.

1. Whenever $`U=T=s`$, declare an informative success with conditional probability $`w/u`$. Report $`B_s=\alpha\gamma`$ and one independent fair parity for the other bit.
2. On the remaining mass, declare an ordinary success with probability $`(p-w)/(1-w)`$ and report two independent fair signs. Otherwise report failure. Skip this step when $`w=1`$.

Informative successes of each type have mass $`w/2`$. Their parity constraint multiplies the uniform sign table by $`1+ac(-1)^{s(x+z)}b_s`$. Ordinary successes add the flat mass $`p-w`$, and failures leave uniform endpoints. These are exactly the [required tables](erasure.md), independently for each pair. The additional coins and signs cost no information. By the entropy chain rule,

```math
 I(\Pi;U^N,T^N)=H(T^N\mid U^N)-Nh_2(u)\le N[1-h_2(u)].
```

Even for perfect swapping one bit per pair suffices, though the full route takes about $`\log_2 N`$ bits per pair to specify.

## Why both types have to align

It suffices to treat $`w\gt1/2`$. At each realized local history an endpoint response to its next bit is either constant (type zero) or changes sign (type one). Let $`Q`$ be the empirical two-by-two table of these realized types paired by $`\Pi`$. The setting tapes are still fresh conditional on $`\Pi,\Lambda`$. The [two setting martingales](finite-sample.md) therefore still give $`I_s\le Q_{ss}+2t`$ simultaneously except with probability at most $`8e^{-Nt^2/2}`$. This step only uses the setting part of that proof. It would be circular to use private permutation concentration here.

The target law gives both $`I_s\ge w/2-t`$ with probability tending to one for $`t=N^{-1/4}`$. The same holds under vanishing total variation. Hence the event $`E`$ that both diagonal cells exceed or equal $`q=w/2-3t`$ has probability tending to one.

## Price of this alignment

For comparison decouple the matching from the entire record, preserving the marginals and the independent settings. Conditional on the record and tapes, both lists are now fixed and the matching is uniform. If the row-zero and column-zero fractions are $`r,l`$, a particular table with entries $`(a,b;c,d)`$ in row order has probability

```math
 \frac{\binom{Nr}{Na}\binom{N(1-r)}{Nc}}{\binom{N}{Nl}}
 \le (N+1)2^{-N I_Q},
```

where $`I_Q`$ is the mutual information of a single draw from that table. Use the binary entropy bounds on binomial coefficients, with a factor $`N+1`$ in the denominator estimate. They follow by evaluating the binomial distribution at its mode with parameter equal to the empirical fraction.

For $`q\gt1/4`$ and $`a,d\ge q`$ one has $`ad\gt bc`$. With $`a,d`$ fixed the derivative of $`I_Q`$ in $`b`$, reducing $`c`$ accordingly, is

```math
 \log_2\frac{b(a+c)(d+c)}{c(a+b)(d+b)} .
```

Its sign is that of $`(b-c)(ad-bc)`$, giving the minimum at $`b=c`$. Along this symmetric slice the derivative in $`a`$ with $`d`$ fixed is $`\log_2[a(d+b)/(b(a+b))]\gt0`$. The other diagonal behaves identically. Boundaries follow by continuity. Thus both diagonals minimize at $`q`$ and $`I_Q\ge 1-h_2(2q)`$. Accounting for at most $`(N+1)^4`$ possible tables gives a decoupled probability of $`E`$ at most $`(N+1)^5 2^{-N[1-h_2(2q)]}`$.

The relative entropy of the actual law of matching, record and tapes against the decoupled one is exactly $`I(\Pi;\Lambda)`$. Observing just $`E`$ lower bounds it by

```math
 \Pr(E)\{N[1-h_2(2q)]-5\log_2(N+1)\}-1,
```

using the binary entropy bound of one bit. Divide by $`N`$ and pass to the limit. This step prices even rare, highly informative leaks and allows both endpoints to adapt to their own past.

## A hard budget of communicated bits

For independent shared randomness $`R`$ and a message $`L`$ with at most $`2^B`$ values, $`I(\Pi;R,L)\le B`$. This proves the lower bound for a hard cap. For achievability write $`D=1-h_2(u)`$, fix $`\eta\gt0`$ and use shared randomness to propose independent pairs of independent fair lists. Under the desired law at a fixed permutation, the likelihood ratio to the proposal is

```math
 W=(2u)^K[2(1-u)]^{N-K},
```

where $`K`$ counts matched agreements, with zeroth powers equal to one. The per-pair log likelihood converges in probability under the target to $`D`$ by the law of large numbers, including the deterministic agreement endpoint on its support.

Discard proposals with $`W\gt 2^{N(D+\eta)}`$ and otherwise accept with probability $`W/2^{N(D+\eta)}`$. The controller sends the index of the first accepted proposal among $`\lceil2^{N(D+2\eta)}\rceil`$, reserving an extra symbol for failure. Each proposal succeeds with probability $`(1-o(1))2^{-N(D+\eta)}`$, so failure vanishes. On success the selected lists have the target law conditioned on the retained set. Its missing probability vanishes uniformly in the matching. Completing the exact simulator cannot increase total variation, even with fixed settings. The message uses at most $`N(D+2\eta)+O(1)`$ bits. Let $`\eta`$ decrease to zero.

At $`w\le1/2`$ the exact strategy needs no message. At $`w=1`$ the controller can simply send a permuted copy of a shared fair list. The intermediate construction can require exponentially many trials. The rate measures information, with no efficiency claim.
