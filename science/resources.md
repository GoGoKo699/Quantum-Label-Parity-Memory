# Specimens, storage and measurement

The inputs are four physical specimens of known dimension. The prototypes themselves are unknown. The learners use known operations on the specimens and fresh local ancillas. They consume one training pair and one test pair per decision.

## Storage across the delay

| Strategy | Retained quantum storage | Retained classical data |
|---|---|---|
| Query SWAP | None | None |
| Optimal qubit-memory learner for qubit prototypes | One two-level register | Training symmetry and a plane index when symmetric |
| Exact joint optimum in dimension $`d`$ | $`D_2=d(d+1)/2`$ levels | Training symmetry |
| Window of dimension $`s`$ in the prototype space | $`s(s+1)/2`$ levels | Training symmetry and which window was used |

The dimension counts the support needed in a branch after conditioning on the classical record. A $`k`$-level memory embeds in $`\lceil\log_2 k\rceil`$ qubits. Extra workspace is used during processing and can be discarded before the delay. The unlimited-record converse charges all coherent systems crossing that boundary, including any ancilla entangled with the memory.

## The operations

The initial and late symmetry measurements are the binary projective measurements of pair exchange. They can be implemented with a fresh control and a controlled exchange of the two registers, with a control measurement in the X basis. The symmetric training register can be isometrically relabeled in a known basis. In the qubit case that basis is the three-dimensional triplet, with the three known rank-two coordinate-plane effects that sum to identity after weighting. The postmeasurement instrument retains the plane state and its classical index.

The extra joint test acts inside the symmetric training/test block. For a full memory it is the projector onto pair-exchange symmetry minus the fully symmetric four-specimen projector. The subtraction of projectors is a valid projector because the fully symmetric space is contained in the pair-exchange symmetric space. For the qubit memory, the extra test is a rank-one maximally entangled projector on the retained qubit and the selected subspace of the late triplet. The operator can be implemented by a known basis change followed by a subspace measurement. Failed subspace matches still return a label. There is no retry or discarded trial.

In the dimension-scaling construction, the window measurement has a finite implementation using a weighted mixture of coordinate and Fourier planes. A convex-hull argument also bounds how many planes an exact instrument needs. The proof gives the memory dimension and the accuracy. It leaves the number of gates, classical index length of a chosen realization, and the experimental cost of the window measurement open. The known transformations can be compiled at fixed finite dimension independently of either prototype. A compiled decision effect with operator-norm error at most $`\eta`$ changes average success by at most $`\eta`$, since the two density hypotheses have equal weights and trace norm one.

[Memory bounds](memory.md) · [Qubit readout and noise](noise.md)
