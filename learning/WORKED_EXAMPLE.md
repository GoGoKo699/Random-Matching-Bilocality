# Worked example with four buffered pairs

## A synchronized schedule

Let Alice and Charlie each have four slots. On both wings use response type $`0`$ in slots 1 and 2 and type $`1`$ in slots 3 and 4. For this illustration each endpoint outputs $`(-1)^{s x}`$ for its own local type $`s`$ and input $`x`$. Bob reports two positive signs for every pair. The settings are fresh and fair.

The expected contribution to $`I_0`$ is one when both types are zero and otherwise zero. Likewise the contribution to $`I_1`$ is one when both types are one and otherwise zero. This follows by averaging the two setting signs in the [block score](../science/model.md). In this example, $`S_{\rm means}`$ denotes the score built from the two conditional means. A raw score computed from one draw of the settings can differ.

| Pairing $`(\pi(1),\ldots,\pi(4))`$ | Both type 0 | Both type 1 | $`(\mathbb E[I_0\mid\pi],\mathbb E[I_1\mid\pi])`$ | $`S_{\rm means}`$ |
| --- | ---: | ---: | --- | --- |
| $`(1,2,3,4)`$ | 2 | 2 | $`(1/2,1/2)`$ | $`\sqrt2`$ |
| $`(1,3,2,4)`$ | 1 | 1 | $`(1/4,1/4)`$ | $`1`$ |
| $`(3,4,1,2)`$ | 0 | 0 | $`(0,0)`$ | $`0`$ |

The first row shows the nonlinear score effect. The [full synchronized construction](../science/model.md#fixed-pairing-can-reproduce-the-ideal-distribution) adds random endpoint signs and a second random parity to reproduce the ideal pooled conditional probability table.

## A private uniform matching

The image of left slots 1 and 2 is a uniformly chosen two-element subset of the right slots. Its overlap $`K`$ with right slots 1 and 2 has probabilities

```math
\Pr(K=0)=\tfrac16,\qquad \Pr(K=1)=\tfrac46,\qquad \Pr(K=2)=\tfrac16.
```

The number of pairs of type 1 on both ends is also $`K`$. The expected fraction for either matched class is $`\mathbb E[K]/4=1/4`$, the product of two marginal fractions of $`1/2`$. A block of four still has probability $`1/6`$ of perfect class alignment, even before considering setting fluctuations. For example, if all eight settings happen to be zero, all signed products in this model are positive and the raw empirical score is $`2`$. The [finite-block correction](../science/finite-sample.md) handles random variation from both the matching and the settings.

## Apply the test to a larger all-trial record

Take $`N=100\,000`$ scheduled matched pairs, false-rejection level $`\delta=0.01`$, and uniform private matching. The uniform-matching correction is

```math
E_N=3\sqrt{2\log(10/\delta)/N}\simeq 0.035262.
```

Suppose Bob reports a central failure in a fraction of the pairs. Both signed products for each failed pair are zero, and the denominator is still $`N`$. If the **observed** all-trial means are $`I_0=0.297`$ and $`I_1=0.303`$, the corrected score is

```math
S_{\rm corrected}
=\sqrt{(0.297-E_N)_+}+\sqrt{(0.303-E_N)_+}
\simeq 1.029>1.
```

This record would reject the stated classical null at the chosen level. A Werner-link visibility product $`V=0.75`$ and independent central success probability $`p=0.80`$ give the quantum expectation $`pV/2=0.30`$ for each moment. That calculation explains the illustrative observed values without assigning them to every experimental block. With $`V=0.60`$ at the same acceptance probability, the benchmark gives $`pV=0.48`$, and the [erasure converse](../science/erasure.md) permits an exact classical reproduction at these settings.

## What a single fixed layer can still align

Take twelve slots and one layer of fixed two-input switches on adjacent pairs. Assign type zero to Alice's slots 1 and 3 and Charlie's slots 1 through 4. Every switch pattern sends both of Alice's type-zero slots to Charlie's type-zero slots. All eight of Charlie's remaining slots must be paired with Alice's type-one slots. The cut fractions are therefore $`1/6`$ and $`2/3`$ for every realization, giving a score built from the means of $`\sqrt{1/6}+\sqrt{2/3}=\sqrt{3/2}`$. The [reachability converse](../science/switching-depth.md#reachability-forces-logarithmic-depth) generalizes this construction to multiple prewired layers.

## Choosing from a biased public menu

Keep the same two type-zero slots and two type-one slots on each side. Give the center the three routes in this table. The margin is one sixteenth. The last column counts rejection of the *observed* corrected score after enumerating all 256 settings of the eight fair bits.

| Route in slot order | Private probability | Expected moments | Rejecting setting tapes |
| --- | ---: | --- | ---: |
| (1,2,3,4) | 1/2 | (1/2, 1/2) | 144 |
| (2,1,3,4) | 1/3 | (1/2, 1/2) | 144 |
| (3,4,1,2) | 1/6 | (0, 0) | 100 |

The first two routes preserve both type classes, even though they pair different physical slots. The one-block false-rejection probability for this schedule is 205/384. Repeating the four-slot pattern in disjoint groups while keeping one private route index for the whole block makes each observed moment approach its conditional mean. The rejection probability then tends to 5/6, the combined weight of the first two routes. The [menu converse](../science/routing-randomness.md#one-classical-schedule-against-the-heaviest-routes) constructs a schedule for any menu. [Exact setting enumeration](../verification/verify_routing_menu.py)
