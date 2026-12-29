# Science

The test compares two ways to score an entanglement-swapping experiment. Aligned slot pairing can preserve correlations between the response types of the two endpoint devices. Private random matching averages over those types, even if both devices were programmed from the same classical schedule. Fresh settings then let us bound the error between the records we score and the type averages used by the proof.

| Read | What it establishes |
| --- | --- |
| [Experiment and model](model.md) | Timing and isolation assumptions, two parity correlations, exact fixed-pairing classical model, and the quantum benchmark. |
| [Finite-sample bound](finite-sample.md) | Two setting martingales and matching concentration yield a test at a specified false-positive probability with local memory. |
| [Private routing bits](routing-randomness.md) | A small public menu realizes the corrected test. A preloaded schedule that targets the heaviest routes gives the matching menu-size lower bound. |
| [Switching depth](switching-depth.md) | A fixed switch layout on an expander achieves logarithmic depth, and routing reachability gives the converse. |
| [Complete central erasure](erasure.md) | The asymptotic threshold for Werner links and an exact classical model for the full specified family at or below it. |
| [Matching information](matching-information.md) | The minimum information about the route in the joint hidden record and a message simulation with vanishing error. |

The classical test certifies incompatibility with the specified local, communication-isolated model. The source records can be arbitrarily correlated within and across streams before the block. The quantum benchmark uses Werner links and a known Bell measurement. Confirmation of the test does not separately identify the quantum sources or determine whether they were independent. The analysis counts matched pairs, central qubit storage, private route-index bits, and switching layers. A particular hardware implementation must account for storage lifetime, loss, and the timing conditions of its own setup.

See [related work](../references/RELATED_WORK.md), the [learning route](../learning/README.md), and the [verification guide](../verification/README.md).
