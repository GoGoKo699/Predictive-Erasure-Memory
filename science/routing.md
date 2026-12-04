# Single-excitation routing

The [exact law](concurrence.md) bounds the total concurrence for each record by the Euclidean norm of its joint word weights.
The following construction attains that value through the [replay interface](model.md).
Use $`q_h`$ for the vector of joint weights associated with a retained symbol and the revealed prefix $`h`$.

## Routing weights

For nonzero weight at the current node, set

```math
a_j=\frac{\|q_{hj}\|_2^2}{\|q_h\|_2^2}.
```

Use the isometry

```math
\lvert0\rangle\mapsto\lvert0\cdots0\rangle,\qquad
\lvert1\rangle\mapsto\sum_{j=0}^{m-1}\sqrt{a_j}\,\lvert 1_j\rangle,
```

where $`\lvert 1_j\rangle`$ is the single-excitation state on wire $`j`$. It can be implemented by preparing $`m-1`$ wires in $`\lvert 0\rangle`$ and using at most $`m-1`$ two-wire rotations that mix single-excitation states. Upon learning $`j`$, use its survivor as the next logical qubit in the same computational basis. On that branch the effective channel is amplitude damping with excitation transmissivity $`a_j`$. Successive amplitude-damping channels multiply transmissivities. The squared norms telescope, so a full word $`s`$ in record $`b`$ gives $`\sqrt{\eta_{b,s}}=q_b(s)/\|q_b\|_2`$. Zero-probability branches need no prescribed routing.

For a Bell input and total transmissivity $`\eta`$, the final state is

```math
\begin{aligned}
2\rho(\eta)
&=\lvert00\rangle\langle00\rvert+(1-\eta)\lvert10\rangle\langle10\rvert\\
&\quad+\eta\lvert11\rangle\langle11\rvert
  +\sqrt{\eta}(\lvert00\rangle\langle11\rvert+\lvert11\rangle\langle00\rvert).
\end{aligned}
```

Every branch has the same basis and nonnegative Bell coherence. The $`\lvert01\rangle`$ population vanishes, so the concurrence formula gives $`C=\sum_{b,s}q_b(s)\sqrt{\eta_{b,s}}`$ even after mixing the branches. This is $`\sum_b\|q_b\|_2`$. No outcomes have to be selected or preserved in the final state.


See [the streaming implementation](memory.md) when the survivor word is uniform. The concurrence of the two-qubit output follows [Wootters](https://doi.org/10.1103/PhysRevLett.80.2245).
