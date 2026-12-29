# Random Matching Bilocality

**Can an entanglement-swapping test rule out classical explanations when the sources share a clock, a controller, or a hidden schedule?** With fixed slot-by-slot pairing, a classical schedule can reproduce the entire pooled outcome distribution of ideal swapping for the two endpoint settings used here. Privately randomizing the pairing gives a finite-sample test against arbitrary correlated source schedules and local endpoint memory.

At the central station, buffer $`N`$ incoming qubits from each link. The endpoints use fresh binary settings and seal their records without knowing the pairing. Privately match the two buffers, apply one Bell-state measurement per pair, and score every trial. The station seals its record without access to either endpoint's settings or outcomes. A failure carrying no parity information contributes zero to both correlations.

Write $`I_0,I_1`$ for the two all-trial correlations. With uniform random matching, the following bound holds for the classical model with probability at least $`1-\delta`$.

```math
\sqrt{(|I_0|-E_N)_+}+\sqrt{(|I_1|-E_N)_+}\le 1,
\qquad E_N=3\sqrt{\frac{2\log(10/\delta)}{N}}.
```

| Experiment or resource | Result |
| --- | --- |
| Fixed aligned pairing | A shared classical schedule reproduces the ideal pooled distribution. |
| Private uniform matching | Ideal swapping gives $`I_0=I_1=1/2`$ in the large-block limit. |
| Werner links, independent complete central erasure | With link visibility product $`V`$ and central success probability $`p`$, the large-block threshold is $`pV>1/2`$. The full distribution at and below the threshold has an explicit classical model for these settings. |
| Public menu of whole-block routes | At fixed margin $`t`$ and false-rejection level $`\delta`$, the optimal menu contains $`\Theta(1/(\delta t^2))`$ permutations for sufficiently large blocks. A private index chooses one. |
| Fixed layers of pairwise switches | Depth $`\Theta(\log(1/\varepsilon))`$ is necessary and sufficient to bring the worst-case uncorrected classical score within $`\varepsilon`$ of one on sufficiently large blocks. |

The switch construction uses a fixed bounded-degree graph, independent switch bits, and $`2N`$ central buffer qubits. The depth counts pairwise switch layers and the test consumes $`N`$ central measurements. The model permits any correlated classical source records fixed before the block. The finite-sample proof allows each endpoint to use its own earlier outcomes and settings. It requires the two endpoint setting streams and the routing choice to be fresh, and the records to remain isolated as specified in the [model](science/model.md).

## If the route leaks

How much information about a uniform route must the devices share to imitate the entire quantum record? The minimum asymptotic cost in bits per pair is

```math
1-h_2(\max\{1/2,pV\}),
```

where ## If the route leaks

How much information about a uniform route must the devices share to imitate the entire quantum record? The minimum asymptotic cost in bits per pair is

```math
1-h_2(\max\{1/2,pV\}),
```

where h_2`$ is binary entropy. Perfect swapping costs one bit per pair even though each wing's list alone can be independent of the route. The [proof and simulator](science/matching-information.md) include adaptive local histories and all erasure flags.

## Read and reproduce

| Question | Route |
| --- | --- |
| How are the trials paired, and how does the aligned-pairing spoof work? | [Experiment, classical model and quantum benchmark](science/model.md) |
| How does the score stay valid with local memory? | [Finite-sample bound](science/finite-sample.md) |
| How many private bits choose a sufficiently unpredictable route? | [Optimal size of a public permutation menu](science/routing-randomness.md) |
| How much switching is needed? | [Sharp switching-depth scaling](science/switching-depth.md) |
| What can the test certify when the central measurement fails? | [Complete-erasure threshold](science/erasure.md) |
| How does it relate to bilocality and earlier randomized routing? | [Related work](references/RELATED_WORK.md) |
| Where can I learn the proof in steps? | [Learning route and 30 milestones](learning/README.md) |

```sh
python verification/run_all.py
```

The [verification guide](verification/README.md) describes the finite checks. Read the [science index](science/README.md) for the proof dependencies and the experimental scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
