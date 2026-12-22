# Related work

## Adaptive error correction

Acharya, Mandayam and Ng formulate multicycle quantum error correction for correlated noise. Under their complete-history formulation, prior outcomes can determine a later codespace or recovery. Their question is when exact correction can be guaranteed after each cycle. The replay model prices a finite summary of earlier observations and gives an exact end-to-end curve for concurrence in a single-survivor interface. [Acharya, Mandayam and Ng](https://arxiv.org/html/2611.40533v1)

Tanggara, Gu and Bharti formulate strategic codes using adaptive operations and quantum combs. They give exact correction conditions and an optimization approach for approximate correction under correlated errors. The replay model is a restricted example of adaptive control in that broad setting. Its extra structure yields an explicit scalar finite-memory optimum and an attaining encoder. [Tanggara, Gu and Bharti](https://arxiv.org/abs/2405.17567)

## Concurrence, monogamy and source statistics

Wootters supplies the two-qubit concurrence formula and its convex-roof characterization. Coffman, Kundu and Wootters establish squared-concurrence monogamy for three qubits. Osborne and Verstraete extend the inequality to arbitrarily many qubits. The replay converse uses these inequalities one round at a time with outcomes averaged under each survivor. The matching encoder spends its squared-concurrence budget in proportion to the remaining squared probabilities. [Wootters](https://doi.org/10.1103/PhysRevLett.80.2245), [Coffman, Kundu and Wootters](https://doi.org/10.1103/PhysRevA.61.052306), [Osborne and Verstraete](https://doi.org/10.1103/PhysRevLett.96.220503)

For perfect observations of an independent nonuniform source, the asymptotic rate formula uses the standard method of types. The finite noisy-readout formula uses the average posterior Euclidean norm. This norm equals two raised to minus half the Arimoto conditional Rényi entropy of order two. The source statistics enter through the physical replay bound. [Csiszár](https://doi.org/10.1109/18.720546), [Arimoto bibliography entry](references.bib)

## Forecasts for a reusable array

The [array result](../science/preview.md) uses the same partition of possible events by a finite record as replay. Its quantum input comes from [Quantum Memory Record Capacity](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md). A reversible decoder leaves mixed outputs that occupy sites until another loss. The preview can direct those outputs toward likely losses. [Correlated Erasure Capacity](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/80e01317d45c7bb7538228cab5504939a157ad84/science/model.md) compares survivor sets for communication. The reusable array also needs an entropy balance across rounds. The [bitwise inequality](../science/preview.md#the-bitwise-inequality) converts the resulting constraints into the cost of the forecast even when the conditional loss bits are correlated.

[Calderbank and Shor](https://arxiv.org/abs/quant-ph/9512032) and [Steane](https://arxiv.org/abs/quant-ph/9601029) supply the CSS framework. The eight-site example gives the six-site code and survivor permutation explicitly. [Wilde, version 8](https://arxiv.org/abs/1106.1445v8) provides the background on partial trace, channels and entropy used in the [learning bridge](../learning/WILDE_BRIDGE.md).

## Nearby erasure and syndrome problems

| Work | Task and scope |
| --- | --- |
| [Delayed Erasure Feedback](https://github.com/GoGoKo699/Delayed-Erasure-Feedback) | Sends a classical payload through a flagged erasure channel, pricing when acknowledgments arrive at the encoder. Replay studies a stored record about future survivors and the concurrence of one quantum payload. |
| [Quantum Erasure Flag Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression) | A monitor compresses a replacement label for a decoder of a fixed CSS block. The receiver does not see the replacement locations. Replay releases each survivor index after encoding and optimizes the encoding along a sequence. |
| [Quantum Delayed Syndrome Decoder](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder) | A receiver stores nonorthogonal quantum flags while it waits for a later syndrome. Replay starts from a classical predictive observation and limits the number of retained symbols. |
| [Correlated Erasure Capacity](https://github.com/GoGoKo699/Correlated-Erasure-Capacity) | Bounds asymptotic unassisted communication rates given correlated survivor masks and no realized-mask prediction at the encoder. Replay uses one qubit between rounds and a bounded predictive record. |
