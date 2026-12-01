# Related work

Quantum Label Parity Memory studies a minimum-error decision about two independently drawn labels. The two unknown prototypes are sampled from Haar measure and supplied through one early labeled specimen each. Both test specimens arrive after the training stage. The resource is the dimension of the quantum system retained across that boundary, with an unrestricted classical record. [Model](../science/model.md)

| Prior result | Inputs and objective | Relevance to label parity |
| --- | --- | --- |
| [Sentís, Calsamiglia, Muñoz-Tapia and Bagan, *Quantum learning without quantum memory*](https://doi.org/10.1038/srep00708) | Balanced pure-qubit training with equal numbers of labeled examples from two sources, followed by classification of one test. A classical training record attains the optimal programmable error in this setting. | The single-test memory equivalence is the benchmark. Reusing its record allows repeated individual predictions. The parity score depends on the joint distribution of their errors. |
| [Bergou, Bužek, Feldman, Herzog and Hillery, *Programmable quantum-state discriminators with simple programs*](https://doi.org/10.1103/PhysRevA.73.062334) | One specimen of each unknown program state and one test belonging to one of the programs. The objectives are minimum-error and unambiguous discrimination. | The three-register programmer supplies the one-label analogue of the early training interface. The pair-parity hypotheses average four label assignments on four registers. |
| [He and Bergou, *Programmable unknown quantum-state discriminators with multiple copies of program and data*](https://doi.org/10.1103/PhysRevA.75.032316) | The data register contains multiple copies of one unknown state, guaranteed to be one of the two programs. The Jordan-basis construction solves a single membership decision. | The data copies share one latent label. In the parity experiment the two labels are independent, and the different-label hypothesis is essential. |
| [Barnett, Chefles and Jex, *Comparison of two unknown pure quantum states*](https://doi.org/10.1016/S0375-9601(02)01602-X) | Universal unambiguous comparison of two unknown pure states, as well as comparison when the possibilities belong to a known pair. | The antisymmetric test supplies the query-only measurement. Its minimum-error accuracy for the present balanced Haar prior follows from the two averaged states below. |
| [Hayashi, Hashimoto and Horibe, *Quantum-state comparison and discrimination*](https://doi.org/10.1103/PhysRevA.97.052323) | The two possible pure states are known. For an equally likely binary source, separate discrimination is optimal for minimum-error comparison. The paper also treats comparison with an error margin. | This gives the stronger-information benchmark. The same measurement requires the prototype-dependent sign operator described below. |
| [An, *Exponential Advantage of Quantum over Classical References in Leakage Detection*](https://arxiv.org/abs/2609.36541) | Coherent reference specimens versus measurement-first references for detection of leakage from an unknown subspace, with false-alarm constraints. | A related distinction between coherent and classical references. The task measures the number of reference specimens required for leakage detection. Here the specimen count is fixed and the resource is retained dimension. |

## Which reductions preserve the task?

**Classify each test and compare the guesses.** If the two individual errors are events $`E_1,E_2`$, parity is correct with probability

```math
1-\Pr(E_1)-\Pr(E_2)+2\Pr(E_1\cap E_2).
```

The one-test equivalence specifies the optimum marginal error. The joint term is a separate optimization, and the common hidden prototypes and shared training record can correlate the errors. The current arXiv version of Sentís et al. treats robustness and reuse of the record for one-test classification. The parity [decision proof](../science/haar-decision.md) computes the joint optimum and the ceiling over all early training POVMs, including records used by a decoder that measures both tests together. [Sentís et al., current arXiv version](https://arxiv.org/abs/1208.0663)

**Compare when the prototypes are known.** For fixed known density operators $`P_0,P_1`$ and independent fair labels, the difference between the normalized same- and different-label states is

```math
\omega_{\rm same}-\omega_{\rm diff}
=\tfrac12(P_0-P_1)\otimes(P_0-P_1).
```

The sign on the joint space is the product of the two individual signs, with arbitrary tie decisions on the kernel. This explains the known-state minimum-error result. For fixed pure prototypes it gives accuracy $`1-\mathrm{Tr}(P_0P_1)/2`$, or $`1-1/(2d)`$ averaged over the Haar draw. In the delayed-training model, even after a classical training outcome, the relevant operator uses the posterior average of the tensor square. A product of posterior mean differences generally gives a different operator. With coherent training, each tensor square is weighted by the actual reference states before averaging, and the sign acts jointly on the references and the tests. The [calculation](../science/haar-decision.md) distinguishes these information assumptions. [Hayashi, Hashimoto and Horibe](https://doi.org/10.1103/PhysRevA.97.052323)

**Compare the tests alone.** Averaging over the hidden prototypes gives $`S_{CD}/D_2`$ for equal labels and $`I/d^2`$ for different labels, where $`S_{CD}`$ projects onto the symmetric subspace and $`D_2=d(d+1)/2`$. The Helstrom sign is the SWAP sign, giving success $`3/4-1/(4d)`$. The additional result here is that the same success is optimal even after an arbitrary early classical training measurement. With coherent references, the extra decision sector is the $`(2,2)`$ component inside the product of the two symmetric pairs. Haar moment identities and minimum-error state discrimination are standard ingredients. [Harrow, *The Church of the Symmetric Subspace*](https://arxiv.org/abs/1308.6595) · [Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/)

## Related repository models

- Class Imbalance changes the prior of one late label with balanced training. Its multiple-copy variant repeats that one label. The label-parity experiment keeps balanced priors and evaluates two independent label draws. [Quantum-Learning-Class-Imbalance](https://github.com/GoGoKo699/Quantum-Learning-Class-Imbalance/blob/3349110fa9ac16fc8c57b9f7e369a10351766db7/science/model.md)
- Reference Identification receives a block of copies with one shared index and returns that index. Its training-then-test interface and Haar moments are shared with this project. [Quantum-Reference-Identification](https://github.com/GoGoKo699/Quantum-Reference-Identification/blob/0cde9148ccd366266ba876c07ab3b6dabe40e7c6/science/model.md)
- Learning Under Drift predicts each observation before the next arrival in an unlabeled stream. Its parametrization concerns the persistent signal's refresh probability and includes a maximally mixed background. [Quantum-Learning-Under-Drift](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/2c0131e308fec54358bd5b646b69b444f4413905/README.md)
- The overlapping coordinate-window instrument is an established construction in Entanglement-Assisted SWAP Test. Here the construction compresses the reference triplet across time and the late measurement tests the corresponding entangled vector. The earlier protocol uses a shared entangled pair to implement a distributed SWAP outcome law on Werner inputs. [Entanglement-Assisted-Swap-Test](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test/blob/73835519e229350df0cc20b4fe5d591635878554/README.md)
