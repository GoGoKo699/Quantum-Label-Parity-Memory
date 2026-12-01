# The Bayes measurement

Let $`D_j=\binom{d+j-1}{j}`$ and let $`S_X`$ be the projector onto the symmetric space of the listed registers, with identities on the other registers. The same-label and different-label hypotheses have equal prior. Their normalized density difference is

```math
\begin{aligned}
\Delta&=\rho_{\mathrm{same}}-\rho_{\mathrm{different}}\\
&=\frac{S_{ACD}+S_{BCD}}{2dD_3}
 -\frac{S_{AC}S_{BD}+S_{AD}S_{BC}}{2D_2^2}.
\end{aligned}
```

For example, the assignment $`00`$ uses a third Haar moment on $`A,C,D`$ and a first moment on $`B`$. The assignment $`01`$ uses independent second moments on $`A,C`$ and $`B,D`$. The Haar identity $`\mathbb E P_a^{\otimes j}=S/D_j`$ gives the formula. For an effect $`E`$ returning **different**, the success probability is $`(1-\operatorname{Tr}(E\Delta))/2`$. With an unrestricted joint measurement, choose $`E`$ to include the negative eigenspaces of $`\Delta`$.

## Symmetry sectors

The training swap and test swap commute with $`\Delta`$. The test-antisymmetric sector has no support under **same**, so always return **different** there. On the test-symmetric sector the spectra below follow from Schur–Weyl duality. A sector whose Young diagram has too many rows for $`d`$ is absent. The two middle columns give the scalar compressions of the respective pairs of symmetrizers after division by two.

| Training sector | Diagram | Same numerator | Different numerator |
|---|---|---:|---:|
| Symmetric | (4) | 1 | 1 |
| Symmetric | (31) | 1/3 | 0 |
| Symmetric | (22) | 0 | 1/4 |
| Antisymmetric | (31) | 2/3 | 1/2 |
| Antisymmetric | (211) | 0 | 0 |

Here is a permutation calculation of the table. The dimensions of the training/test swap eigenspaces in each permutation representation follow by simultaneous projection under $`(AB),(CD)`$. Each listed type has multiplicity one for its pair of swap signs. On (4) every permutation acts trivially. On (31) use the sum-zero subspace of $`\mathbb R^4`$ with coordinates $`A,B,C,D`$. Its training/test symmetric line has unit vector $`(1,1,-1,-1)/2`$, and its antisymmetric/symmetric line has unit vector $`(1,-1,0,0)/\sqrt 2`$. The fixed line for permutations of $`A,C,D`$ has unit vector $`(1,-3,1,1)/\sqrt{12}`$. Squared overlaps give $`1/3`$ and $`2/3`$. The fixed line for swaps $`(AC),(BD)`$ has unit vector $`(1,-1,1,-1)/2`$, giving $`0`$ and $`1/2`$. The other symmetrizers give the same squared overlaps by training or test interchange. On (22) use the sum-zero representation on the three pair matchings. A triple permutes all three matchings and has no fixed vector in that plane. Distinct pair-matchings have fixed lines with squared overlap $`1/4`$. On (211) use the sign twist of the sum-zero representation on the four slots. It has neither a triple-invariant line nor a common fixed line for the two disjoint swaps in the different numerator.

The resulting eigenvalues in the symmetric/symmetric block are

```math
a_4=\frac{1}{dD_3}-\frac{1}{D_2^2},
\qquad a_{31}=\frac{1}{3dD_3},
\qquad -b=-\frac{1}{4D_2^2}.
```

Both $`a_4,a_{31}`$ are positive for $`d\ge2`$, and $`a_{31}\ge b`$. In the training-antisymmetric/test-symmetric block the nonzero eigenvalue is $`2/(3dD_3)-1/(2D_2^2)>0`$. The additional negative block (22) has rank $`M=d^2(d^2-1)/12`$ by the hook-content formula. Equivalently, it is the symmetric sector of the **pair exchange** on $`\mathrm{Sym}^2(\mathbb C^d)^{\otimes 2}`$ after subtracting the fully symmetric four-register space. This gives $`M=D_2(D_2+1)/2-D_4`$ directly.

The blind SWAP test projects onto test symmetry and returns **different** on the antisymmetric outcome. Its success is $`P_{\mathrm{swap}}=3/4-1/(4d)`$, because two different independent Haar draws average to $`I/d^2`$ while two copies of a single draw are symmetric. The negative (22) block adds $`b M/2`$. Thus

```math
P_\infty=\frac34-\frac1{4d}+\frac{d-1}{24(d+1)}.
```

## Why a classical record cannot help

Because $`\Delta`$ is block diagonal in both pair swaps, the early instrument and the late decision can both begin by reading the corresponding symmetry sector. For a classical training record it suffices to prove that $`\Delta`$ has nonnegative expectation on all product vectors across training and test in the test-symmetric sector. This gives a nonnegative conditional density difference there, for every early outcome, even for a collective training POVM. The test-antisymmetric conditional difference is already nonpositive. Thus every classical training record yields the same optimal decision rule by test symmetry.

The training-antisymmetric block is already positive semidefinite on test symmetry. In the symmetric/symmetric block, use normalized vectors $`u,v\in\mathrm{Sym}^2(\mathbb C^d)`$. Set $`s=|\langle u,v\rangle|^2`$ and $`t=\operatorname{Tr}(\rho_u\rho_v)`$ for the one-body marginals. Each triple symmetrizer has expectation $`(1+2t)/3`$: the transpositions and the 3-cycles reduce to the same training/test swap expectation when the two test slots are symmetric. Each pair of symmetrizers has expectation $`(1+2t+s)/4`$, as the double swap exchanges the two pairs. Consequently the sign of the product-vector expectation of $`\Delta`$ is the sign of

```math
d+2dt-(d+2)s\ge d(1-s)\ge 0.
```

The first inequality uses $`s\le dt`$. Indeed, for the symmetric coefficient matrices $`U,V`$ of the pair vectors, $`s=|\operatorname{Tr}(U^\dagger V)|^2`$ and $`t=\|U^\dagger V\|_F^2`$. Matrix Cauchy–Schwarz against the $`d`$-dimensional identity gives the claim. Positive early effects are mixtures of such rank-one training effects. We conclude $`P_1=P_{\mathrm{swap}}`$.

[Prediction model](model.md) · [Memory bounds and protocols](memory.md) · [Finite verification](../verification/README.md)
