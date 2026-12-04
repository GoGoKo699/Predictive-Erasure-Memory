# Replay model

An earlier noise observation can forecast which parts of a device will be usable in a later cycle. To isolate the cost of retaining that observation, consider a source that produces a finite training readout $`Y`$ and an upcoming survivor word $`S`$ of length $`n`$. Their finite joint law is known. The controller sees $`Y`$ before replay and retains a single symbol $`B=f(Y)`$ from an alphabet of size at most $`K`$. The readout can be exact, coarse or noisy. The joint law is independent of the logical input and the controller's operations.

Replay starts with one logical qubit maximally entangled with an inaccessible reference. In each round the controller performs the following operations.

1. Encode the logical qubit into $`m`$ output qubits. The encoder can use fresh ancillas, perform measurements and respond to the available classical history.
2. Retain only output qubit $`S_t`$. The erasure discards every other output qubit and releases the index $`S_t`$.
3. Decode the survivor to a new logical qubit. Record the flag and any local measurement outcomes if useful for later rounds.

Only the retained symbol $`B`$ carries information about the training outcome into replay. No ancillary qubit or share of entanglement bypasses the erasure. The logical qubit, as represented by the sole survivor, carries its quantum state from one round to the next. The flag is classical and available for decoding and subsequent control. In the general theorem, classical records generated during replay are free. The uniform construction in [Memory](memory.md) needs only one persistent $`K`$-state register for both training and replay, plus a public clock and temporary workspace for control.

## What the score measures

The two-qubit output is the final logical qubit and the original reference. Concurrence is zero on separable states and one on a Bell pair, so it tracks how much entanglement survives this sequence. We average the density matrix over all training data, survivor flags and measurement outcomes before computing concurrence. This forces the protocol to work without postselection or a terminal record. The [converse](concurrence.md) also bounds the average of the branch concurrences and the [construction](routing.md) attains the same value under either convention.

The model describes a known correlated erasure process with ideal control. For example, a first pass could measure a noisy probe of a bath register, while a later pass uses that register to select the survivor. The process does not feed the logical input back into the noise source. Additional protected quantum memory, more than one surviving wire, and physical faults in the controls change the interface. Entanglement fidelity and reliable transmission rates are separate scores.

## Worked cases

- If the retained record identifies the full survivor word, each round routes the input entirely onto its known survivor and a Bell pair is transmitted exactly.
- With two equally likely survivors and no predictive record, an equal single-excitation splitter leaves concurrence $`1/\sqrt{2}`$. Applying the same splitter in $`n`$ independent rounds gives $`2^{-n/2}`$.
- Suppose one outcome of a noisy readout produces posterior probabilities $`3/4`$ and $`1/4`$ for one remaining flag. The optimal splitter assigns excitation probabilities $`9/10`$ and $`1/10`$. Conditional on this record the mean concurrence is $`\sqrt{10}/4`$, and the outcome-averaged output has the same contribution because the Bell coherences have a common phase.

Continue with the [exact law](concurrence.md), [attaining encoder](routing.md), and [storage cost](memory.md).
