# Quantum Label Parity Memory

**Can a learner tell whether two quantum specimens share a label after measuring all its training data?** It receives one labeled example from each of two unknown pure states, then two independently labeled tests. Each test label is fair. The learner returns one bit for whether the labels agree.

For two independently Haar-drawn qubit prototypes, the answer depends on how much quantum training memory survives until the tests arrive.

| Retained training memory | Optimal clean accuracy |
|---|---:|
| Unlimited classical record | 5/8 |
| One qubit and a classical record | 61/96 |
| One qutrit and a classical record | 23/36 |

An arbitrary classical training measurement gives the same optimal accuracy as a SWAP test on the two late specimens alone. A qubit helps through an overlapping-plane compression of the early pair. A qutrit retains the full symmetric training sector and attains the joint Helstrom optimum. If independent depolarization shrinks each early Bloch vector by $`r`$, the qutrit alone improves accuracy throughout $`3/7\lt r^2\le 3/5`$ as long as each test retains nonzero contrast.

For clean qutrit specimens, one carried qubit raises accuracy from $`2/3`$ to $`161/240`$. The gain of $`1/240`$ is attained by a finite instrument using coordinate-square planes, and no two-level receiver can gain more than $`1/120`$. [Qutrit construction and bound](science/qutrit-two-level.md)

For a different qutrit source, the same instrument-and-conditional-test method improves exchange-sector parity readout. [Werner-Parity-Readout](https://github.com/GoGoKo699/Werner-Parity-Readout)

## Run the measurement

1. Measure the exchange symmetry of the labeled training pair. Remember which sector occurred. For the qutrit protocol, store the symmetric-sector state in a three-level memory. For the qubit protocol, compress it into one of three overlapping two-dimensional planes and record the plane index. Discard the state on an antisymmetric training outcome.
2. When the test pair arrives, measure its exchange symmetry. Report **different** if it is antisymmetric.
3. If both pairs were symmetric, test for the spin-zero vector across the retained qutrit and the late triplet. For a qubit memory, use the maximally entangled test on the recorded plane. Report **different** on a match when the corresponding gain is positive. Report **same** on the remaining outcomes.

This uses two early and two late specimens and always returns a bit. All measurement operators are known without knowing the prototypes. The [resource account](science/resources.md) tracks storage, measurements and gate-model scope.

## Read the science

- [The prediction experiment](science/model.md) fixes the independent-label sampling and the training boundary.
- [The Bayes measurement](science/haar-decision.md) gives the exact joint advantage $`(d-1)/(24(d+1))`$ for prototypes of dimension $`d`$ and proves the classical limit.
- [Memory bounds and protocols](science/memory.md) show that exact optimality requires $`d(d+1)/2`$ retained levels. They also give matching-order memory costs for recovering a fixed positive fraction of the gain as $`d`$ increases.
- [Depolarized specimens](science/noise.md) gives the exact qubit-memory frontier and the noise threshold at general dimension.
- [Prior work](references/RELATED_WORK.md) compares parity prediction with single-label learning, known-prototype comparison and retained quantum references.

## Learn and reproduce

Follow the [30 milestones](learning/MILESTONES.md), the [bridge to Watrous](learning/WATROUS_BRIDGE.md), or the [worked four-qubit tutorial](learning/TUTORIAL.md). Use the [verification guide](verification/README.md) to reproduce the exact small-matrix checks.

## Scope

The claims concern Bayesian accuracy for a fixed four-specimen experiment. The quantum-memory budget counts Hilbert-space dimension across the delay, including any persistent quantum ancillas. The measurements are ideal state-independent joint operations. The [proofs](science/README.md) account for finite memory and independent depolarization within this model.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
