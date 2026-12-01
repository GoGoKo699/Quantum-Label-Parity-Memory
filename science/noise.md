# Memory under independent depolarization

A noisy training pair can still support a coherent advantage in label parity. For qubit specimens, there is a range in which retaining three coherent levels improves the decision and retaining two levels gives exactly the score of ignoring the training pair.

## Noise and decision rule

Write $`\mathcal D_s(X)=sX+(1-s)\mathrm{Tr}(X)I/d`$ for the depolarizing channel. Registers $`A,B`$ carry the early labeled specimens and registers $`C,D`$ carry the late queries. Apply $`\mathcal D_r`$ independently to each early specimen and $`\mathcal D_q`$ independently to each late specimen. Both parameters lie in $`[0,1]`$. The processing and retained memory after specimen delivery are ideal.

Let $`\Delta=\rho_{\mathrm{same}}-\rho_{\mathrm{different}}`$ be the difference of the two normalized conditional states in the clean model. For fixed prototype density operators $`\rho_0,\rho_1`$, the corresponding query difference is $`(\rho_0-\rho_1)^{\otimes2}/2`$. Since this one-specimen difference is traceless, each late channel multiplies it by $`q`$. The full noisy difference is therefore $`q^2\Delta_r`$, where

```math
\Delta_r=(\mathcal D_r^{\otimes2}\otimes\mathrm{id}_{CD})(\Delta).
```

The score of an effect $`E`$ for deciding “different” is $`1/2-q^2\mathrm{Tr}(E\Delta_r)/2`$. Denote by $`Q_+,Q_-`$ the symmetric and antisymmetric query projectors and by $`R_+,R_-`$ their training analogues. The difference $`\Delta_r`$ commutes with both pair swaps. Its $`Q_-`$ block is negative semidefinite because the corresponding clean block is negative semidefinite and the early processing is completely positive. Keeping no training data and using $`E=I_{AB}\otimes Q_-`$ gives

```math
P_{\mathrm{SWAP}}(d,q)=\frac12+\frac{q^2(d-1)}{4d}.
```

The training channel preserves the query marginal, and the clean query-antisymmetric mass difference is $`-(d-1)/(2d)`$. This score also remains the classical-record optimum. Any training POVM after early depolarization pulls back through the adjoint channel to a valid clean training POVM. For every outcome of that POVM the clean conditional difference is positive semidefinite on $`Q_+`$ and negative semidefinite on $`Q_-`$. Late depolarization only multiplies these conditional differences by $`q^2`$.

## Exact frontier for qubits

Let $`P_k(r,q)`$ be the best score with a $`k`$-dimensional retained register and arbitrary classical records. Then

```math
\begin{aligned}
P_1(r,q)&=\frac12+\frac{q^2}{8},\\
P_2(r,q)&=P_1(r,q)+\frac{q^2(5r^2-3)_+}{192},\\
P_k(r,q)&=P_1(r,q)+\frac{q^2(7r^2-3)_+}{288},\qquad k\ge3,
\end{aligned}
```

where $`x_+=\max(x,0)`$. For $`q>0`$, retaining a qutrit gives a strict advantage over every qubit memory in the interval $`3/7\lt r^2\le3/5`$, and the qubit optimum in that interval equals the classical-record optimum. Above $`3/5`$, both gain over the classical record and the qutrit optimum is strictly higher. At $`r=q=1`$ the three scores are $`5/8`$, $`61/96`$, and $`23/36`$.

### Upper bound for a qubit memory

On $`R_+\otimes Q_+`$ use the same orthonormal triplet basis on both pairs,

```math
\left(
\frac{|00\rangle-|11\rangle}{\sqrt2},\;
\frac{i(|00\rangle+|11\rangle)}{\sqrt2},\;
\frac{|01\rangle+|10\rangle}{\sqrt2}
\right).
```

Let $`F`$ swap the triplets and $`\Phi_3`$ project onto $`|\phi_3\rangle=3^{-1/2}\sum_{j=1}^3|j,j\rangle`$ in these coordinates. The clean block is $`(2I-F-3\Phi_3)/72`$. The calculation in the next section gives the noisy block as

```math
\left.\Delta_r\right|_{R_+\otimes Q_+}
=\frac{1-r^2}{48} I+\frac{r^2}{72}(2I-F-3\Phi_3).
```

The $`R_-\otimes Q_+`$ block is positive semidefinite. Because the hypotheses are block diagonal in the training sectors, one can refine the training instrument by measuring the sector first and keeping the outcome. In the triplet sector also refine each branch into a single Kraus operator $`K`$ to the retained qubit. Both refinements preserve every original strategy by allowing the decoder to discard the additional labels. The triplet operators satisfy $`\sum K^\dagger K=I_3`$.

Set $`b=r^2/72`$ and $`a=(1-r^2)/48+b`$. The compressed $`Q_+`$ difference on a triplet branch is bounded below by

```math
aKK^\dagger\otimes I-3b|w\rangle\langle w|,
\qquad
|w\rangle=(K\otimes I)|\phi_3\rangle,
```

using $`F\le I`$. The lower bound is a positive semidefinite matrix minus a rank-one operator, so the exact branch has at most one negative eigenvalue. Write $`s_1,s_2\ge0`$ for the singular values of $`K`$. In the Schmidt coordinates of $`w`$, the lower-bound matrix restricts on the two correlated directions to

```math
\begin{pmatrix}
(a-b)s_1^2 & -b s_1s_2\\
-b s_1s_2 & (a-b)s_2^2
\end{pmatrix}.
```

Its complement is positive semidefinite. For a unit vector in the two directions with coordinates $`u,v`$, the quadratic form is bounded below by $`-2(2b-a)s_1s_2|uv|`$ using $`a\ge b`$ and $`s_1^2|u|^2+s_2^2|v|^2\ge2s_1s_2|uv|`$. Thus the magnitude of any negative eigenvalue is at most $`(2b-a)_+ s_1s_2\le (2b-a)_+\mathrm{Tr}(K^\dagger K)/2`$. Sum over branches and include the decision-score factor $`q^2/2`$. The gain is at most $`3q^2(2b-a)_+/4`$, which yields the stated qubit formula.

### Attaining the bound

Let $`P_i`$ project onto the coordinate plane omitting axis $`i`$, and let $`V_i`$ identify that plane isometrically with a qubit. On the training triplet use the three Kraus operators $`K_i=V_iP_i/\sqrt2`$. They constitute an instrument because $`\sum_i K_i^\dagger K_i=I_3`$. For instance, the isometry $`|v\rangle\mapsto\sum_i|i\rangle\otimes K_i|v\rangle`$ followed by measurement of the label realizes it. Keep the resulting plane label and the qubit. On the training singlet discard the carrier and record its sector.

On a query-singlet outcome always decide “different.” On a query triplet and a stored training-plane outcome, also decide “different” on the rank-one projector onto the maximally entangled vector between the qubit and the matching query plane, provided $`2b>a`$. In a real coordinate plane this vector before compression is proportional to $`\sum_{j\ne i}|j,j\rangle`$, so $`F`$ acts as $`+1`$ and the lower-bound matrix attains its negative eigenvalue $`-(2b-a)/2`$. Otherwise decide “same” on the query triplet. These operations attain the upper bound without postselection.

## Unrestricted noisy endpoint in dimension $`d`$

Write $`D_j=\binom{d+j-1}{j}`$ and let $`S_J`$ project onto the symmetric subspace of the registers indexed by $`J`$, acting as identity on spectators. Let $`P_{(22)}`$ be the clean $`(2,2)`$ projector in $`R_+\otimes Q_+`$. In all dimensions $`d\ge2`$ its eigenvalue in $`\Delta_r`$ is

```math
\ell_{22}(r)
= -\frac{r^2}{d^2(d+1)^2}
+\frac{(1-r)(d-1+r)}{d^4(d+1)}.
```

Every other query-symmetric direction has a nonnegative eigenvalue. The unrestricted score is therefore

```math
P_{\mathrm{all}}(d,r,q)
=P_{\mathrm{SWAP}}(d,q)
+\frac{q^2d^2(d^2-1)}{24}(-\ell_{22}(r))_+.
```

For $`q>0`$ a strict gain begins at the unique positive root in $`[0,1]`$ of

```math
(d^2+d+1)r^2+(d+1)(d-2)r-(d^2-1)=0,
```

with gain only above the root. It is $`\sqrt{3/7}`$ for $`d=2`$ and tends to $`(\sqrt5-1)/2`$ as $`d`$ grows. At and below the threshold a classical record attains the unrestricted score. Above it, the exact unrestricted score requires and is attained by dimension $`D_2`$. As in the clean proof, the optimal decision restricted to $`R_+\otimes Q_+`$ must distinguish $`P_{(22)}`$ sharply from its positive complement, so the same Kraus orthogonality condition and scalar-commutant argument apply. At $`q=0`$ the difference vanishes.

To see the eigenvalue formula, expand early depolarization as

```math
\Delta_r=r^2\Delta+\frac{r(1-r)}d
    (I_A\otimes\mathrm{Tr}_A\Delta+I_B\otimes\mathrm{Tr}_B\Delta)
 +\frac{(1-r)^2}{d^2}I_{AB}\otimes\mathrm{Tr}_{AB}\Delta,
```

where each identity is inserted at its own slot. On $`Q_+`$ the single trace is

```math
\begin{aligned}
\left.\mathrm{Tr}_A\Delta\right|_{Q_+}
&=\frac{I}{4dD_2}
  +\left(\frac{1}{2D_3}-\frac{3}{4dD_2}\right)S_{BCD}\\
&=\frac{I}{4dD_2}
  +\frac{3(d-2)}{2d^2(d+1)(d+2)}S_{BCD}.
\end{aligned}
```

This follows by tracing the clean Haar moments and using $`S_{BC}+S_{BD}=(I+3S_{BCD})/2`$ after compression to the symmetric query pair. The other single trace interchanges $`A,B`$. The double trace is $`(1/D_2-1/d^2)I`$ on $`Q_+`$. Both types of trace term are positive semidefinite there. Their sum preserves $`P_{(22)}`$, which $`S_{ACD}`$ and $`S_{BCD}`$ both annihilate because symmetrizing any triple has no $`(2,2)`$ component. Adding the scalar trace contributions on this sector to its clean eigenvalue $`-1/(4D_2^2)`$ gives $`\ell_{22}`$. For $`d=2`$ the single-trace projective term vanishes, yielding the identity shift used in the qubit proof.

[Prediction experiment](model.md) · [Haar decision](haar-decision.md) · [Memory bounds](memory.md)
