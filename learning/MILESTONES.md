# Predictive Erasure Memory in 30 milestones

Use the [Watrous bridge](WATROUS_BRIDGE.md) alongside the scientific pages. Each row names a question, the reasoning it should make possible, and the earlier milestones it builds on.

## Preliminaries

| # | Central question | Understanding target and connection | Dependencies | Reading |
| ---: | --- | --- | --- | --- |
| 1 | What is being stored? | Distinguish the logical qubit from the classical predictive symbol. | — | [Model](../science/model.md) |
| 2 | Why begin with a Bell pair? | Track quantum information through its correlation with a reference that the controller never touches. | 1 | [Score](../science/model.md#what-the-score-measures) |
| 3 | What does a partial trace do to the Bell pair? | Calculate which cross terms survive a wire erasure. | 2 | [Partial trace](WATROUS_BRIDGE.md#read-the-textbook-anchor) |
| 4 | Which direction does information flow? | Draw what the encoder knows before the flag and what a decoder knows after it. | 1 | [Model](../science/model.md) |
| 5 | What is the predictive observation? | Read a joint law of two classical strings and explain how the earlier observation can be imperfect. | 4 | [Model](../science/model.md) |
| 6 | How do observations become a limited record? | Aggregate joint weights by a deterministic record map and form each posterior. | 5 | [Finite-record law](../science/concurrence.md#finite-record-law) |
| 7 | What is concurrence for a pure bipartite qubit state? | Express it as a function of the reference marginal and identify its Bell and product endpoints. | 2, 3 | [Converse](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) |
| 8 | Why does mixed-state concurrence use a convex roof? | Explain why the same mixed state can have many decompositions and what the minimum controls. | 7 | [Textbook exercise](WATROUS_BRIDGE.md#read-the-textbook-anchor) |
| 9 | What can a recorded local measurement change? | Compare average conditional concurrence with concurrence when the outcomes are discarded. | 7, 8 | [Converse](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) |
| 10 | Can two possible survivors each keep a whole Bell pair? | State monogamy and interpret the squared sum for alternative survivors. | 7 | [Verify one branch](WATROUS_BRIDGE.md#verify-one-branch) |
| 11 | How does an erased excitation change one wire? | Trace out the other wire and identify the amplitude-damping transmissivity. | 3, 10 | [Verify one branch](WATROUS_BRIDGE.md#verify-one-branch) |
| 12 | What is the cost of forgetting the survivor flag? | Compute the output density matrix by summing branch states with their probabilities. | 4, 8, 11 | [Routing](../science/routing.md) |

## Research milestones

| # | Central question | Understanding target and connection | Dependencies | Reading |
| ---: | --- | --- | --- | --- |
| 13 | What information can cross an erasure? | Explain why a protected quantum bypass would change the conclusion of the monogamy argument. | 1, 4, 10 | [Model](../science/model.md) |
| 14 | Can a replay measurement reveal an unseen suffix? | Check conditional independence once the record and prior flags are fixed. | 5, 6, 13 | [Tree converse](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) |
| 15 | Does the local bound survive adaptive instruments? | Apply reference concavity to a single-Kraus refinement and convexity to the mixed input. | 8–10, 14 | [Tree converse](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) |
| 16 | How does a local inequality become a tree converse? | Set up the induction and identify the two vectors in the Cauchy–Schwarz bound. | 14, 15 | [Tree converse](../science/concurrence.md#why-adaptive-operations-cannot-exceed-the-law) |
| 17 | Which statistic determines the optimal score? | Derive the probability-weighted mean posterior norm from the root bound. | 6, 16 | [Finite-record law](../science/concurrence.md#finite-record-law) |
| 18 | Can shared randomness improve the record partition? | Use convexity under stochastic record maps to justify deterministic optimization. | 6, 17 | [Finite-record law](../science/concurrence.md#finite-record-law) |
| 19 | What routing weights saturate Cauchy–Schwarz? | Convert the squared weights in each subtree into excitation probabilities. | 10, 16 | [Routing weights](../science/routing.md#routing-weights) |
| 20 | How do two routing rounds compose? | Multiply the transmissivities and telescope the ratios along a flag word. | 11, 19 | [Routing weights](../science/routing.md#routing-weights) |
| 21 | Why does the final mixture keep the same score? | Identify the zero population and common phase that make the relevant concurrence linear on this family. | 12, 20 | [Routing](../science/routing.md) |
| 22 | Is best-guess accuracy enough to value a record? | Compare two predictive experiments with identical accuracy and different posterior norms. | 17, 21 | [Finite-record law](../science/concurrence.md#finite-record-law) |
| 23 | What partition wins for uniform replay? | Move one leaf between unequal classes to prove the balanced-class optimum. | 17, 18 | [Uniform replay](../science/memory.md#uniform-replay-and-a-streaming-implementation) |
| 24 | What does one extra bit buy? | Specialize the finite formula to binary symbols and quantify the concurrence improvement. | 23 | [Uniform replay](../science/memory.md#uniform-replay-and-a-streaming-implementation) |
| 25 | Can a single register compute a balanced class online? | Interpret the residue update as a base-$`m`$ streaming computation. | 23, 24 | [Streaming implementation](../science/memory.md#uniform-replay-and-a-streaming-implementation) |
| 26 | What must the register remember after a flag arrives? | Compute the residual congruence and count candidate suffixes without a lookup table. | 19, 25 | [Streaming implementation](../science/memory.md#uniform-replay-and-a-streaming-implementation) |
| 27 | How do unequal source probabilities change the exponent? | Bound a type's contribution using the smaller of its size and its square-root capacity expression. | 17, 23 | [Nonuniform replay](../science/memory.md#nonuniform-independent-replay) |
| 28 | What changes at the source entropy? | Explain why the exponent vanishes there and why a vanishing exponent alone does not assert perfect finite-block transmission. | 24, 27 | [Nonuniform replay](../science/memory.md#nonuniform-independent-replay) |
| 29 | What can you reproduce with finite code? | Check small record partitions and numerically recover concurrence after discarding every flag. | 20, 21, 26 | [Verification](../verification/README.md) |
| 30 | Which resources decide whether the theorem applies? | Account for the one surviving qubit, record, fresh ancillas, local rotations and temporary classical work. | 13, 21, 26, 29 | [Model](../science/model.md), [Related work](../references/RELATED_WORK.md) |
