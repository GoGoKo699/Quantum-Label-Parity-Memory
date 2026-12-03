# Project understanding map

This project uses 12 background milestones and 18 research milestones. The first phase moves from physical copies and binary measurements to the four-specimen model with a time boundary. The second phase follows the sector that changes the decision, the memory needed to measure it, and the amount of that advantage that survives noise or smaller memories.

Use the [Watrous bridge](WATROUS_BRIDGE.md) for the supporting textbook sections and the [worked example](TUTORIAL.md) to run the reasoning for qubit inputs. The linked scientific accounts give the exact theorem statements and proofs.

| Milestones | Progression |
|---|---|
| [M01](#m01-four-physical-specimens)–[M05](#m05-testing-the-sign-of-a-hermitian-operator) | Specimens, label pairs, and binary decisions |
| [M06](#m06-swap-and-pair-symmetry)–[M12](#m12-the-complete-model) | Exchange sectors, Haar moments, and the memory boundary |
| [M13](#m13-which-prototype-appears-where)–[M19](#m19-positivity-on-product-directions) | Averaged hypotheses, coherent gain, and the classical ceiling |
| [M20](#m20-the-geometric-obstruction-to-exact-compression)–[M25](#m25-clean-qubit-outcomes) | The exact memory threshold and the qubit-memory construction |
| [M26](#m26-noise-in-the-difference-operator)–[M30](#m30-the-whole-parity-learning-result) | Noise, smaller memories, verification, and synthesis |

## Phase I · Background and preliminaries

### M01 Four physical specimens

**Central question.** What is supplied in one run?

**Understanding target.** Distinguish the two labeled training specimens from the two unlabeled tests. A specimen supplies a state of a register, while a label is classical side information.

**Dependencies.** None within this map.

**Conceptual connection.** The unknown prototypes underlie all four preparations. The learner has one early physical copy from each class.

**Sources.** [Model](../science/model.md) · [States and reductions](WATROUS_BRIDGE.md#targeted-reading).

### M02 Two preparations from the same prototype

**Central question.** What does independence mean when preparations share a latent state?

**Understanding target.** Explain why identical pure preparations are a tensor product conditional on their prototype, and why averaging over the shared prototype can correlate the resulting registers.

**Dependencies.** M01.

**Conceptual connection.** The same-label hypothesis creates a shared dependence between registers even though the preparations are independent given their source.

**Sources.** [Model](../science/model.md) · [States and reductions](WATROUS_BRIDGE.md#targeted-reading).

### M03 A parity decision

**Central question.** How can two fair tests yield a single fair binary decision?

**Understanding target.** List the four equally likely label pairs and group them by equality. Explain why the hypotheses also average over the prototypes.

**Dependencies.** M01–M02.

**Conceptual connection.** The hypothesis is the parity of the two labels. Resolving an individual label is a different decision problem.

**Sources.** [Model](../science/model.md) · [Binary discrimination](WATROUS_BRIDGE.md#targeted-reading).

### M04 Effects and success probability

**Central question.** How does one measurement effect define the decision?

**Understanding target.** Use the Born rule with a different-label effect and its complement. Derive the linear contribution of the difference of the two averaged density operators to success.

**Dependencies.** M03.

**Conceptual connection.** The sign convention for the operator difference determines which eigenspaces vote different.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [POVMs](WATROUS_BRIDGE.md#targeted-reading).

### M05 Testing the sign of a Hermitian operator

**Central question.** Why does the unrestricted measurement select the negative spectral subspace?

**Understanding target.** Use the bounds on a measurement effect in an eigenbasis of the difference operator. Identify where the decision is forced and where a zero eigenvalue permits either choice.

**Dependencies.** M04.

**Conceptual connection.** For exact saturation on a block with no zeros, the optimum specifies a sharp projector rather than only a success value.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Binary discrimination](WATROUS_BRIDGE.md#targeted-reading).

### M06 SWAP and pair symmetry

**Central question.** What information can exchanging two specimens reveal?

**Understanding target.** Compute the symmetric and antisymmetric projectors from the exchange operator. Show why two copies of one pure state have no antisymmetric component.

**Dependencies.** M01–M02, M04.

**Conceptual connection.** A query can conclusively point to different labels when it lands in the clean antisymmetric sector.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Permutations and symmetry](WATROUS_BRIDGE.md#targeted-reading).

### M07 Symmetric subspaces of repeated copies

**Central question.** How many dimensions are available to a symmetric group of specimens?

**Understanding target.** Count the occupation-pattern basis for the symmetric tensor power and write the projector as an average of permutations.

**Dependencies.** M06.

**Conceptual connection.** The two-copy count determines the eventual memory size. The three-copy projector accounts for a prototype supplying training and both tests.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Permutations and symmetry](WATROUS_BRIDGE.md#targeted-reading).

### M08 Haar moments

**Central question.** How does an unknown direction give a calculable density operator?

**Understanding target.** Connect a uniform unitary acting on a fixed unit vector to the Haar pure-state ensemble. Identify the average of its tensor power as the normalized symmetric projector.

**Dependencies.** M02, M07.

**Conceptual connection.** Use one moment per independent prototype and keep repeated occurrences of the same prototype in that moment.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Haar measure and averaging](WATROUS_BRIDGE.md#targeted-reading).

### M09 Memory at the time boundary

**Central question.** What property distinguishes a classical record, a qubit, and a qutrit?

**Understanding target.** Define retained dimension as the dimension of the quantum register crossing the time boundary. Explain how the outcome of an early instrument can also control a late joint measurement.

**Dependencies.** M01, M04.

**Conceptual connection.** An unlimited classical record can distinguish early branches. A retained quantum system can additionally preserve coherence within one branch.

**Sources.** [Model](../science/model.md) · [Channels and Kraus operators](WATROUS_BRIDGE.md#targeted-reading).

### M10 Pulling a late effect back through training

**Central question.** How can a time-ordered strategy be compared with a four-specimen measurement?

**Understanding target.** Represent an early branch by an operator, then pull the late effect back by its adjoint. Explain why the effect is positive and why the sum is bounded by identity.

**Dependencies.** M04, M09.

**Conceptual connection.** The unrestricted Helstrom measurement serves as a ceiling. Sequential attainability depends on which effects the allowed memory size can realize.

**Sources.** [Memory limits and protocols](../science/memory.md) · [Channels and Kraus operators](WATROUS_BRIDGE.md#targeted-reading).

### M11 Noise as an input channel

**Central question.** What is changed by depolarizing a training or query specimen?

**Understanding target.** Express local depolarization as a mixture of the identity and an output of the maximally mixed state. Keep the early and late shrinkages separate.

**Dependencies.** M02, M09.

**Conceptual connection.** Training noise changes the value of retained correlations. Query noise can also weaken the query-only comparison.

**Sources.** [Noisy decision](../science/noise.md) · [Depolarization](WATROUS_BRIDGE.md#targeted-reading).

### M12 The complete model

**Central question.** Which resources are varied, and which copies and decisions are fixed?

**Understanding target.** State the arrival order, priors, specimen counts, arbitrary classical record, quantum memory dimension, and single parity decision. Identify the accuracy as a Bayesian average.

**Dependencies.** M01–M11.

**Conceptual connection.** The fixed input ensemble and decision make changes in success interpretable as effects of the memory budget.

**Sources.** [Model](../science/model.md).

## Phase II · Narrative and innovation

### M13 Which prototype appears where

**Central question.** How do the four label patterns build the two averaged hypotheses?

**Understanding target.** Match the same-label patterns to a three-copy moment and a one-copy moment. Match the different-label patterns to two independent two-copy moments in the correct positions.

**Dependencies.** M08, M12.

**Conceptual connection.** The two hypotheses differ in which registers exchange coherently through the common hidden prototype.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Haar measure and averaging](WATROUS_BRIDGE.md#targeted-reading).

### M14 Symmetries of the hypothesis difference

**Central question.** Why can each pair's exchange sector be measured before a finer decision?

**Understanding target.** Show that exchanging the two training positions or the two query positions leaves the hypotheses invariant after averaging. Use the commuting projectors to split the decision operator into blocks.

**Dependencies.** M06, M13.

**Conceptual connection.** The four-register decision can use the training exchange sector as a classical flag and restrict coherent processing to a smaller block.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Permutations and symmetry](WATROUS_BRIDGE.md#targeted-reading).

### M15 The late-only baseline

**Central question.** What does the query SWAP rule achieve with no training access?

**Understanding target.** Find the two late marginal states. Use the probability of an antisymmetric result under different labels to compute the clean success $`3/4-1/(4d)`$.

**Dependencies.** M05–M08, M13.

**Conceptual connection.** This is a complete binary strategy. Query-symmetric outcomes still include different-label instances.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Binary discrimination](WATROUS_BRIDGE.md#targeted-reading).

### M16 The decisive symmetric block

**Central question.** Which sector inside two symmetric pairs gives further evidence for different labels?

**Understanding target.** Distinguish full four-copy symmetry, antisymmetry under exchange of the two pairs, and the remaining pair-symmetric sector $`(22)`$. Identify the negative sign of the difference only on $`(22)`$ within the symmetric-query block.

**Dependencies.** M05, M07, M14.

**Conceptual connection.** The extra coherent measurement refines a query-symmetric outcome using the training pair jointly with the queries.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Permutations and symmetry](WATROUS_BRIDGE.md#targeted-reading).

### M17 The unrestricted gain

**Central question.** How much does the extra projector improve accuracy?

**Understanding target.** Multiply the negative eigenvalue magnitude in $`(22)`$ by its multiplicity and the equal prior weight. Recover the coherent gain $`(d-1)/[24(d+1)]`$.

**Dependencies.** M05, M15–M16.

**Conceptual connection.** The gain is a trace contribution from a particular joint sector and stays finite as the prototype dimension grows.

**Sources.** [Haar hypotheses and decision](../science/haar-decision.md) · [Binary discrimination](WATROUS_BRIDGE.md#targeted-reading).

### M18 Conditional decisions with a classical record

**Central question.** What can a general training measurement change about the late effect?

**Understanding target.** Write a different-label decision as a sum of positive product effects built from the early outcome effect and the corresponding late decision. Include collective training measurements and arbitrary classical conditioning.

**Dependencies.** M09–M10, M14.

**Conceptual connection.** The memory-one ceiling must hold for every such strategy, including direct label-relevant measurements with no intermediate state estimate.

**Sources.** [Memory limits and protocols](../science/memory.md) · [POVMs](WATROUS_BRIDGE.md#targeted-reading).

### M19 Positivity on product directions

**Central question.** Why is the negative symmetric-pair sector invisible as a decision advantage to a classical record?

**Understanding target.** Use the overlap of two symmetric pair vectors and their single-register reductions to establish nonnegative product expectations in the symmetric-query block. Connect this inequality to the ceiling on every classical early record.

**Dependencies.** M16, M18.

**Conceptual connection.** A Hermitian block can have a negative joint eigenvalue while staying nonnegative on every product direction across the arrival boundary.

**Sources.** [Classical ceiling](../science/haar-decision.md#why-a-classical-record-cannot-help) · [States and reductions](WATROUS_BRIDGE.md#targeted-reading).

### M20 The geometric obstruction to exact compression

**Central question.** What does reproducing a sharp joint projector require of every early branch?

**Understanding target.** Use equality in the blockwise spectral decision to show that each branch must keep the images of the negative sector and its complement orthogonal. Connect this to commutation by the branch's squared singular-value operator.

**Dependencies.** M05, M10, M16.

**Conceptual connection.** Exact success imposes an operator condition on each branch. The number of classical labels does not remove that condition.

**Sources.** [Memory limits and protocols](../science/memory.md) · [Channels and Kraus operators](WATROUS_BRIDGE.md#targeted-reading).

### M21 Testing the obstruction on two-planes

**Central question.** How does a family of rank-three vectors force a large memory?

**Understanding target.** Use a vector from each two-dimensional input plane whose Schmidt support is the plane's full symmetric square. Show how preservation of every such square forces a scalar branch operator on the full symmetric pair.

**Dependencies.** M07, M20.

**Conceptual connection.** Every nonzero branch of a perfect implementation has rank $`d(d+1)/2`$ on the relevant training block.

**Sources.** [Memory limits and protocols](../science/memory.md).

### M22 Storing exactly the required sector

**Central question.** How can the memory attain the unrestricted measurement?

**Understanding target.** Record the early exchange sector and retain the training pair coherently only on the symmetric branch. At query time, combine the exchange flags with the joint $`(22)`$ test when both pairs are symmetric.

**Dependencies.** M14–M17, M21.

**Conceptual connection.** The symmetric subspace is an achievable encoding and a necessary memory dimension for exact optimality.

**Sources.** [Memory limits and protocols](../science/memory.md).

### M23 The exact qubit-memory instrument

**Central question.** What can one retained qubit extract from a symmetric two-qubit training pair?

**Understanding target.** Track the branch label through a three-plane instrument on the triplet. Use the corresponding late query plane and the maximally entangled test within it.

**Dependencies.** M10, M16, M22.

**Conceptual connection.** The interval between classical and unrestricted performance contains an attainable intermediate value.

**Sources.** [Memory limits and protocols](../science/memory.md).

### M24 Why another qubit strategy cannot do better

**Central question.** Where does the optimality of the three-plane protocol come from?

**Understanding target.** Bound each rank-two branch's possible negative eigenvalue by the product of its two singular values. Sum the trace bounds over the branches and identify how the equal-weight plane instrument reaches equality.

**Dependencies.** M20, M23.

**Conceptual connection.** For qubit prototypes, the result is a memory frontier with exact values at dimensions one, two and three.

**Sources.** [Memory limits and protocols](../science/memory.md) · [Channels and Kraus operators](WATROUS_BRIDGE.md#targeted-reading).

### M25 Clean qubit outcomes

**Central question.** How do the three memory sizes compare on the same four specimens?

**Understanding target.** Reconcile the SWAP baseline $`5/8`$, the qubit-memory optimum $`61/96`$, and the qutrit-memory optimum $`23/36`$ using the separate gains above the same baseline.

**Dependencies.** M15, M17, M22–M24.

**Conceptual connection.** Success gains price coherent storage while holding the physical input and returned bit fixed.

**Sources.** [Memory limits and protocols](../science/memory.md).

### M26 Noise in the difference operator

**Central question.** Why do the early and late shrinkages enter the qubit result differently?

**Understanding target.** Track the dependence of the averaged difference on the two query Bloch vectors and the remaining training correlations. Interpret the overall late shrinkage factor and the moving sign in the triplet block.

**Dependencies.** M11, M13, M16, M24.

**Conceptual connection.** A noise threshold is a spectral crossing relevant to the accessible memory, while an overall factor scales every gain.

**Sources.** [Noisy decision](../science/noise.md) · [Depolarization](WATROUS_BRIDGE.md#targeted-reading).

### M27 The qutrit-only noise window

**Central question.** At which early noise strengths does a qutrit help while a qubit cannot?

**Understanding target.** Compare the onsets at squared training shrinkage $`3/7`$ and $`3/5`$. Evaluate the case $`r^2=1/2`$ with clean queries, including the classical and qubit baselines and the positive qutrit gain.

**Dependencies.** M25–M26.

**Conceptual connection.** The exact clean hierarchy has an operational separation that survives independent noise on the input specimens.

**Sources.** [Noisy decision](../science/noise.md).

### M28 Keeping part of the advantage

**Central question.** What can a smaller memory guarantee in higher dimension?

**Understanding target.** Follow a smaller-subspace branch and its matched late query test. Compare its guaranteed fraction of the coherent gain with the converse obtained by taking the partial trace of a swap-sector projector on each branch's support.

**Dependencies.** M17, M21–M24.

**Conceptual connection.** For $`3\le k\le D_2`$ and a positive unrestricted gain, a $`k`$-dimensional memory retains a fraction of that gain of order $`k/d^2`$. The exact attainment threshold gives the endpoint of this tradeoff.

**Sources.** [Memory limits and protocols](../science/memory.md).

### M29 What the finite checks reproduce

**Central question.** How can a reader verify which sector supplies each number?

**Understanding target.** Rebuild the averaged hypotheses from explicit tensor permutations and compare their spectra and block traces with the formulas. For the smallest dimension, connect the plane compression to the reported qubit-memory success and noise onsets.

**Dependencies.** M13, M16–M17, M24–M27.

**Conceptual connection.** An exact computation checks the small matrices. The operator inequalities and symmetry argument are what yield the general theorems.

**Sources.** [Verification](../verification/README.md).

### M30 The whole parity-learning result

**Central question.** What do the clean limit, smaller protocols, and noisy window establish together?

**Understanding target.** Tell the story from Haar label pairing and query SWAP to the negative joint sector, its bounded-memory realization, and the exact resource obstruction. State the assumptions and distinguish exact attainment from approximate performance.

**Dependencies.** M12, M15, M17, M19, M22, M25, M27–M29.

**Conceptual connection.** The project isolates the coherence needed for a parity decision under a fixed copy and timing model. For qutrits, complete the coordinate-square plane into a finite instrument and compare its negative spectral mass with the unrestricted bound.

**Sources.** [Resource account](../science/resources.md) · [Qutrit two-level carry](../science/qutrit-two-level.md).
