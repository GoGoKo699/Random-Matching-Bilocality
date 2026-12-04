# Matching model and synchronized simulation

Two sources emit $`N`$ pairs each. One arm of each pair reaches Alice or Charlie. The other arm enters the corresponding bank of $`N`$ central memory slots. Alice and Charlie independently draw fresh fair input bits $`x_i,z_j`$ in their respective slot orders and record outputs $`A_i,C_j\in\{-1,+1\}`$. Bob matches left slot $`i`$ with right slot $`j=\pi(i)`$ and records two parity outputs $`B_{i,0},B_{i,1}`$ for that pair. Both parity outputs are $`0`$ on a fully erased central outcome. The verifier retains all $`N`$ pairs, including these zero contributions, and computes

```math
I_s=\frac{1}{N}\sum_{i=1}^N(-1)^{s(x_i+z_{\pi(i)})}A_i B_{i,s} C_{\pi(i)},\qquad
S=\sqrt{|I_0|}+\sqrt{|I_1|},\qquad s\in\{0,1\}.
```

These are the familiar parity correlators for testing bilocality. The classical bound $`S\leq 1`$ for population correlators follows there from the product distribution of the two hidden source variables. The block model here permits arbitrary dependence between the streams and across their emission slots. [Branciard et al. (2012)](https://doi.org/10.1103/PhysRevA.85.032119)

## Conditions on the classical devices

Collect all shared randomness, source histories, and device seeds in $`\lambda`$. Their joint distribution may be arbitrary and may encode the entire common clock or emission schedule. The two setting tapes have independent fair bits. The routing permutation is drawn independently of both tapes, and these three choices are independent of the preloaded record $`\lambda`$. Alice's response in slot $`i`$ can depend on $`i,\lambda,x_i`$, and her own earlier settings and outcomes. Charlie has the same freedom in his own time order. At a fixed seed and own past, the two possible responses form a deterministic table, written $`A_i(0), A_i(1)`$ or $`C_j(0), C_j(1)`$. The parentheses specify alternative settings for that slot at the same past.

Bob can use $`\lambda`$, the entire permutation, and his own local memory. His complete output tape is fixed given $`\lambda,\pi`$, with each $`|B_{i,s}|\leq1`$. The endpoints never receive the realized permutation, Bob's outcomes, or the other wing's setting and outcome records before sealing their own records. Bob receives neither endpoint's setting or outcome records before committing his outputs. One schedule chooses the permutation after the endpoint records are sealed and holds both central arms until then. A schedule that chooses the permutation privately in advance is also covered if it enforces the same information constraints. The independent inputs, independent routing choice, and absence of these side channels are experimental assumptions.

## Fixed pairing can reproduce the ideal distribution

For identity pairing and even $`N`$, give both wings a deterministic schedule $`h_i\in\{0,1\}`$ with each type in half the slots. For each slot, preassign independent fair signs $`\alpha_i,\gamma_i`$, accessible to the corresponding wing and to Bob. Set $`A_i=\alpha_i(-1)^{h_ix_i}`$ and $`C_i=\gamma_i(-1)^{h_iz_i}`$. Bob reports $`B_{i,h_i}=\alpha_i\gamma_i`$ and samples the other parity as an independent fair sign. Given inputs $`x,z`$ and type $`h`$, the distribution on the four signs is

```math
P_h(a,c,b_0,b_1\mid x,z)=\frac{1+ac(-1)^{h(x+z)}b_h}{16}.
```

The common-clock model thus has the following distribution when slot labels are pooled, equivalently when a uniform slot is chosen and its label is hidden.

```math
P(a,c,b_0,b_1\mid x,z)=\frac{1+\frac{1}{2} ac[b_0+(-1)^{x+z}b_1]}{16}.
```

This is the complete ideal conditional distribution at the settings below. Pooling also drives both empirical correlators to $`1/2`$ as $`N`$ grows. The time-resolved distribution still distinguishes the construction from independent stationary Bell pairs. A known fixed pairing other than identity can be simulated by aligning the two type schedules using that pairing.

## Quantum benchmark

For link visibility $`v`$, use the depolarized Bell state $`\rho_v=v|\Phi^+\rangle\langle\Phi^+|+(1-v)\mathbf{1}/4`$, with independent pairs and link visibility product $`V=v_{\rm L}v_{\rm R}`$. The endpoint observables are $`(Z+(-1)^x X)/\sqrt2`$ and $`(Z+(-1)^z X)/\sqrt2`$. Bob's Bell-state measurement jointly measures $`Z\otimes Z`$ and $`X\otimes X`$ on each matched pair and reports their eigenvalues. Expansion of its projector $`(\mathbf{1}+b_0 Z\otimes Z)(\mathbf{1}+b_1 X\otimes X)/4`$ gives

```math
P_Q(a,c,b_0,b_1\mid x,z)=\frac{1+\frac{V}{2} ac[b_0+(-1)^{x+z}b_1]}{16}.
```

Indeed, the two endpoint observables have zero one-body means and zero $`Y`$ component. The only joint terms that survive pairwise contraction are the $`Z`$ and $`X`$ terms with coefficients $`V/2`$ and $`(-1)^{x+z}V/2`$. The conditional distribution is the same for every pairing since the two banks contain independent states with constant link visibilities. In this benchmark $`\mathbb E_Q I_0=\mathbb E_Q I_1=V/2`$. The [finite-sample test](finite-sample.md) handles the classical model above, and the [erasure result](erasure.md) gives the exact threshold for full erasure of both central parities.

Experimental delayed-choice swapping and phase-randomized sources provide precedents for the measurement order and the independence question. Here a private permutation of all stored slots removes the devices' control over which response types are paired. [Ma et al. (2012)](https://doi.org/10.1038/nphys2294) · [Sun et al. (2019)](https://arxiv.org/abs/1807.05375)
