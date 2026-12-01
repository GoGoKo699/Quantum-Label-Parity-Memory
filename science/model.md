# The prediction experiment

Draw two independent unit vectors $`a,b`$ from Haar measure on $`\mathbb C^d`$, where $`d\ge 2`$. Write $`P_a,P_b`$ for their pure-state density operators. Neither vector is given as classical data.

1. **Training.** Receive a register $`A`$ in $`P_a`$ with label 0 and a register $`B`$ in $`P_b`$ with label 1.
2. **Memory.** Apply an arbitrary instrument to $`AB`$. It produces an unlimited classical record and a quantum register of dimension at most $`k`$. The register may be consumed later. All other quantum systems correlated with the training are discarded. The model with $`k=1`$ includes every collective training POVM.
3. **Test.** Receive $`C,D`$ together. Each label is drawn independently and uniformly from the two labels, conditional on the same prototypes. Each test specimen is a fresh copy of the indicated state. The learner returns one bit indicating whether the two labels coincide. It can measure $`C,D`$ jointly with the retained register and use the entire classical record. Every run yields a decision.

Success means average zero-one prediction accuracy over the prototypes, labels and outcomes. Write $`P_k`$ for the optimal accuracy and $`P_\infty`$ for the unconstrained optimum. Training and testing may use fresh ancillas and shared classical randomness. No extra quantum side information or entanglement survives the memory boundary outside the $`k`$-dimensional register. Two copies of a *single* latent test label would define a different experiment.

In the noisy variant, apply independent copies of the depolarization map below with shrinkage $`r`$ to each early specimen and $`q`$ to each late specimen.

```math
\mathcal D_x(M)=xM+(1-x)\mathrm{Tr}(M)I/d,
\qquad 0\le x\le 1.
```

The classical labels in training remain exact. Test parity still refers to the labels at the source. No noise flag is revealed. The pure case uses $`r=q=1`$.

The known-prototype accuracy is $`1-1/(2d)`$ in the pure case. Conditional on $`a,b`$, the equal-prior density difference on the tests is $`(P_a-P_b)^{\otimes2}/2`$. Separate Helstrom measurements and label parity attain its Helstrom test. Its accuracy is $`1-|\langle a,b\rangle|^2/2`$ before averaging. The rest of the account prices the **physical training specimens** in place of those classical descriptions.

[Average the hypotheses](haar-decision.md) · [Measure with limited memory](memory.md) · [Add depolarization](noise.md)
