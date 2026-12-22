# Predictive Erasure Memory in 30 milestones

The first **12 milestones** build a model of one survivor, starting with the reference and ending with the effect of forgetting a flag. The next **18** develop the optimal replay strategy, the cost of retaining its record and the different use of a label in a reusable array. Follow the [worked examples](WILDE_BRIDGE.md) alongside the proofs. Section numbers refer to [Wilde, version 8](https://arxiv.org/pdf/1106.1445v8).

## Background and preliminaries

### M01 · What is being stored?

Distinguish the logical qubit from the classical symbol retained after an observation. The [model](../science/model.md) specifies what crosses from training into replay.

Start here · Wilde §24.7.1

### M02 · Why begin with a Bell pair?

Track quantum information through correlations with a reference that the controller never touches. The [score](../science/model.md#what-the-score-measures) tests the final two-qubit state.

Uses M01 · Wilde §9.5

### M03 · What does a partial trace remove?

Find which cross terms disappear when an erased wire carries distinguishable states. This determines the surviving coherence in the [two-wire example](WILDE_BRIDGE.md#verify-one-branch).

Uses M02 · Wilde §4.3

### M04 · When can the controller act on a flag?

Trace what the [encoder and decoder](../science/model.md) each know. A choice made before erasure must work across the survivor alternatives still possible at that time.

Uses M01, M03 · Wilde §24.7.1

### M05 · What is the predictive observation?

Read the joint law of two classical strings. The [earlier readout](../science/model.md) can be noisy even when the later flag is exact.

Uses M04 · Wilde §11.7

### M06 · How does a limited record change a forecast?

Group observations by their retained symbol. Sum joint probabilities within each group and normalize to recover the [posterior over words](../science/concurrence.md#finite-record-law).

Uses M05 · Wilde §11.7

### M07 · How much entanglement can one qubit share?

Express pure-state concurrence using the reference marginal. Identify its Bell and product endpoints in the [local bound](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law).

Uses M02–M03 · Wilde §4.3

### M08 · Why minimize over decompositions?

A mixed state may arise from several pure-state ensembles. Explain why its [convex-roof concurrence](WILDE_BRIDGE.md#read-the-textbook-anchor) is bounded by the average for each such ensemble.

Uses M07 · Wilde §4.3

### M09 · What can a recorded measurement change?

Compare average conditional concurrence with concurrence after forgetting the outcome. Identify where the [instrument argument](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) uses the unchanged average reference state.

Uses M07–M08 · Wilde §4.3

### M10 · Can two candidate survivors each keep a Bell pair?

Interpret the monogamy bound on the sum of squared concurrences. Check the [two-wire example](WILDE_BRIDGE.md#verify-one-branch) at both endpoints and at an equal split.

Uses M03, M07 · Wilde §4.3

### M11 · How does an erased excitation affect a survivor?

Trace out the other wire and identify [amplitude damping](WILDE_BRIDGE.md#verify-one-branch). Relate the excitation survival probability to the amplitude that remains coherent with the reference.

Uses M03, M10 · Wilde Exercise 4.7.8

### M12 · Which state is scored at readout?

Combine the observation, its retained symbol, the physical branch and the flag. Form the [averaged output](../science/routing.md) before evaluating concurrence and identify which correlations are lost when the classical transcript is discarded.

Uses M04–M06, M08–M11 · Wilde §§4.3, 9.5

## Narrative and innovation

### M13 · What information can cross an erasure?

Explain why a protected quantum bypass would invalidate a bound on the [sole surviving qubit](../science/model.md). Classify which classical records can cross that same cut.

Uses M04, M10, M12 · Wilde §24.7.1

### M14 · Can a replay measurement reveal the unseen suffix?

Fix the retained symbol and prior flags. In the [tree proof](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law), the controller's own outcomes leave the relative weights of compatible suffixes unchanged.

Uses M05–M06, M13 · Wilde §11.7

### M15 · Does the local bound survive adaptive instruments?

Refine the encoding into pure branches. Use reference concavity, the triangle inequality and convexity to extend the [monogamy bound](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) to mixed inputs and conditional decoding.

Uses M08–M10, M14 · Wilde §4.3

### M16 · How does the bound extend to a tree?

At each node, pair the norms of the child weight vectors with the children’s available concurrences. Apply Cauchy–Schwarz and follow the [induction](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) to the root.

Uses M14–M15 · Wilde §4.3

### M17 · Which statistic values a record?

Recover the probability-weighted mean posterior norm from the [root bound](../science/concurrence.md#finite-record-law). Compare two measurements with equal guessing accuracy and different values of that norm.

Uses M06, M16 · Wilde §11.7

### M18 · Can randomizing the partition help?

Express a stochastic record map as a mixture of deterministic ones. Apply convexity of the [record objective](../science/concurrence.md#finite-record-law) and account for any shared random seed.

Uses M06, M17 · Wilde §11.7

### M19 · Which routing weights attain the bound?

Convert squared subtree norms to [excitation probabilities](../science/routing.md#routing-weights). Explain why these weights control the quantum state while the noise source sets the flag probabilities.

Uses M10, M16–M17 · Wilde Exercise 4.7.8

### M20 · How do successive encodings compose?

Multiply the transmissivities along a path. The [three-word example](WILDE_BRIDGE.md#verify-one-branch) illustrates the cancellation of intermediate subtree weights.

Uses M11, M19 · Wilde Exercise 4.7.8

### M21 · Why does the final mixture attain the same score?

Find the zero population and common phase that make concurrence linear on this [family of branch states](../science/routing.md). Compare with the [finite checks](../verification/README.md).

Uses M12, M20 · Wilde §4.3

### M22 · What partition wins for uniform replay?

Move a word between unequal classes to derive the [balanced optimum](../science/memory.md#uniform-replay-and-a-streaming-implementation). For binary flags, explain why each additional retained bit multiplies concurrence by $`\sqrt 2`$ until perfect replay.

Uses M17–M18, M21 · Wilde §11.7

### M23 · How can one register serve both phases?

Compute a residue during training. After each replay flag, remove its contribution and count compatible suffixes. This [streaming implementation](../science/memory.md#uniform-replay-and-a-streaming-implementation) uses one persistent register plus temporary classical work.

Uses M19, M22 · Wilde §11.7

### M24 · What changes for a nonuniform source?

Group words by empirical distribution. Bound each group's contribution using its size and the number of symbols. Explain why the [decay exponent](../science/memory.md#nonuniform-independent-replay) can vanish before finite blocks achieve perfect replay.

Uses M17, M22 · Wilde §11.7

### M25 · What carries over to an array?

Group possible masks by the label available before encoding. In a [reusable array](../science/preview.md), many wires survive, only vacancies supply new zeros, and success concerns entanglement fidelity of the full logical register.

Uses M02, M04, M13, M17 · Wilde §§9.5, 24.7.1

### M26 · How can three labels cover 28 losses?

Use two placements with a protected six-site block. On the [remaining six masks](../science/preview.md#three-labels-on-eight-sites), place the data directly on four guaranteed survivors. Count the residual outputs and the two zeros for the next round.

Uses M03, M25 · Wilde §§4.3, 24.7.1

### M27 · Why do two labels fail?

Purify the residual wires and compare two disjoint correctable pairs. Convert the [obstruction to a third pair](../science/preview.md#why-two-labels-fail) into a statement about every two-coloring of the 28 possible losses.

Uses M02, M26 · Wilde §§11.7–11.9

### M28 · What can one label tell us about two possible masks?

Compute the [site probabilities](WILDE_BRIDGE.md#what-does-a-label-reveal-about-eight-sites) conditional on earlier loss bits. Compare two masks by coupling the next bits with minimal overlap. Explain why the [coupling](../science/preview.md#two-masks-under-one-label) provides no extra information to the controller.

Uses M06, M14, M25–M27 · Wilde §11.7

### M29 · How do those probabilities price a label?

Use the four vertices in the [bitwise inequality](../science/preview.md#the-bitwise-inequality) and the entropy chain rule. Connect the quantum constraints on common survivors and past losses to the [minimum preview rate](../science/preview.md#the-preview-rate).

Uses M24, M28 · Wilde §§11.7–11.9

### M30 · Which resource and score determine the answer?

Contrast a single retained symbol for a [replay word](../science/model.md) with one preview per round for an [array](../science/preview.md). Explain why posterior norms price surviving concurrence in the first experiment and a reduction in mask entropy prices reliable storage in the second.

Uses M17, M21–M29 · Wilde §§9.5, 24.7.1
