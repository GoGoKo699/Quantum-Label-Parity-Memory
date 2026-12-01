# Four qubits and one parity bit

Alice receives one specimen labeled 0 and one labeled 1. Both are qubits, prepared in unknown pure states from two independently chosen Haar prototypes. Later she gets two tests, each drawn independently and with equal probability from either source. She returns **same** or **different**. She can carry as much classical information as she likes from the training stage to the test stage. The question is how her best accuracy changes when she can also keep a qubit or a qutrit.

The [project model](../science/model.md) fixes the timing and prior. The [Watrous bridge](WATROUS_BRIDGE.md) connects the operations below to state discrimination and Haar moments.

## Start with the two late qubits

Measure whether the test pair is symmetric or antisymmetric under exchange. In the clean same-label case each test is a copy of the same pure state, so the antisymmetric outcome has probability zero. In the clean different-label case the prototypes are independent, and the averaged test pair is $`I/4`$. The antisymmetric subspace has dimension one, so this outcome has probability $`1/4`$ under different labels.

Output **different** on the antisymmetric outcome and **same** on the symmetric outcome. The same-label case is always correct and the different-label case is correct one quarter of the time. The overall success is

```math
\frac12\cdot 1+\frac12\cdot\frac14=\frac58.
```

The symmetric outcome mixes both label possibilities. The extra information comes from a joint comparison of the symmetric query pair with the early training pair. The [classical ceiling](../science/haar-decision.md#why-a-classical-record-cannot-help) proves that no early classical record can improve the SWAP rule. That proof allows a collective measurement on the training qubits and arbitrary late conditioning on its record.

## Identify the joint outcome that helps

Both pairs have a three-dimensional symmetric sector. Use the basis $`|00\rangle, |s\rangle, |11\rangle`$ with $`|s\rangle=(|01\rangle+|10\rangle)/\sqrt2`$. Write the training pair first and the test pair second. The vector

```math
|v\rangle=\frac{|00\rangle|11\rangle+|11\rangle|00\rangle-|s\rangle|s\rangle}{\sqrt3}
```

is symmetric within each pair and under exchange of the two pairs. It is orthogonal to the fully symmetric four-qubit sector. At Hamming weight two the unique fully symmetric vector is proportional to $`|00\rangle|11\rangle+|11\rangle|00\rangle+2|s\rangle|s\rangle`$, and their inner product vanishes.

The [Haar decision proof](../science/haar-decision.md) gives the eigenvalue $`-1/36`$ for this vector under $`\Delta=\rho_{\mathrm{same}}-\rho_{\mathrm{different}}`$. The negative sign means the vector is more likely under **different**. Changing the decision from **same** to **different** on this outcome therefore adds $`1/72`$ to the success, including the prior factor of $`1/2`$.

Alice can measure the training exchange sector early. She carries its result forward as a classical flag and keeps its symmetric sector coherently in a qutrit. With both pairs symmetric, she tests for $`|v\rangle`$. An antisymmetric query still gives **different**. The total is $`5/8+1/72=23/36`$.

## Work with a single retained qubit

Choose the same basis on each triplet so that $`|v\rangle`$ is a maximally entangled vector up to a global phase. For example, use $`(|00\rangle-|11\rangle)/\sqrt2`$, $`i(|00\rangle+|11\rangle)/\sqrt2`$, and $`|s\rangle`$. Denote these vectors by $`|e_1\rangle,|e_2\rangle,|e_3\rangle`$. The three coordinate planes each omit one basis vector. Each triplet basis vector lies in two planes, so for the plane projectors $`P_j`$,

```math
\sum_{j=1}^3 \frac{P_j}{2}=I.
```

Use Kraus operators $`P_j/\sqrt2`$ with their two-dimensional outputs relabeled as qubits. Store the plane label classically. In the symmetric query branch, declare **different** on the maximally entangled vector across the matching two-dimensional plane and the retained qubit. Keep the same rule for antisymmetric queries and return **same** for the remaining cases. Every outcome gives a prediction.

To compute the gain, write $`\Phi_3=|v\rangle\langle v|`$ and let $`\mathsf S`$ exchange the two triplets. The difference operator on this block is $`(2I-\mathsf S-3\Phi_3)/72`$. Each plane test vector is symmetric under triplet exchange and has squared overlap $`2/3`$ with $`|v\rangle`$. Its expectation of the difference is $`(2-1-3\cdot2/3)/72=-1/72`$. The pulled-back early branch brings a further factor of $`1/2`$, and each of the three branches contributes an equal share. Including the prior factor gives an improvement of $`1/96`$ over SWAP, for total success $`61/96`$. The [memory converse](../science/memory.md) uses the two singular values of any allowed qubit branch to prove this value optimal.

## Add noise to the training specimens

Let the same local depolarizing channel act independently on each training qubit, with single-qubit Bloch-vector shrinkage $`r`$. Keep the test specimens clean. Take $`r^2=1/2`$. At this value the qubit-memory gain has vanished because $`5r^2-3<0`$. The qutrit gain remains positive because $`7r^2-3>0`$.

The [noisy frontier](../science/noise.md) gives the qutrit improvement as $`(7r^2-3)/288=1/576`$ here, for total success $`361/576`$. Both the qubit and the classical record have optimum $`5/8=360/576`$. The comparison holds at the same noise, copy budget, and decision task for all three memory sizes.

Continue with the [30-milestone map](MILESTONES.md) for the general-dimension threshold and the distinction between exact success and approximate performance.
