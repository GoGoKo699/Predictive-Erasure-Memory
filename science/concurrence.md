# Exact concurrence law

Use the [replay model](model.md) with known finite joint law $`P(S,Y)`$,
a retained symbol $`B=f(Y)`$, and allowed adaptive control on a single
surviving qubit at each round. The final score discards the entire
classical transcript.

## Finite-record law

For each record value $`b`$, define the unnormalized vector $`q_b`$ on replay words by

```math
q_b(s)=P(S=s,B=b)=\sum_{y:f(y)=b}P(S=s,Y=y).
```

For any fixed record map $`f`$, the optimal final concurrence is

```math
C_f=\sum_{b=1}^{K}\|q_b\|_2.
```

Consequently, the sharp $`K`$-record optimum is

```math
C_K(P)=\max_{f:\,|\operatorname{range} f|\le K}\sum_b\sqrt{\sum_s\left(\sum_{y:f(y)=b}P(S=s,Y=y)\right)^2}.
```

The maximization ranges over partitions of the measurement outcomes. Randomizing the record map cannot improve it. Any stochastic map from finite $`Y`$ is a mixture of deterministic maps, and the objective is convex in the resulting joint weights by the triangle inequality. Independent shared randomness is also covered by conditioning on the random seed in the converse and discarding it at the end.

With no retained record, the optimum is $`\|P_S\|_2`$. Preserving all of $`Y`$ gives $`\sum_y P_Y(y)\|P_{S\mid Y=y}\|_2`$. Full concurrence is possible precisely when the retained record determines the whole word on every event of nonzero probability. Indeed, a nonnegative vector has equal $`\ell_1`$ and $`\ell_2`$ norms exactly when it has at most one nonzero entry.

For one fair binary round, a binary predictive outcome that is wrong one quarter of the time gives $`C_2=\sqrt{10}/4\approx 0.7906`$. A measurement that reveals the survivor half of the time and otherwise returns an inconclusive flag has the same optimal guessing accuracy of $`3/4`$. To keep only two record values, group the inconclusive flag with either conclusive outcome. The class vectors then have norms $`\sqrt{5}/4`$ and $`1/4`$, yielding $`C_2=(1+\sqrt{5})/4\approx 0.8090`$. Grouping the two conclusive outcomes together instead yields $`1/\sqrt 2`$. Thus two measurements with the same optimal guessing accuracy and the same record cap can preserve different amounts of entanglement.

## Why adaptive operations cannot exceed the law

For a pure state with a qubit reference, the concurrence across the reference cut is $`2\sqrt{\det\rho_R}`$. Two-qubit concurrence is its convex roof [1]. The squared two-qubit concurrences with disjoint qubit subsystems sum to at most the squared concurrence across the reference cut. This is the three-qubit tangle inequality [2] and its multiqubit extension [3].

Consider a replay node whose two-qubit input is $`\rho_{RQ}`$. A preflag encoding instrument can produce a classical outcome $`z`$ and the candidate wires. Let $`c_j`$ denote the mean concurrence after the survivor is $`j`$ and its flag-dependent decoding instrument has run, with the remaining classical outcomes still available. Then

```math
\left(\sum_{j=0}^{m-1}c_j^2\right)^{1/2}\le C(\rho_{RQ}).
```

To see this, first let the input be pure and refine the encoding instrument to single Kraus operators. Each refined branch yields a pure state of the reference and the candidate wires. Monogamy bounds the Euclidean norm of its vector of pairwise concurrences by $`2\sqrt{\det\rho_R^{z}}`$. The norm of the averaged vector is bounded by the average of these branch norms. The average reference state is the original reference state, since the encoder is trace-preserving when the outcomes are ignored. The function $`2\sqrt{\det\rho}`$ is concave on qubit density matrices since it equals $`\sqrt{1-\|\mathbf r\|^2}`$ in Bloch coordinates. Thus the averaged norm is at most the initial concurrence. For mixed input, use a pure-state decomposition attaining the convex roof. Convexity of concurrence bounds each conditional mixed branch by its refined average, and the triangle inequality extends the pure-input result to the decomposition. The same pure-decomposition and reference-concavity argument shows that any local decoding instrument on a single surviving qubit cannot increase its average concurrence. A copied classical outcome can control each decoder independently in this argument.

Now fix the record $`b`$. At a node with prior flags $`h`$, let $`q_h`$ be the vector of joint weights for the remaining words compatible with $`b,h`$. Its child vector $`q_{hj}`$ selects the words whose next symbol is $`j`$. Once the record, prior flags and controller's own previous outcomes are fixed, the node's logical state and operations are independent of the remaining suffix. Conditioning on a controller outcome therefore cannot change the relative suffix weights in that subtree.

Induct on the number of remaining rounds. A leaf of weight $`q`$ contributes at most $`qC(\rho_{RQ})`$. At a node, apply the induction hypothesis separately to each child after each classical outcome and average the bounds over those outcomes. The contribution is at most

```math
\sum_j\|q_{hj}\|_2 c_j
\le \left(\sum_j\|q_{hj}\|_2^2\right)^{1/2}\left(\sum_j c_j^2\right)^{1/2}
\le \|q_h\|_2 C(\rho_{RQ}).
```

The initial concurrence is one. At the root of each record, the bound is therefore $`\|q_b\|_2`$. Summing the roots bounds the average concurrence over the complete classical transcript. Convexity also bounds the concurrence after discarding that transcript by the same quantity.


The [routing construction](routing.md) attains this bound on the averaged state. The [memory laws](memory.md) optimize the record for uniform and independent sources.

## References

1. W. K. Wootters, *Entanglement of Formation of an Arbitrary State of Two Qubits*, Phys. Rev. Lett. **80**, 2245 (1998). [Article](https://doi.org/10.1103/PhysRevLett.80.2245)
2. V. Coffman, J. Kundu and W. K. Wootters, *Distributed Entanglement*, Phys. Rev. A **61**, 052306 (2000). [Article](https://doi.org/10.1103/PhysRevA.61.052306)
3. T. J. Osborne and F. Verstraete, *General Monogamy Inequality for Bipartite Qubit Entanglement*, Phys. Rev. Lett. **96**, 220503 (2006). [Article](https://doi.org/10.1103/PhysRevLett.96.220503)
