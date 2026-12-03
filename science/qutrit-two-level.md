# Two-level carry for qutrit label parity

Draw two independent Haar qutrit prototypes. Receive one labeled specimen of each prototype before the delay, and two fresh specimens with independently fair labels after the delay. The receiver keeps a quantum register of dimension at most two and an unrestricted classical record. Every trial is scored. In this experiment the optimal success probability $`P_2`$ satisfies

```math
\frac{1}{240}\le P_2-\frac23\le\frac{1}{120},
\qquad
\frac{161}{240}\le P_2\le\frac{27}{40}.
```

A finite coordinate-square orbit attains the lower endpoint. The upper endpoint applies to every early instrument and late decision. The unrestricted optimum remains open.

## Symmetry and normalization

Let $`T=\mathrm{Sym}^2(\mathbb C^3)`$ be the symmetric-pair space, with dimension six. Write $`P_4,P_{31},P_{22}`$ for the Schur projectors on $`T\otimes T`$, with dimensions 15, 15 and 6, respectively. Let $`F`$ exchange the two pairs and let $`C`$ be a swap between one early and one late specimen, compressed to $`T\otimes T`$. Full symmetrization restricted to these pair-symmetric vectors gives $`P_4=(I+F+4C)/6`$. The [Haar decision calculation](haar-decision.md) gives the normalized hypothesis difference on $`T\otimes T`$ as $`b h`$, where

```math
b=\frac1{144},\qquad
h=\frac45P_4+\frac85P_{31}-P_{22}
 =\frac35 I-F+\frac65 C.
```

The late-only SWAP rule decides “different” on the late antisymmetric sector and “same” on the late symmetric sector. Its success is $`2/3`$. The early antisymmetric sector cannot improve this rule. Both flag measurements are available without loss because the hypothesis difference is block diagonal in the early and late exchange symmetries. Refine each early symmetric branch to a single Kraus operator $`K:T\to\mathbb C^2`$. The receiver can still implement any original decision by ignoring the refinement. Write $`N(A)=\mathrm{Tr}(-A)_+`$ for the sum of negative eigenvalue magnitudes. The gain of an instrument over SWAP is

```math
\frac b2 \sum_K N\bigl((K\otimes I)h(K^\dagger\otimes I)\bigr),
\qquad
\sum_K K^\dagger K=I_T .
```

The same formula holds with integrals for a continuous classical record.
The [covariant single-branch optimization](memory.md#exact-memory-dimension-for-the-unrestricted-optimum) uses the common one-particle action on the symmetric training space. The finite construction below makes this averaging explicit for the coordinate-square seed.

## The 12-plane receiver

The coordinate-square plane is $`W=\mathrm{span}\{u,v\}`$ with $`u=|00\rangle`$ and $`v=|11\rangle`$. The compression of $`h`$ to $`W\otimes T`$ has one negative eigenvalue $`-2/5`$, on

```math
|\eta\rangle=(|u\rangle|v\rangle+|v\rangle|u\rangle)/\sqrt2 .
```

This follows from the disjoint-support calculation below. To complete the early instrument, use the coordinate basis and the three Fourier-phase bases of $`\mathbb C^3`$. With $`\omega=e^{2\pi i/3}`$, the latter have vectors

```math
|f_{\alpha,\beta}\rangle
=\frac1{\sqrt3}\sum_{x=0}^2\omega^{\alpha x+\beta x^2}|x\rangle,
\qquad \alpha,\beta\in\mathbb Z_3 .
```

For each fixed $`\beta`$, the three choices of $`\alpha`$ form an orthonormal basis. Together with the coordinate basis these are four mutually unbiased bases. For two distinct Fourier-phase bases, squaring their overlap sum leaves only zero differences of the two summation indices, giving squared overlap $`1/3`$. In each of the four bases, take the three planes spanned by the tensor squares of two distinct basis vectors. All 12 planes are common-unitary rotations of the coordinate-square plane. The orthogonality of the phase characters indexed by $`(i+j,i^2+j^2)\bmod 3`$ dephases the sum of the nine Fourier-phase square-vector projectors in the occupation basis. The characters are distinct because they determine the sum and product of the unordered pair $`\{i,j\}`$ in $`\mathbb Z_3`$. The sum has diagonal 1 on square occupations and 2 on mixed occupations. Adding the three coordinate square-vector projectors gives $`2I_T`$. Each square vector belongs to two of the three planes in its basis, so the sum of the 12 plane projectors is $`4I_T`$.

For each plane $`W_j`$, use $`K_j=V_jP_{W_j}/2`$, where $`V_j`$ sends its two spanning vectors to the memory basis. Record the plane and retain the qubit. For a late symmetric outcome on such a branch, decide “different” on the rank-one effect onto the corresponding rotated and encoded $`\eta`$. Use the default SWAP decision for every other outcome. Each branch contributes negative spectral weight $`(2/5)/4=1/10`$ for the dimensionless matrix $`h`$. The success gain over SWAP is therefore $`12 b/20=1/240`$.

### Exact value within disjoint-support planes

Identify a vector in $`T`$ with its complex symmetric $`3\times3`$ coefficient matrix, using the Frobenius inner product. Suppose the spanning vectors $`u,v`$ are orthonormal and their matrices satisfy $`U^\dagger V=0`$. This includes the coordinate-square plane and the plane spanned by $`|00\rangle`$ and $`(|12\rangle+|21\rangle)/\sqrt2`$.

In this notation the early matrix element $`\langle u|C|v\rangle`$ sends a late coefficient matrix $`X`$ to the symmetric part of $`X U^\dagger V`$. Thus the early cross block of $`C`$ vanishes. Its diagonal blocks annihilate $`v`$ and $`u`$, respectively. The pair exchange then singles out the invariant span of $`|u\rangle|v\rangle,|v\rangle|u\rangle`$. The eigenvalues of $`h`$ there are $`-2/5`$ and $`8/5`$, with $`\eta`$ giving the negative one. On the orthogonal complement the early cross block vanishes and the two diagonal blocks are positive by the [product-vector positivity](haar-decision.md#why-a-classical-record-cannot-help) of the Haar hypothesis difference. Therefore

```math
h\big|_{W\otimes T}\succeq-\frac25|\eta\rangle\langle\eta|,
\qquad
N\bigl((K\otimes I)h(K^\dagger\otimes I)\bigr)
\le \frac15\mathrm{Tr}(K^\dagger K)
```

for any branch supported on such a plane. The last inequality uses the reduced density $`I_W/2`$ of $`\eta`$. A Kraus operator proportional to an isometry on the plane attains it. Consequently $`1/240`$ is the exact gain for instruments whose rank-two branches all have disjoint-support planes.

## Converse for arbitrary two-level carry

For the input support $`W`$ of a rank-two branch, compress operators to $`W\otimes T`$. Write $`Y`$ for the resulting compression of $`P_{22}`$, $`A`$ for the compression of $`P_{31}=(I-F)/2`$, and $`\Pi=I_W\otimes P_W`$. We will use three bounds:

```math
0\preceq Y\preceq\frac23 I,\qquad
\mathrm{Tr}_{T}(Y^2)\preceq\frac12 I_W,\qquad
\mathrm{Tr}_{T}(Y\Pi Y)\preceq\frac13 I_W .
```

Set $`R=(4/5)(I+A)`$ and $`Z=R^{-1/2}YR^{-1/2}`$. The compressed hypothesis matrix is $`R-(9/5)Y`$ and $`0\preceq Z\preceq(5/6)I`$. The scalar inequality $`((9/5)t-1)_+\le (18/25)t^2`$ for $`0\le t\le 5/6`$ gives, by spectral calculus and congruence,

```math
h\big|_{W\otimes T}\succeq -\frac{18}{25}YR^{-1}Y .
```

On $`W\otimes W`$, the compressed pair exchange is the swap on $`W`$. It vanishes on $`W\otimes W^\perp`$. As $`Y`$ annihilates the antisymmetric part of $`W\otimes W`$, the inverse appears in the combination

```math
YR^{-1}Y=\frac56 Y^2+\frac5{12}Y\Pi Y .
```

After congruence by $`K\otimes I`$, the variational characterization of $`N`$ bounds the branch by the trace of the positive matrix on the right of the negative lower bound. The two partial-trace estimates give

```math
N\bigl((K\otimes I)h(K^\dagger\otimes I)\bigr)
\le \frac{18}{25}\left(\frac56\cdot\frac12+\frac5{12}\cdot\frac13\right)
     \mathrm{Tr}(K^\dagger K)
=\frac25\mathrm{Tr}(K^\dagger K).
```

Rank-one branches give zero gain by product-vector positivity. Summing the bound over all branches gives $`(b/2)(2/5)\dim T=1/120`$.

### Bound on the largest eigenvalue of $`Y`$

The space $`\mathrm{im}(P_{22})`$ is the image of $`\mathrm{Sym}^2(\bigwedge^2\mathbb C^3)`$ under an equivariant isometry. To see this, start with wedge factors on the early–late slots $`AC`$ and $`BD`$, reorder to $`AB|CD`$, and project onto the symmetric subspace of each pair. The image is pair-exchange symmetric and orthogonal to the fully symmetric space. The map is nonzero and proportional to an isometry by irreducibility of the dimension-six source. For a normalized wedge basis vector $`e_i\wedge e_j`$, the normalized image of its tensor square is

```math
\frac{|ii\rangle|jj\rangle+|jj\rangle|ii\rangle
      -|ij\rangle_s|ij\rangle_s}{\sqrt3},
\qquad
|ij\rangle_s=(|ij\rangle+|ji\rangle)/\sqrt2 .
```

In dimension three the exterior-square action, in the dual basis, is $`U\mapsto\det(U)\overline U`$, which is onto $`U(3)`$. Takagi factorization on the wedge space therefore lets us express each unit vector in $`\mathrm{im}(P_{22})`$, up to a common one-particle rotation, as a sum of the three displayed vectors with nonnegative coefficients $`a,b,c`$ whose squares sum to one. Its matrix across the pair cut splits into a three-by-three zero-diagonal real symmetric block with off-diagonals $`a,b,c`$ and a diagonal block with entries $`-a,-b,-c`$, both scaled by $`1/\sqrt3`$.

The zero-diagonal block has eigenvalues $`\mu+\nu,-\mu,-\nu`$ with $`\mu\ge\nu\ge0`$, by its zero trace and nonnegative determinant. Interlacing its two-by-two principal submatrices gives $`\mu\ge\max(a,b,c)`$. Its squared Frobenius norm is 2, so the two largest squared Schmidt coefficients of the full vector sum to $`(2-\nu^2)/3\le2/3`$. Every unit vector in $`W\otimes T`$ has Schmidt rank at most two. Its squared overlap with each unit vector in $`\mathrm{im}(P_{22})`$ is at most the sum of that vector's two largest squared Schmidt coefficients, by singular-value variational principles. Maximizing over the latter vector gives the stated bound on $`Y`$.

### Two partial-trace estimates

For a unit vector $`u\in W`$, complete it to an orthonormal basis $`u,v`$ of $`W`$. Define $`B(u,v)=\langle u|P_{22}|v\rangle`$ acting on $`T`$. The formula $`P_{22}=(I+F-2C)/3`$ gives

```math
B(u,v)=\frac{s I+|v\rangle\langle u|-2L}{3},
\qquad s=\mathrm{Tr}(U^\dagger V),\qquad
L(X)=\mathrm{sym}(XU^\dagger V).
```

Let $`t=\|U^\dagger V\|_F^2`$. The action $`L`$ is half the sum of the single-specimen generator $`(U^\dagger V)^T`$ acting in either specimen, restricted to $`T`$. Taking the traces with the symmetric projector gives $`\mathrm{Tr}L=2s`$ and $`\|L\|_F^2=(5t+|s|^2)/4`$. Also $`\langle v|L|u\rangle=t`$. Expanding the squared norm of $`B(u,v)`$ gives $`9\|B(u,v)\|_F^2=1+|s|^2+t`$. The self term $`u=v`$ is at most $`1/3`$ in squared norm since $`t\le1`$.

For orthogonal $`u,v`$, Takagi-diagonalize $`U=\mathrm{diag}(a_i)`$ and put $`p_i=a_i^2`$. In $`t=\sum_{ij}p_i|V_{ij}|^2`$, each off-diagonal occupation has weight $`(p_i+p_j)/2\le1/2`$. For the diagonal part, $`\sum_i a_iV_{ii}=0`$ implies $`\max_i a_i|V_{ii}|\le\frac12\sum_j a_j|V_{jj}|`$. Cauchy–Schwarz gives $`\sum_i p_i|V_{ii}|^2\le \frac12\sum_i|V_{ii}|^2`$. Thus $`t\le1/2`$ and the cross term is at most $`1/6`$ in squared norm. As the expectation of $`\mathrm{Tr}_T Y^2`$ on $`u`$ is $`\|B(u,u)\|_F^2+\|B(u,v)\|_F^2`$, this proves the first partial-trace estimate.

For the second estimate, pair symmetry gives

```math
\langle u|\mathrm{Tr}_T(Y\Pi Y)|u\rangle
=\|B(u,u)u\|^2+2\|B(u,u)v\|^2+\|B(u,v)v\|^2 .
```

With $`U`$ Takagi-diagonal and $`S=\sum_i p_i(1-p_i)^2`$, nine times the right-hand side is

```math
4S+2\sum_{ij}(1-p_i-p_j)^2|V_{ij}|^2+4\|VU^\dagger V\|_F^2 .
```

For orthonormal $`u,v`$, we have $`\|VU^\dagger V\|_F^2\le(2/3)\|U^\dagger V\|_F^2`$. To prove it, now Takagi-diagonalize $`V=\mathrm{diag}(b_i)`$. Each off-diagonal occupation has ratio $`2b_i^2b_j^2/(b_i^2+b_j^2)\le1/2`$ between its two squared norm contributions when the denominator is nonzero. For the diagonal contributions set $`w_i=b_i\overline{U_{ii}}`$. Orthogonality gives $`\sum_iw_i=0`$, so $`|w_i|^2\le (2/3)\sum_j|w_j|^2`$ for every $`i`$. Multiply by $`b_i^2`$ and sum, using $`\sum_i b_i^2=1`$.

Back in the diagonal coordinates of $`U`$, this bounds the displayed expression by

```math
4S+\sum_{ij}|V_{ij}|^2 g\bigl((p_i+p_j)/2\bigr),
\qquad g(x)=2-\frac{16}3x+8x^2 .
```

Let $`k=\min_i p_i`$ and $`m=\max_i p_i`$. For any fixed coordinate $`x\in\{p_i\}`$, the other two coordinates being equal maximizes $`S=e_2+3e_3`$, where $`e_j`$ denotes the elementary symmetric polynomial. It follows that $`4S\le1+5x-9x^2+3x^3`$, and hence $`4S+g(x)\le3`$ for any such $`x\le1/2`$. Indeed the difference of the resulting upper bound from 3 is $`-x/3-x^2+3x^3\le0`$. If $`m\le1/2`$, convexity bounds all the weights by the maximum at $`k,m`$, giving the result.

For $`m>1/2`$, only the largest diagonal entry has $`(p_i+p_j)/2>1/2`$. Its weight is at most $`1-m`$, by $`v\perp u`$. The remaining weights have arguments between $`k`$ and $`1/2`$. Since $`g(m)\ge g(1/2)`$, it suffices to bound $`4S+g(k)`$ and the two expressions $`4S+(1-m)g(m)+m g(x)`$ for $`x=k,1/2`$. The first is already bounded by 3. For $`x=1/2`$, apply the bound on $`S`$ at fixed $`m`$. Subtracting the resulting upper bound from 3 gives $`m(15m^2-13m+3)/3>0`$. For $`x=k`$, use the exact value $`S=m(1-m)+(1+3m)k(1-m-k)`$. Subtracting the expression from 3 gives a quadratic in $`k`$ with positive leading coefficient $`4(1+m)`$ and discriminant

```math
\frac{16m}{9}\bigl(9m^3-24m^2+22m-9\bigr)<0 .
```

The cubic is increasing on $`[1/2,1]`$ and has value $`-2`$ at 1. This proves $`\mathrm{Tr}_T(Y\Pi Y)\preceq I_W/3`$.

### A branch can have two negative eigenvalues

A bound on only the most negative eigenvalue cannot generally control total gain. For example, take the orthonormal pair

```math
u=(|00\rangle-|01\rangle_s-|22\rangle)/\sqrt3,\qquad
v=(|01\rangle_s+|11\rangle-|22\rangle)/\sqrt3 .
```

In the occupation basis, the unweighted compression of $`h=(3/5)I-F+(6/5)C`$ to this plane tensored with $`T`$ has characteristic polynomial

```math
\bigl(\lambda^2-\lambda-4/25\bigr)^2
(\lambda-2/5)(\lambda-4/5)^3(\lambda-6/5)^3(\lambda-8/5).
```

It has the negative eigenvalue $`(5-\sqrt{41})/10`$ twice. The converse above bounds their combined weight and applies regardless of how many negative eigenvalues a branch has.

[Prediction experiment](model.md) · [Haar decision](haar-decision.md) · [Memory bounds](memory.md)
