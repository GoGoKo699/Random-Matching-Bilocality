# Switching depth for private matching

A fixed set of prewired pairwise switch layers can bring the large-block classical score within $`\varepsilon`$ of one at depth $`O(\log(1/\varepsilon))`$. Every architecture in this class needs depth $`\Omega(\log(1/\varepsilon))`$. The upper bound uses independent fair switches and applies to an arbitrary correlated classical source schedule with local endpoint memory. The lower bound allows any joint distribution of switch settings and already holds for endpoints with fixed response tables.

## Routing model

There are $`N`$ positions on each side of Bob. A layer specifies disjoint pairs of positions before the run. Each pair either swaps its two stored systems or passes both through. Unpaired positions pass through. Routing one of Bob's two input streams this way implements a permutation $`\pi`$, where Alice slot $`i`$ is matched to Charlie slot $`\pi(i)`$. The position pairs may differ from layer to layer. A realization of the switches is private from the endpoints until they seal their records.

The endpoint settings $`x_i,z_j`$ are independent fair bits. Bob's records satisfy $`\lvert B_{i,s}\rvert\leq 1`$ for $`s\in\{0,1\}`$. They may depend on the route and the classical hidden state, with both setting tapes private from Bob. The all-trial correlators and score are

```math
I_s=\frac{1}{N}\sum_i(-1)^{s(x_i+z_{\pi(i)})}A_i B_{i,s} C_{\pi(i)},
\qquad S=\sqrt{|I_0|}+\sqrt{|I_1|}.
```

## Fair switches on an expander

Take a bounded-degree expander family with a uniform positive gap for the graph Laplacian. Color the edges with a bounded number $`r`$ of colors so each color is a matching. For instance, a greedy edge coloring uses at most $`2\Delta-1`$ colors for maximum degree $`\Delta`$. Use one color per layer, repeat the same order, and choose each switch bit independently and fairly. The construction applies at the buffer sizes of the chosen family. Families with sizes of bounded successive ratio allow the buffer to be rounded up by a constant factor. [Expander constructions](https://doi.org/10.1090/S0273-0979-06-01126-8)

Write $`P_\ell`$ for the expected permutation matrix of layer $`\ell`$ of one scan. The two coordinates on each of its pairs are averaged, so $`P_\ell`$ is an orthogonal projection. If $`L`$ is the graph Laplacian, then $`\sum_\ell(I-P_\ell)=L/2`$. There is a constant $`\kappa>0`$ for the family such that every vector $`f`$ perpendicular to the constant vector satisfies

```math
\sum_{\ell=1}^r\|(I-P_\ell)f\|_2^2\geq\kappa\|f\|_2^2.
```

To see why a complete scan mixes even when the projections do not commute, put $`f_0=f`$, $`f_\ell=P_\ell f_{\ell-1}`$, and $`E=\sum_{j=1}^r\|f_j-f_{j-1}\|_2^2`$. Projection orthogonality gives $`E=\|f\|_2^2-\|f_r\|_2^2`$. For every layer,

```math
\|(I-P_\ell)f\|_2
\leq \|f-f_{\ell-1}\|_2+\|f_\ell-f_{\ell-1}\|_2
\leq\sqrt{\ell E}.
```

Summing the squares gives $`E\geq 2\kappa\|f\|_2^2/[r(r+1)]`$. Define $`\rho=\sqrt{1-2\kappa/[r(r+1)]}<1`$. Let $`M_{ij}=\Pr(\pi(i)=j)`$, let $`J`$ have every entry equal to $`1/N`$, and put $`\sigma_d=\|M-J\|_{2\to2}`$. Independence of switch bits gives a product of the layer projections for the expected permutation matrix, with the row convention taking the transpose of the column-action product above. Constants are preserved in each layer, and each incomplete scan is a contraction. Thus after $`d`$ layers,

```math
\sigma_d\leq \rho^{\lfloor d/r\rfloor}.
```

## Cut bound and finite-block score

Condition on the preloaded classical records, including local seeds. For each wing and slot, the deterministic response table at its own realized past has one of two types. Its response is either a fixed sign, of type zero, or a sign times the setting parity, of type one. Denote by $`D_s`$ the fraction of routed pairs whose two endpoints both have type $`s`$. The type tapes can be nonstationary and correlated. When conditioning on both setting tapes and the preloaded records, the type tapes are fixed and the route still has its original private distribution.

Write $`a,c`$ for the fractions of type zero on the respective wings and $`u,v`$ for the type-zero indicator vectors. Double stochasticity of $`M`$ gives, under this conditioning,

```math
\mathbb E[D_0]=ac+\alpha,
\qquad \mathbb E[D_1]=(1-a)(1-c)+\alpha,
\qquad \alpha=\frac{u^{\mathsf T}(M-J)v}{N}.
```

Centering both indicator vectors yields $`|\alpha|\leq \sigma_d\sqrt{a(1-a)c(1-c)}`$. With $`h=\sqrt{ac}`$ and $`k=\sqrt{(1-a)(1-c)}`$, each root can be bounded by the tangent to the square root at its baseline. The endpoint cases $`h=0`$ or $`k=0`$ follow directly because the corresponding cross term vanishes. Cauchy–Schwarz gives $`h+k\leq1`$, so

```math
\sqrt{\mathbb E[D_0]}+\sqrt{\mathbb E[D_1]}
\leq \sqrt{h^2+\sigma_d hk}+\sqrt{k^2+\sigma_d hk}
\leq (1+\sigma_d/2)(h+k)
\leq1+\sigma_d/2.
```

Changing one switch bit exchanges two final destination labels. For a fixed type cut, the count changes by at most one. The difference in counts for two inputs with indicators $`e_1,e_2`$ and two destinations with indicators $`f_1,f_2`$ is $`(e_1-e_2)(f_1-f_2)`$. There are at most $`Nd/2`$ switch bits. Bounded differences therefore gives

```math
\Pr\{D_s>\mathbb E[D_s]+t\}\leq \exp(-4Nt^2/d)
```

for $`d>0`$, conditional on both setting tapes and the classical records. At depth zero, the cut has no route fluctuation.

The fresh-setting bound is $`|I_s|\leq D_s+2t_{\rm set}`$ simultaneously for both $`s`$, except with probability at most $`8e^{-Nt_{\rm set}^2/2}`$. To see the two setting terms, write $`R_i=(-1)^{s x_i}A_i`$ and $`T_j=(-1)^{s z_j}C_j`$, with predictable means $`\bar R_i,\bar T_j`$ in each wing's local order. Subtract the predictable product by writing $`R_iT_j-\bar R_i\bar T_j=(R_i-\bar R_i)T_j+\bar R_i(T_j-\bar T_j)`$. For each term, fix the route, Bob's tape, and the opposite wing's settings. The signed deviations weighted by $`B_{i,s}`$ are martingale differences in the relevant wing's order, bounded in magnitude by one. The predictable product contributes only to the same-type cut. This gives the stated two-sided Azuma bounds after summing over both terms and types.

For $`\delta\in(0,1)`$ define

```math
t_{\rm set}=\sqrt{\frac{2\log(10/\delta)}{N}},
\qquad t_{\rm route}=\sqrt{\frac{d\log(10/\delta)}{4N}},
\qquad b=2t_{\rm set}+t_{\rm route}.
```

Combining the two bounds gives, with probability at least $`1-\delta`$,

```math
\sqrt{(|I_0|-b)_+}+\sqrt{(|I_1|-b)_+}\leq1+\sigma_d/2,
\qquad S\leq1+\sigma_d/2+2\sqrt b,
```

where $`w_+=\max(w,0)`$. To make the raw-score excess at most $`\varepsilon`$, take $`d=O(\log(1/\varepsilon))`$ with $`\sigma_d\leq\varepsilon`$ and $`N=O((d+1)\log(10/\delta)/\varepsilon^4)`$ with a sufficiently large constant so $`b\leq\varepsilon^2/16`$. The buffer bound is sufficient. The depth converse below does not establish a sample lower bound of that order.

## Reachability forces logarithmic depth

In any fixed pairwise architecture of depth $`d`$, a given input can reach at most $`R=2^d`$ destinations. Choose $`m=\lfloor N/[R(R+1)]\rfloor`$ Alice slots for type zero. On Charlie's side, give type zero to the union of all destinations reachable from these slots. Thus the type-zero fractions are $`a=m/N`$ and $`c\leq Ra`$. Every permitted route sends all type-zero Alice slots to type-zero Charlie slots. Consequently, $`D_0=a`$ and $`D_1=1-c\geq1-Ra`$ for every realization of the route.

Choose endpoint outputs $`(-1)^{s_i x_i}`$ and $`(-1)^{t_j z_j}`$ for the fixed types $`s_i,t_j`$, and let both of Bob's bits be $`+1`$. Conditional on any route, each $`I_s`$ has mean $`D_s`$ and averages independent bounded variables, since every setting is used once. With conditional probability at least $`1-4e^{-Nt^2/2}`$,

```math
S\geq\sqrt a+\sqrt{1-Ra}-2\sqrt t.
```

This holds under any distribution of the allowed routes. For fixed $`d`$ and increasing $`N`$, the right-hand side can approach

```math
\frac{1}{\sqrt{R(R+1)}}+\sqrt{1-\frac{1}{R+1}}
=\sqrt{1+2^{-d}}.
```

Thus a worst-case large-block guarantee $`S\leq1+\varepsilon`$ requires $`2^{-d}\leq 2\varepsilon+\varepsilon^2`$. The floor in $`m`$ gives the actual finite-block limitation, including when the proposed type-zero class would be empty. The argument charges the number of fixed switch layers, and applies even if their bits are correlated or drawn by an adaptive controller confined to those prewired pairs.

## Physical switching and optical outcomes

The construction stores up to $`2N`$ central systems, uses $`N`$ Bell measurements, and chooses at most $`Nd/2`$ independent switch bits. Each layer permits its prescribed pairs to act in parallel. The depth excludes geometric embedding, propagation time, switch insertion loss, mode mismatch, and storage decoherence. Those costs enter a physical implementation through the achievable link visibility product $`V`$, the central instrument and its success probability, or the ability to preserve the routing privacy assumptions. A switch layer is counted here as an ideal permutation of quantum systems.

For the model that reports both parities on independently accepted trials and records zero for both on all other trials, the asymptotic quantum score is $`\sqrt{2pV}`$, with acceptance probability $`p`$. The passive linear-optical limit of one-half for unambiguous identification of four equiprobable polarization Bell states with vacuum auxiliary modes prevents violation in that fully erased model. A partial Bell measurement can retain one parity on ambiguous trials. Its all-trial statistics differ and can violate the same witness at $`V>2/3`$ with the optimized endpoint axes, as in the established three-output Bell measurement. Additional ancillary photons can also increase the probability of unambiguous identification, with their preparation and detection part of the experimental cost. [Passive optical limit](https://arxiv.org/abs/quant-ph/0007058) · [Three-output Bell measurement](https://arxiv.org/abs/1112.4502) · [Ancilla-assisted optical measurement](https://doi.org/10.1103/PhysRevA.84.042331)
