# From Watrous to quantum label parity

Two sources prepare unknown pure states. You receive one labeled specimen from each source now and two unlabeled specimens later. The goal is to tell whether the two late specimens carry the same source label. The experiment varies only the information carried from training to testing.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, April 2018. Section and theorem numbers refer to the author's January 2018 prepublication manuscript. Use the [author's chapter index](https://cs.uwaterloo.ca/~watrous/TQI/) and [manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf).

## Targeted reading

| Topic | Watrous manuscript | Use in this project |
|---|---|---|
| States and reductions | [§§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=4) | Represent copies by tensor products and find the query marginal by tracing out training. |
| Channels and Kraus operators | [§§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) | Describe an early instrument with a bounded quantum output and pull a late effect back through each branch. |
| Depolarization | [§2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=34) | Mix the identity with the completely depolarizing channel separately on training and query inputs. |
| POVMs | [§§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) | Turn a different-label effect and its complement into a complete decision. |
| Binary discrimination | [§3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) | Find the unrestricted success from a weighted Hermitian difference and its spectral projectors. |
| Permutations and symmetry | [§§7.1.1–7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf#page=2) | Construct symmetric projectors, count their dimensions, and use permutations to decompose an invariant operator. Proposition 7.1 and Corollary 7.3 give the projector and its dimension. |
| Haar measure and averaging | [§7.2.1, Theorem 7.22 and Lemma 7.24](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf#page=26) | Turn a uniform pure-state prior into the normalized projector onto the symmetric tensor power. |

## Translate the notation

| Watrous | Here |
|---|---|
| A state space $`\mathcal{X}`$ and a pure-state density operator $`uu^*`$ | A specimen has space $`\mathbb{C}^d`$. The project places copies of two such prototype states in registers $`A,B,C,D`$. |
| Permutation operator $`W_\pi`$ and the projector onto the symmetric tensor power | A SWAP is a transposition. The projector $`S_J`$ averages permutations of the positions in $`J`$, acting as the identity on the other positions. |
| The dimension of the symmetric $`j`$-copy space | $`D_j=\binom{d+j-1}{j}`$. The moment of one prototype repeated $`j`$ times is $`S_J/D_j`$. |
| Weighted difference in binary discrimination | The project uses $`\Delta=\rho_{\mathrm{same}}-\rho_{\mathrm{different}}`$. The priors are $`1/2`$, so the weight enters the success formula as a separate factor of $`1/2`$. |
| The Kraus representation of a completely positive map | $`K_j`$ describes an early branch from training to a $`k`$-dimensional memory. The late different-label effect $`F_j`$ acts on that memory and the two queries. |

## Keep two levels of qutrit training

Use the symmetric-space and averaging results in [Watrous §§7.1–7.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) to connect one coordinate-square plane to a complete instrument. Use the conditional Helstrom test from Theorem 3.4 and compare its negative spectral mass with the two partial-trace bounds for arbitrary planes. [Qutrit two-level carry](../science/qutrit-two-level.md)

## Build the four-register decision

Use different moments for the two source-label conditions. If both tests come from the source that supplied $`A`$, then $`A,C,D`$ share one Haar direction. Their moment is $`S_{ACD}/D_3`$, while the independently drawn specimen $`B`$ averages to $`I/d`$. If the tests come from different sources, the repeated positions form two independent pairs, for example $`AC`$ and $`BD`$. Swap the assignments to account for the second equally likely pattern in each case. The [Haar decision proof](../science/haar-decision.md) derives the resulting operators and their exchange sectors.

Watrous's discrimination theorem gives the optimal measurement with access to all four registers. Here the memory timing restricts the measurement. For a given collection of early Kraus operators and late effects, the decision on the original four registers has effect

```math
E=\sum_j (K_j^*\otimes I)F_j(K_j\otimes I).
```

If the early output is classical, these contributions factor across the training and query registers. The project bounds their value using positivity on product vectors in the query-symmetric block. A quantum output can retain correlations within a branch. The [memory proof](../science/memory.md) examines which dimensions are sufficient and shows why exact optimality forces each nonzero branch on the symmetric training sector to preserve the full sector.

These two additional steps explain the result. The project first locates the negative decision sector hidden within the symmetric query sector. It then distinguishes which readouts of that sector are feasible after the time boundary. Depolarization changes the sign tests differently for two-level and three-level memories. [Noisy decision proof](../science/noise.md)

The [worked qubit example](TUTORIAL.md) applies the reasoning to one run and computes all three clean success values. The [30-milestone map](MILESTONES.md) connects the example to the general-dimension argument and resource account.
