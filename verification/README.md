# Verification

Run from the repository root with Python 3.10 or newer and the standard library. Leave assertions enabled.

```bash
python3 verification/check_replay.py
python3 verification/check_preview_labels.py
```

## One-qubit replay

The [replay check](check_replay.py) compares streaming residues with explicit survivor sets, enumerates small uniform partitions and checks noisy readouts against analytic optima. For weighted replay trees it applies the amplitude-damping Kraus maps to a Bell density matrix on each branch, then forms the final mixed state before computing concurrence.

Expected counts are 40 streaming modulo encodings, 15 exhaustive uniform optima, 7 noisy-readout optima and 100 weighted replay cases. The [monogamy converse](../science/concurrence.md) covers all replay trees. The [rate argument](../science/memory.md#nonuniform-independent-replay) establishes the asymptotic exponent.

## Three labels on eight sites

The [label check](check_preview_labels.py) uses zero-based site numbers. It builds the encoders and the permutations on the six survivors for all 28 erased pairs. For each pair it keeps the erased bits in an inaccessible environment and checks the recovery map on every logical and residual basis vector. The residual and environment amplitudes are independent of the logical word, and the residual map preserves inner products. Linearity therefore covers coherent inputs. The two fresh refills supply the next zeros.

Expected output follows.

```text
All 28 masks pass the coherent recovery check (13, 9, 6).
No two-coloring avoids all 420 three-edge matchings.
```

The coloring search prunes a branch as soon as three disjoint pairs have one color. The [entropy argument](../science/preview.md#why-two-labels-fail) explains why no single encoder can handle such a triple. The [preview rate](../science/preview.md#the-preview-rate) for independent losses follows separately from the asymptotic proof.
