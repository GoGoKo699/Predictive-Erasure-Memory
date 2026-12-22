# From partial trace to erasure routing

An encoder spreads one logical qubit across several physical wires. An erasure leaves one wire intact and tells the controller which wire survived. The encoding choice comes before that flag, so the encoder has to decide how much of the input's entanglement each possible survivor can retain. The protected classical record helps make that decision by predicting the flag sequence.

## Read the textbook anchor

Use Mark M. Wilde, [*From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), version 8, the open draft of the second edition of *Quantum Information Theory*.

- **§4.3 and Exercise 4.7.8.** Trace out an erased wire and compare the surviving channel with amplitude damping. Below, $`p`$ denotes the probability that an excitation survives. Its damping probability is $`1-p`$.
- **§9.5.** Follow a reference through the channel. The [replay score](../science/model.md#what-the-score-measures) measures concurrence of the final pair. The [array score](../science/preview.md) instead tests fidelity of a whole register entangled with its reference.
- **§§11.7–11.9 and §24.7.1.** Use mutual information and strong subadditivity to compare possible erasures. The ordinary erasure channel reveals the location after encoding. A preview supplies partial information earlier.

For replay, the [concurrence proof](../science/concurrence.md) also uses a property specific to qubits. For a pure state of a reference qubit and the controller's system, concurrence is $`2\sqrt{\det\rho_R}`$, where $`\rho_R`$ is the reference state. For a mixed two-qubit state minimize the average pure-state concurrence over its decompositions. This is the convex roof. A local instrument on the controller's side leaves the average reference state unchanged. Concavity of the pure-state formula in that marginal then bounds the average concurrence, even if outcomes are kept. See [Wootters](https://doi.org/10.1103/PhysRevLett.80.2245) for the two-qubit formula.

## Verify one branch

Start with $`R`$ maximally entangled with the input and encode the input into wires $`A`$ and $`B`$. The encoder fixes $`p\in[0,1]`$ before learning which wire survives. Its isometry is

```math
\begin{aligned}
|0\rangle&\mapsto|00\rangle_{AB},\\
|1\rangle&\mapsto\sqrt p\,|10\rangle_{AB}\\
&\quad+\sqrt{1-p}\,|01\rangle_{AB}.
\end{aligned}
```

If $`A`$ survives, tracing out $`B`$ gives the following density matrix in the ordered basis $`00,01,10,11`$ of $`R,A`$.

```math
\rho_{RA}=\frac12
\begin{pmatrix}
1&0&0&\sqrt p\\
0&0&0&0\\
0&0&1-p&0\\
\sqrt p&0&0&p
\end{pmatrix}.
```

The population $`\tfrac12(1-p)`$ comes from the excitation lost with $`B`$. The off-diagonal term $`\tfrac12\sqrt p`$ survives because both contributing amplitudes have $`B`$ in $`|0\rangle`$. Wootters's two-qubit formula gives $`C(R,A)=\sqrt p`$. Tracing out $`A`$ instead gives $`C(R,B)=\sqrt{1-p}`$. The two squared concurrences sum to one, which saturates the monogamy bound for this encoded Bell pair. [Osborne and Verstraete, 2006](https://doi.org/10.1103/PhysRevLett.96.220503).

The branch is an amplitude-damping channel with excitation survival probability $`p`$. Its parameter multiplies through repeated rounds, so concurrence along a replay path is the square root of the product of its successive survival parameters. For example, suppose the current record gives three equiprobable candidate flag strings $`AA`$, $`AB`$, and $`BA`$. Assign $`2/3`$ of the squared amplitude to $`A`$ at the first encoding. After $`A`$ survives, split equally between $`A`$ and $`B`$. After $`B`$ survives, route the entire excitation into $`A`$. Each possible path then gives concurrence $`1/\sqrt 3`$, with the squared amplitude distributed equally across the three paths.

## Connect the example to the theorem

The partial trace explains what each individual survivor receives. Multiqubit monogamy bounds the sum of squared concurrences over alternative survivors. Applying this bound at each revealed prefix gives a squared-concurrence budget for the whole tree, including classical feed-forward. A weighted W-state encoding spends that budget along the branches. For a known posterior over complete flag strings, allocating each subtree its share of the sum of squared posterior probabilities attains the optimum. The posterior comes from the stored record and the noise model. The splitting weights are chosen by the controller and do not change the flags' probabilities.

## What does a label reveal about eight sites?

Keep the idea of a record that groups several possible events. Change the experiment to an eight-site array with four logical qubits, two clean zeros and two arbitrary residual wires. Two sites will disappear. A monitor sends one label before encoding. After the loss the controller sees the exact pair, gets two zeros at the vacancies and uses array unitaries to recover the data.

Suppose the 28 pairs are equally likely. The [three-label construction](../science/preview.md#three-labels-on-eight-sites) sends label 1 whenever the pair hits site 1 or 2. Thirteen pairs qualify. The controller can park the residual wires on those two sites and protect the other six against one loss. The label also changes what one site tells us about the next.

| Information available to the calculation | Chance of losing site 2 |
| --- | ---: |
| Label 1 alone | 7/13 |
| Label 1 and site 1 lost | 1/7 |
| Label 1 and site 1 intact | 1 |

If site 1 is intact, every compatible pair must hit site 2. If site 1 is lost, its partner is uniform over seven sites. The controller has only the first row when choosing the encoding. The other rows show how to calculate the remaining uncertainty one bit at a time.

For the [large-array bound](../science/preview.md#the-preview-rate), the original losses are independent and the label can induce correlations. The same conditional probabilities enter the entropy chain rule. The cost of revealing a placement depends on how much uncertainty the label removes. The replay formula for one surviving qubit cannot price this task because many wires survive and the whole register must retain its entanglement.

Continue with the [project milestones](MILESTONES.md), the [replay converse](../science/concurrence.md), the [routing construction](../science/routing.md) or the [array proof](../science/preview.md).
