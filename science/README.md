# Scientific account

Two late test labels may each be hard to predict, and their errors can be correlated. A memory-free classifier optimal on each test separately does not settle the best decision on their parity. Here an exact four-specimen calculation isolates which part of the training state improves that decision.

| Question | Reading route |
|---|---|
| What arrives before and after the memory boundary? | [Prediction experiment](model.md) |
| Where does the extra Bayesian gain come from? | [Haar moments and Bayes signs](haar-decision.md) |
| How many retained levels recover it? | [Exact threshold and quantitative bounds](memory.md) |
| How much can a qubit carry when each specimen is a qutrit? | [Qutrit two-level carry](qutrit-two-level.md) |
| When is storing a qubit equivalent to storing no quantum data? | [Depolarized specimens](noise.md) |
| What do the measurements consume? | [Resource account](resources.md) |

The SWAP of the two late specimens gives the optimal memory-free decision because the density difference is block-positive on the late symmetric sector across the early/late cut. The full joint test also detects a negative sector inside that symmetric block. Exact optimality requires every refined early branch with nonzero support there to preserve its entire symmetric training space. Smaller coherent windows can still recover a controlled share of the gain.

The [related-work comparison](../references/RELATED_WORK.md) records what the single-label and state-comparison literature already provides. The [finite checks](../verification/README.md) verify representative matrix identities and the qubit protocol directly.
