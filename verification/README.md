# Verify the label-parity calculations

Run from the repository root with Python 3.9 or newer.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_science.py
```

The script uses exact rational and symbolic arithmetic.

- For specimens of dimensions two, three and four, it builds the averaged hypothesis states from tensor permutations, checks the clean sector eigenvalues, and reproduces the query SWAP and unrestricted success probabilities. It verifies the scalar early commutant of the `(2,2)` projector by exact rank computation.
- It checks the sector projectors for the [subspace compression protocol](../science/memory.md#compression-onto-a-random-subspace) and the swap support and partial-trace identities in the [compression bound](../science/memory.md#upper-bound-for-arbitrary-compression).
- It traces out the specified specimens and checks the [unrestricted depolarization threshold](../science/noise.md#unrestricted-noisy-endpoint-in-dimension-d) in all three dimensions.
- For qubit specimens it independently expands the noise in Pauli coordinates, checks that all three plane Kraus effects sum to the identity, and verifies the late decision projectors, spectra, and success probabilities at the exact qubit and qutrit noise thresholds.

- For qutrit specimens, it checks the coordinate-square and disjoint-support seed spectra, verifies the finite orbit resolution, and checks the moment identities and a branch with two negative eigenvalues.

The [scientific account](../science/model.md) gives the hypotheses and the arguments for arbitrary dimension and memory instruments.
