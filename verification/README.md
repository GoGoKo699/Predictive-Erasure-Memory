# Verification

Run from the repository root.

```bash
python3 verification/check_replay.py
```

The verifier uses Python 3.10 or newer and the standard library. It checks the streaming residue controller against explicit survivor sets, enumerates small uniform partitions, compares noisy-readout cases against analytic values, and applies the amplitude-damping Kraus maps to a Bell density matrix on branches of weighted replay trees. It forms the final mixed state before computing concurrence.

These finite checks detect mistakes in branch counts, the state mixture and the finite formulas. The [monogamy converse](../science/concurrence.md) proves the result for all replay trees. The [rate argument](../science/memory.md#nonuniform-independent-replay) establishes the asymptotic exponent.
