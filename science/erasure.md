# Exact threshold for erasing both central parities

Consider the [Werner-link benchmark](model.md) at visibility product $`V`$. A central erasure draws an independent success flag $`F`$ with probability $`p`$ of success. On success Bob reports both parity signs as usual. On failure he reports $`F=0`$ and the score uses $`B_{i,0}=B_{i,1}=0`$. The full flag and endpoint data are retained, and the denominator of each $`I_s`$ remains $`N`$.

The quantum data are separated from the [finite-sample classical null](finite-sample.md) asymptotically if $`pV>1/2`$. If $`pV\leq1/2`$, an exact classical model reproduces the full conditional data including the success labels. This characterizes the independent full-erasure benchmark at the stated settings. The classical test permits flags to depend on Bob's hidden records and the pairing within the timing rules of the model.

## Quantum conditional probabilities

The successful outcomes have the conditional probabilities

```math
P_Q(F=1,a,c,b_0,b_1\mid x,z)=\frac{p}{16}\left(1+\frac{V}{2} ac[b_0+(-1)^{x+z}b_1]\right),
```

and the failure probabilities are $`P_Q(F=0,a,c\mid x,z)=(1-p)/4`$. Hence $`\mathbb E_Q I_s=pV/2`$ for both $`s`$. The quantum pairs are independent conditional on the permutation. For a target false-negative probability $`\beta\in(0,1)`$, Hoeffding's inequality gives $`I_s\geq pV/2-\sqrt{2\log(2/\beta)/N}`$ for both correlators with probability at least $`1-\beta`$. In particular, that event implies rejection whenever

```math
\frac{pV}{2}-E_N-\sqrt{\frac{2\log(2/\beta)}{N}}>\frac14,
```

with $`E_N`$ from the [uniform-matching test](finite-sample.md). For fixed significance level and $`pV>1/2`$, the corrected score therefore exceeds $`1`$ with probability tending to one.

## Exact classical distribution for $`pV\leq1/2`$

Assign each slot of each wing an independent fair type $`h\in\{0,1\}`$ and an independent fair sign, with sign $`\alpha`$ on Alice's wing and $`\gamma`$ on Charlie's wing. The outputs are $`A=\alpha(-1)^{h_{\rm A}x}`$ and $`C=\gamma(-1)^{h_{\rm C}z}`$. Bob knows both slots' types and signs. With independent central randomization, he accepts pairs of equal type with probability $`r_{\rm same}=\min(1,2p)`$ and pairs of unequal type with probability $`r_{\rm different}=\max(0,2p-1)`$. Each case occurs with probability $`1/2`$, so the total acceptance probability is $`p`$. Acceptance depends only on the types and remains independent of the settings and the endpoint output signs.

For $`p=0`$, erasing all central results already gives the required model. For $`p>0`$, define the probability mass of accepted pairs of a particular common type as $`m=r_{\rm same}/4=\min(1/4,p/2)`$. On an accepted common-type-$`s`$ pair, choose $`B_s=\alpha\gamma L`$, where $`L`$ is an independent sign with mean $`\theta=pV/(2m)`$, and take the other central bit to be a fresh fair sign. The hypothesis $`pV\leq1/2`$ and $`0\leq V\leq1`$ guarantee $`0\leq\theta\leq1`$. On accepted pairs of unequal type, both central signs are independent fair signs.

Each accepted case contributes uniform two-endpoint marginals. The only nonconstant term contributed by accepted type $`s`$ to the joint sign distribution is $`m\theta ac(-1)^{s(x+z)}b_s/16`$. Since $`m\theta=pV/2`$, this matches the full quantum success table. On failure only the sign-independent acceptance probabilities matter, so the two endpoint outputs are uniform and match the failure table. Conditional on any complete permutation, independent preassigned types and signs and independent central randomization give a product of these tables across the matched pairs. Thus the model also reproduces the entire block distribution for this benchmark under private random pairing, including the flag frequencies and the verifier's routing record.

Some incomplete Bell-state measurements retain one parity on failed outcomes. Such an outcome provides extra information beyond the full-erasure flag used here and can be included in a different witness. The $`pV`$ threshold applies when failure removes both parities. [Branciard et al. (2012), four- and three-output Bell-state measurements](https://arxiv.org/abs/1112.4502)
