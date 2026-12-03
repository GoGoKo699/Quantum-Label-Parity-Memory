# How much quantum memory is needed?

Let $`P_k`$ be the best success probability when at most a $`k`$-dimensional quantum register survives training, along with an unrestricted classical record. The two late specimens arrive together. The cap applies to each classical branch, with no retained entanglement outside the register. Early and late processing may use fresh workspace. An early instrument can be refined to single Kraus operators because the decoder can ignore the additional classical labels.

Write $`T=\mathrm{Sym}^2(\mathbb C^d)`$ and $`D_2=\dim T=d(d+1)/2`$. Use $`\Delta=\rho_{\mathrm{same}}-\rho_{\mathrm{different}}`$ for the difference of the two normalized hypothesis states. Both priors are one half. Depolarization shrinks each early copy by $`r`$ and each late copy by $`q`$ independently. The early and late symmetric or antisymmetric flags can be measured freely because the averaged hypotheses commute with both pair swaps. The early flag is part of the classical record.

The query antisymmetric block favors “different,” and the query symmetric block favors “same” when the early pair is antisymmetric. Only the $`T\otimes T`$ block can improve on this query-only SWAP rule. Decompose it into the Schur sectors with diagrams $`(4),(31),(22)`$. In any regime with positive gain over SWAP, the difference on this block has the form

```math
H = a_4 P_{(4)}+a_{31}P_{(31)}-bP_{(22)},\qquad
a_4>0,\quad a_{31}\ge b>0.
```

Here $`b`$ includes the late factor $`q^2`$. In the clean case, $`a_4=2(d-1)b/(d+2)`$, $`a_{31}=2(d+1)b/(d+2)`$ and $`b=1/[d^2(d+1)^2]`$. The clean part receives a factor $`q^2r^2`$ under depolarization. The remaining terms from one or two completely depolarized early copies are positive semidefinite on the query symmetric block. They increase $`a_{31}`$ and decrease the magnitude $`b`$ of the negative eigenvalue, so the needed inequality persists.

For an early branch $`K:T\to\mathbb C^k`$, set $`H_K=(K\otimes I)H(K^\dagger\otimes I)`$. If $`N(X)=\mathrm{Tr}(-X)_+`$ is the sum of the absolute values of the negative eigenvalues of a Hermitian matrix, the gain of an instrument over SWAP is $`\frac12\sum_K N(H_K)`$. Each branch can select its own best late test. Integrals replace sums for continuous records. The full gain is

```math
G=P_\infty-P_1=\frac{b}{2}\dim P_{(22)},\qquad
\dim P_{(22)}=\frac{d^2(d^2-1)}{12}.
```

When $`G=0`$, SWAP already attains the unrestricted optimum and no quantum memory is required.

## Exact memory dimension for the unrestricted optimum

If $`G>0`$, attaining $`P_\infty`$ requires and permits $`k=D_2`$. To attain it, measure the early swap flag and retain the state in the symmetric branch. On that branch, test $`P_{(22)}`$ if the late pair is also symmetric.

For necessity, let $`E_K`$ be the late effect that decides “different” on branch $`K`$, restricted to $`T`$ on the query side. Since the signs of $`H`$ are strict, its optimal effect is uniquely $`P_{(22)}`$. Put $`L=K\otimes I`$. The effective late effect satisfies

```math
P_{(22)}=\sum_K L^\dagger E_K L,\qquad
I-P_{(22)}=\sum_K L^\dagger(I-E_K)L.
```

Each term is positive. For vectors in the orthogonal complement of $`P_{(22)}`$, the first identity forces $`E_K`$ to annihilate their images under $`L`$. For vectors in $`P_{(22)}`$, the second identity forces $`E_K`$ to be the identity on their images. Thus the image spaces are orthogonal, so $`K^\dagger K\otimes I`$ commutes with $`P_{(22)}`$. With a continuous record, applying the argument to a finite basis gives the same conclusion almost everywhere.

Take orthogonal unit vectors $`x,y`$ in $`\mathbb C^d`$, and put $`s=(x\otimes y+y\otimes x)/\sqrt2`$. The vector

```math
z=\frac{|xx\rangle|yy\rangle+|yy\rangle|xx\rangle-|s\rangle|s\rangle}{\sqrt3}
```

lies in $`P_{(22)}`$. It is symmetric under exchange of the two pairs and orthogonal to the completely symmetric four-copy space. In the weight sector containing two $`x`$ and two $`y`$ vectors, the completely symmetric vector has coefficients proportional to $`(1,1,2)`$ in the three indicated tensors. Both Schmidt supports of $`z`$ equal $`\mathrm{Sym}^2(\mathrm{span}\{x,y\})`$.

Write $`M=K^\dagger K`$. By commutation, $`(M\otimes I)z`$ still lies in $`P_{(22)}`$ and remains symmetric under pair exchange. Its right support lies in $`\mathrm{Sym}^2(\mathrm{span}\{x,y\})`$, so its left support must lie there as well. Thus $`M`$ preserves each such three-dimensional subspace. When $`d\ge3`$, given a unit vector $`x`$, choose $`y,z'`$ with $`x,y,z'`$ orthonormal. The subspaces for $`(x,y)`$ and $`(x,z')`$ intersect in the line spanned by $`x\otimes x`$. Hence each $`x\otimes x`$ is an eigenvector of $`M`$. Two such vectors with nonzero inner product have equal eigenvalues. Orthogonal choices can be connected through a vector overlapping both. The tensor squares span $`T`$, so $`M`$ is scalar. For $`d=2`$, the sector $`P_{(22)}`$ is one-dimensional and $`z`$ has full Schmidt rank, so invariance of its line under $`M\otimes I`$ directly implies that $`M`$ is scalar. Every nonzero Kraus operator of an optimal instrument therefore has rank $`D_2`$.

The optimum under a fixed cap is attained. Covariance reduces the full instrument optimization to one early operator.

```math
P_k-P_1=\frac{D_2}{2}
\max_{\substack{M\succeq0,\ \mathrm{Tr} M=1\\\mathrm{rank} M\le k}}
N\!\left[(\sqrt M\otimes I)H(\sqrt M\otimes I)\right].
```

To see the upper bound, polar-decompose each Kraus operator and scale its early operator to trace one. The value scales linearly with the original trace, and these traces sum to $`D_2`$. For the lower bound, conjugate a maximizing $`M`$ by the $`U(d)`$ action on $`T`$. The objective is constant along the orbit by common-unitary invariance of $`H`$. The orbit average of the operators is $`I_T/D_2`$, so the orbit scaled by $`D_2`$ defines a complete instrument. Carathéodory's theorem yields a finite instrument with at most $`D_2^2`$ outcomes because the operator orbit has fixed trace. The maximization is over a compact set with continuous objective. Thus every cap $`k\lt D_2`$ gives an optimum strictly below $`P_\infty`$ when $`G>0`$.

## General bounds below the memory threshold

Suppose $`G>0`$. For $`3\le k\le D_2`$, let $`s`$ be the largest integer with $`s(s+1)/2\le k`$. Then

```math
\frac{s(s-1)}{d(d-1)}
\le \frac{P_k-P_1}{G}
\le \min\left\{1,\frac{3(k+1)}{d(d-1)}\right\}.
```

The bounds match in order $`k/d^2`$ over the entire range $`3\le k\le D_2`$. The upper bound holds for $`k=2`$ as well. The classical positivity argument gives the query-only SWAP value at $`k=1`$.

### Compression onto a random subspace

Choose the uniform measure on the complex $`s`$-planes $`V\subseteq\mathbb C^d`$. With $`T_V=\mathrm{Sym}^2(V)`$, the early Kraus density projects onto $`T_V`$ and maps it isometrically into a memory of dimension $`s(s+1)/2`$. Its weight is

```math
\sqrt{\frac{D_2}{\dim T_V}}.
```

This defines one generalized measurement with $`V`$ as its outcome. The group average of the $`T_V`$ projectors is $`(\dim T_V/D_2)I_T`$ by irreducibility. A finite exact instrument can use a finite weighted collection of planes realizing this average. Such a collection exists by Carathéodory's theorem and uses at most $`D_2^2`$ planes because the projectors have fixed trace. It may be chosen once for each $`d,s`$, independently of the prototypes.

One explicit finite collection uses coordinate and Fourier subspaces. With weight $`1/(d+1)`$, take a uniform coordinate $`s`$-plane. With weight $`d/(d+1)`$, take the span of the first $`s`$ columns of the discrete Fourier matrix after a uniform coordinate permutation and independent third-root phases on the coordinates. The phase average makes the corresponding symmetric-square projectors diagonal in the occupation basis $`|ii\rangle`$, $`(|ij\rangle+|ji\rangle)/\sqrt2`$. Distinct occupations have different phase characters modulo three. The permutation average makes the diagonal entries constant within each occupation type. On $`|ii\rangle`$, the two collections have mean diagonal entries $`s/d`$ and $`(s/d)^2`$, respectively. Their mixture gives $`s(s+1)/[d(d+1)]`$, which is the overall trace per dimension. The entries for the other occupation type must have the same value by the fixed trace. Scaling each projection by the square root of its probability times $`D_2/\dim T_V`$ therefore gives explicit Kraus operators that sum to a complete instrument. One can implement this instrument by an isometric dilation with a classical plane register, using the full training pair only during the early operation.

Given the plane label, use the default query SWAP rule and also declare “different” if the memory and the query in $`T_V`$ pass $`P_{(22)}(V)`$. This sector is contained in $`P_{(22)}(\mathbb C^d)`$ by pair symmetry and orthogonality to the completely symmetric space. Each unit of integration adds gain $`bD_2\dim P_{(22)}(V)/(2\dim T_V)`$. Dividing by $`G`$ yields the stated lower bound. Every outcome is scored. The construction uses the stated memory dimension and two specimens at each stage. The plane label and measurement operations are additional classical and gate resources.

### Upper bound for arbitrary compression

Let $`F`$ exchange the copies of $`T`$. Its sign is positive on $`P_{(4)}+P_{(22)}`$ and negative on $`P_{(31)}`$. Thus

```math
H=\frac{a_{31}-b}{2}I-\frac{a_{31}+b}{2}F+(a_4+b)P_{(4)}.
```

For any Kraus operator $`K`$, let $`W`$ be its input support and $`j=\dim W\le k`$. On restriction of the first factor to $`W`$, the swap term is supported only on $`W\otimes W`$. There the first two terms have negative part $`b\Pi_{\mathrm{sym},W\otimes W}`$. Outside $`W\otimes W`$ they are nonnegative, because $`a_{31}\ge b`$. The final term of $`H`$ is positive. It follows that

```math
H_K\succeq-b(K\otimes I)\Pi_{\mathrm{sym},W\otimes W}(K^\dagger\otimes I).
```

The partial trace of this symmetric projector over its second factor is $`(j+1)I_W/2`$. Therefore $`N(H_K)\le b(j+1)\mathrm{Tr}(K^\dagger K)/2`$, by the variational characterization of $`N`$. Sum over branches using $`\sum_K K^\dagger K=I_T`$. The success gain is at most $`b(k+1)D_2/4`$, which gives the displayed ratio.

## Qutrit specimens with a two-level memory

For clean qutrits the [coordinate-square receiver](qutrit-two-level.md) achieves $`P_2-P_1=1/240`$. An upper bound on the full negative spectral mass gives $`P_2-P_1\le 1/120`$.

## Exact qubit-specimen frontier

For $`d=2`$, the query-only rule succeeds with $`P_1=1/2+q^2/8`$. For every $`r,q\in[0,1]`$, the exact remaining optima are

```math
P_2=P_1+\frac{q^2(5r^2-3)_+}{192},
\qquad
P_{k\ge 3}=P_1+\frac{q^2(7r^2-3)_+}{288}.
```

Here $`x_+=\max\{x,0\}`$. For $`3/7\lt r^2\le3/5`$ and $`q>0`$, a qutrit gives a gain and a qubit gives the SWAP value.

The attaining qubit strategy measures one of three overlapping coordinate planes of the early triplet, retains that plane’s state, and checks a maximally entangled projector in the matching late plane. The [noise calculation](noise.md#exact-frontier-for-qubits) derives the exact threshold and bounds every early instrument with one surviving qubit.
