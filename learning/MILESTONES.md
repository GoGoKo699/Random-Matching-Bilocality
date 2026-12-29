# Project understanding map

The first **10 milestones** build the apparatus, conventional witness and temporal model. The next **20 milestones** follow the synchronized classical construction, the finite-sample repair, and the erasure, switch-depth and private-routing limits. The [reading bridge](README.md) maps these questions to the selected review. The linked science pages state the exact claims and proofs.

| Milestones | What they establish |
| --- | --- |
| [M01](#m01-two-sources-and-three-stations)–[M04](#m04-endpoint-axes-and-the-quantum-benchmark) | Physical apparatus and quantum benchmark |
| [M05](#m05-local-responses-and-source-factorization)–[M10](#m10-the-operational-and-statistical-question) | Classical assumptions, witness and temporal interface |
| [M11](#m11-an-aligned-classical-schedule)–[M13](#m13-independent-setting-tapes) | Synchronized counterexample and privacy |
| [M14](#m14-subtracting-predictable-responses)–[M18](#m18-a-simultaneous-corrected-score) | Finite-sample classical bound |
| [M19](#m19-quantum-visibility-after-re-pairing)–[M21](#m21-a-sharp-erasure-threshold) | Quantum benchmark and exact erasure threshold |
| [M22](#m22-pairwise-switching-layers)–[M28](#m28-matching-logarithmic-depth-laws) | Switching construction and converse |
| [M29](#m29-the-physical-interface-and-attribution)–[M30](#m30-the-complete-operational-statement) | Physical scope and synthesis |

## Background and preliminaries

### M01 Two sources and three stations

**Central question.** Where do the four systems go?

**Understanding target.** Track one pair to Alice and Bob and the other to Bob and Charlie. Bob holds both of the inner systems.

**Prerequisites.** None.

**Conceptual connection.** Pairing acts on Bob’s two lists while they remain associated with the corresponding endpoint records.

**Sources.** [Review §I.2](https://arxiv.org/html/2104.10700v3#S1.SS2) and [model](../science/model.md).

### M02 Settings and signed records

**Central question.** What is one electronic record at an endpoint?

**Understanding target.** Separate the fair input bit from its measurement sign. At Bob, one four-valued label yields a pair of signs.

**Prerequisites.** M01.

**Conceptual connection.** An input bit changes the measurement, while a sign can multiply a term in the estimator.

**Sources.** [Review §II.2.1](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1) and [model](../science/model.md).

### M03 Commuting Bell parities

**Central question.** How can Bob produce two signs in one measurement?

**Understanding target.** Explain why the two product Pauli operators commute and how their joint eigenvalues label a Bell state.

**Prerequisites.** M01–M02.

**Conceptual connection.** The anticommutation at the first qubit cancels the anticommutation at the second.

**Sources.** [Review §II.2.1, equations (12)–(13)](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1) and [model](../science/model.md).

### M04 Endpoint axes and the quantum benchmark

**Central question.** Why do two diagonal axes resolve two parities?

**Understanding target.** Add and subtract the two endpoint observables to isolate the two Pauli axes, then compute the ideal moments of one half.

**Prerequisites.** M02–M03.

**Conceptual connection.** The factor of one half follows from the two endpoint projections. Each depolarized link scales its own factor.

**Sources.** [Review §II.2.1](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1) and [model](../science/model.md).

### M05 Local responses and source factorization

**Central question.** What extra assumption makes a classical source model bilocal?

**Understanding target.** Write each endpoint response as a function of its own input and hidden record. Identify where the usual model requires a product law for the two records.

**Prerequisites.** M01–M02.

**Conceptual connection.** Local response restrictions and source independence control different parts of the joint distribution.

**Sources.** [Review §§I.2 and II.2](https://arxiv.org/html/2104.10700v3#S2.SS2) and [model](../science/model.md).

### M06 Two correlators and a nonlinear score

**Central question.** How do uniform settings recover the two witness combinations?

**Understanding target.** Form the plain signed triple product and its version weighted by the parity of the two settings. Keep the signed averages distinct from the square roots of their magnitudes.

**Prerequisites.** M02, M04–M05.

**Conceptual connection.** Linearity applies inside each correlator. The final score can respond differently to pooled data.

**Sources.** [Review §II.2.1, equations (9)–(11)](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1) and [model](../science/model.md).

### M07 Equal and opposite response types

**Central question.** What survives averaging over one fresh setting?

**Understanding target.** For a deterministic response table, derive its same-sign and opposite-sign coefficients. Exactly one coefficient has unit magnitude.

**Prerequisites.** M02, M05–M06.

**Conceptual connection.** The table may change with past local settings. The two possible signs for the next fresh setting still define one type.

**Sources.** [Finite-sample proof](../science/finite-sample.md).

### M08 From two type fractions to one

**Central question.** How does the witness get its unit bound?

**Understanding target.** Apply Cauchy–Schwarz to the square roots of two complementary products of type fractions.

**Prerequisites.** M06–M07.

**Conceptual connection.** A separate upper bound for each product becomes stronger when both products use the same two fractions.

**Sources.** [Review §II.2.1, equations (10)–(11)](https://arxiv.org/html/2104.10700v3#S2.SS2.SSS1) and [finite-sample proof](../science/finite-sample.md).

### M09 A complete matching of stored arms

**Central question.** What is one trial after the switch?

**Understanding target.** Identify the matched left and right slots by a bijection. Use that same pairing to join the remote settings, endpoint signs and center output.

**Prerequisites.** M01–M02, M06.

**Conceptual connection.** Each endpoint slot appears in exactly one term, and every scheduled pair contributes to the denominator.

**Sources.** [Model](../science/model.md) and [worked example](WORKED_EXAMPLE.md).

### M10 The operational and statistical question

**Central question.** Which kinds of dependence will the null permit?

**Understanding target.** Describe the block protocol through sealing, routing and record release. State the distinctions among preloaded shared source records, private setting tapes and a private permutation.

**Prerequisites.** M05, M07–M09.

**Conceptual connection.** The data can reject a specified classical temporal model without inferring independence of the underlying sources.

**Sources.** [Model](../science/model.md) and [review §VI.3](https://arxiv.org/html/2104.10700v3#S6.SS3).

## Narrative and innovation

### M11 An aligned classical schedule

**Central question.** How can a common clock reproduce swapping data?

**Understanding target.** Give the two sides the same sequence of response types and independent preloaded signs. Let the center correlate its matching parity with the sign product.

**Prerequisites.** M04–M07, M10.

**Conceptual connection.** The two type sectors are combined across slots, so the resulting conditional distribution can agree with the ideal quantum benchmark.

**Sources.** [Model](../science/model.md) and [worked example](WORKED_EXAMPLE.md).

### M12 Classical mixing and an apparent violation

**Central question.** Why can both correlators reach one half in the pooled classical record?

**Understanding target.** Compute the ideal contribution from equal-response slots and opposite-response slots separately, then apply the nonlinear score to the pooled moments.

**Prerequisites.** M06, M08, M11.

**Conceptual connection.** A common schedule puts both contributions in the same block. The factorization needed in the conventional proof fails for that block.

**Sources.** [Model](../science/model.md) and [worked example](WORKED_EXAMPLE.md).

### M13 Independent setting tapes

**Central question.** What independence is still needed after allowing correlated sources?

**Understanding target.** Condition on the shared preloaded records. The two fresh endpoint setting tapes remain independent and hidden from the center, and the matching remains independent of both tapes.

**Prerequisites.** M07, M09–M10.

**Conceptual connection.** Each endpoint has its own predictable response sequence. The center may know the permutation when it chooses its signed tape.

**Sources.** [Model](../science/model.md) and [finite-sample proof](../science/finite-sample.md).

### M14 Subtracting predictable responses

**Central question.** How does the proof handle a product of two time-dependent outputs?

**Understanding target.** Expand the difference from the product of predictable responses into two terms, each centered on one endpoint at a time.

**Prerequisites.** M07, M13.

**Conceptual connection.** Reordering one sum by its own local time makes conditioning compatible with the endpoint’s memory.

**Sources.** [Finite-sample proof](../science/finite-sample.md).

### M15 Two conditional concentration bounds

**Central question.** Why does the setting noise remain controlled across the block?

**Understanding target.** Freeze the other endpoint’s tape and the pairing within each sum. Identify the bounded, conditionally mean-zero increments.

**Prerequisites.** M13–M14.

**Conceptual connection.** The proof can use martingale concentration even when an endpoint adapts to its earlier outcomes and settings.

**Sources.** [Finite-sample proof](../science/finite-sample.md).

### M16 Same-type cuts

**Central question.** What survives when the center chooses arbitrary signed outputs?

**Understanding target.** Bound the magnitude of each predictable term by the fraction of pairs in the corresponding same-type class.

**Prerequisites.** M07, M09, M14.

**Conceptual connection.** Once the phase and magnitude are bounded, the matched class counts carry the remaining routing dependence.

**Sources.** [Finite-sample proof](../science/finite-sample.md).

### M17 Sampling the cut without replacement

**Central question.** Why does a uniform matching recover a product of empirical fractions?

**Understanding target.** Condition on the endpoint tapes, then count the overlap of one type set with a uniformly sampled subset of right slots.

**Prerequisites.** M09, M13, M16.

**Conceptual connection.** The cut count under a uniform permutation is hypergeometric. Use its tail to select a public table in which each pair of type sets has few bad routes. Explain why a separate route can be bad for each cut.

**Sources.** [Finite-sample proof](../science/finite-sample.md), [public-menu bound](../science/routing-randomness.md#one-menu-for-all-classical-response-tapes) and [worked example](WORKED_EXAMPLE.md).

### M18 A simultaneous corrected score

**Central question.** How can one report a guarantee at a chosen confidence?

**Understanding target.** Combine the setting and matching concentration events for both correlators. Subtract the resulting margin from each magnitude before taking the square root, clipping at zero.

**Prerequisites.** M08, M15, M17.

**Conceptual connection.** A finite positive margin protects the one-block null bound despite nonlinear amplification by the square root.

**Sources.** [Finite-sample proof](../science/finite-sample.md) and [worked example](WORKED_EXAMPLE.md).

### M19 Quantum visibility after re-pairing

**Central question.** Why does a random permutation preserve the claimed quantum signal?

**Understanding target.** Condition on the selected permutation and use the independent-pair benchmark. Compute the two moments as half of the visibility product.

**Prerequisites.** M03–M04, M09, M18.

**Conceptual connection.** Both source contributions are used once per pair, and the independent quantum benchmark has the same moments for every permutation.

**Sources.** [Model](../science/model.md) and [erasure threshold](../science/erasure.md).

### M20 All-trial accounting for erasures

**Central question.** How does an erased central event enter the estimator?

**Understanding target.** Keep the erasure flag and give both central signs a zero score on each failure. Retain the fixed block denominator.

**Prerequisites.** M06, M09, M18–M19.

**Conceptual connection.** Independent central erasure scales both unconditioned moments by the acceptance probability.

**Sources.** [Erasure threshold](../science/erasure.md) and [worked example](WORKED_EXAMPLE.md).

### M21 A sharp erasure threshold

**Central question.** Why is a visibility–acceptance product of one half decisive in this model?

**Understanding target.** Derive the violating side from the moments. On the other side, understand how independent endpoint types and a type-dependent acceptance rule simulate the full record.

**Prerequisites.** M07, M11, M19–M20.

**Conceptual connection.** The same observable success rate and conditional distribution can arise from a classical strategy below threshold. A device that reports one usable parity on failure has a different record.

**Sources.** [Erasure threshold](../science/erasure.md).

### M22 Pairwise switching layers

**Central question.** How does a finite switch circuit realize a matching?

**Understanding target.** Compose layers of prewired disjoint pairs, with each switch either preserving or exchanging its two signals.

**Prerequisites.** M09, M17.

**Conceptual connection.** The realized permutation and the expectation of its matrix serve different roles. Width, switch count and depth are separately visible.

**Sources.** [Switching depth](../science/switching-depth.md).

### M23 Averaging over an expander

**Central question.** How can the expected routing matrix mix across the full buffer?

**Understanding target.** Identify an averaging projection for a fair switch layer. Group the edges of a bounded-degree expander into a fixed number of matching layers.

**Prerequisites.** M17, M22.

**Conceptual connection.** The expander gap provides a uniform bound on variations across the labels.

**Sources.** [Switching depth](../science/switching-depth.md).

### M24 Contraction of a full pass

**Central question.** Why does a deterministic order of switch layers still mix?

**Understanding target.** Use the projection identity to compare the decrease of squared norm over a pass with the expander gap for the starting vector.

**Prerequisites.** M23.

**Conceptual connection.** Iterating a pass produces exponential contraction on the subspace of zero-mean vectors.

**Sources.** [Switching depth](../science/switching-depth.md).

### M25 From spectral mixing to the witness

**Central question.** How does an operator-norm bound control a pair of type cuts?

**Understanding target.** Write the expected cut as the product of fractions plus an inner product of centered indicator vectors. Apply the same estimate to the complements.

**Prerequisites.** M08, M16–M17, M24.

**Conceptual connection.** The cut deviations multiply the two square-root products, so the score inherits an error proportional to the mixing norm.

**Sources.** [Switching depth](../science/switching-depth.md).

### M26 From expected mixing to finite data

**Central question.** What if one random switch choice changes the observed matching?

**Understanding target.** Track how toggling one switch affects two labels. Use the cut’s bounded sensitivity to distinguish the finite-block margin from the mean mixing error.

**Prerequisites.** M15, M22, M25.

**Conceptual connection.** More switch decisions affect the concentration term, while repeated expander passes reduce the mean error. Both terms enter the claim.

**Sources.** [Switching depth](../science/switching-depth.md).

### M27 The causal limit of a shallow switch

**Central question.** Why can a shallow fixed circuit leave some schedules aligned?

**Understanding target.** Bound the number of right partners reachable from a left slot after a given depth. Choose a left type set and cover all of its possible partners on the right.

**Prerequisites.** M11–M12, M16, M22.

**Conceptual connection.** This strategy works for every realization of the switches because its type sets depend only on the fixed architecture.

**Sources.** [Switching depth](../science/switching-depth.md) and [worked example](WORKED_EXAMPLE.md).

### M28 Matching logarithmic depth laws

**Central question.** Where do the upper and lower bounds meet?

**Understanding target.** Compare exponential contraction of the mean mixing error with the routing-independent score forced by the reachable type set.

**Prerequisites.** M24–M27.

**Conceptual connection.** First choose the accuracy and depth, then make the block large enough to control statistical error. The depth law concerns prewired pairwise layers.

**Sources.** [Switching depth](../science/switching-depth.md).

### M29 The physical interface and attribution

**Central question.** Which assumptions would a deployment have to justify?

**Understanding target.** Identify the endpoint isolation, stored systems, independent switch or permutation choices and all-trial measurement logs. For a public route menu, account for the private index, endpoint settings, permutation storage and hardware. Use a majority of distinct preimages to explain why a high-probability group of routes can be spoofed.

**Prerequisites.** M10, M18, M20, M28.

**Conceptual connection.** The protocol exchanges a source-factorization assumption for a specified temporal, routing and communication interface.

**Additional connection.** With a uniform route, separate dependence between the source records from their joint dependence on the route. Derive the half-bit example from the [bridge](README.md) and explain how each individual list can hide that bit.

**Sources.** [Review §§V.2 and VI.3](https://arxiv.org/html/2104.10700v3#S5.SS2), [model](../science/model.md), [private routing bits](../science/routing-randomness.md) and [switching depth](../science/switching-depth.md).

### M30 The complete operational statement

**Central question.** What do the spoof, the test and the resource law establish together?

**Understanding target.** Explain why fixed pairing can fail, how private matching bounds the enlarged classical model, when ideal and erased quantum implementations pass, and which resource laws apply to fixed switch layers and to a public menu of whole-block permutations.

**Prerequisites.** M11, M18, M21, M28–M29.

**Conceptual connection.** Each guarantee belongs to a particular record, null model, confidence level and physical routing model. Use the [matching-information theorem](../science/matching-information.md) to explain why exact simulation costs one bit per pair in the ideal limit, why the cost vanishes at the erasure threshold, and which compression statement allows small error.

**Sources.** [Model](../science/model.md), [finite-sample proof](../science/finite-sample.md), [erasure threshold](../science/erasure.md) and [switching depth](../science/switching-depth.md).
