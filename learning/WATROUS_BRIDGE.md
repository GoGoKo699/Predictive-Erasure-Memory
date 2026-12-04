# From partial trace to erasure routing

An encoder spreads one logical qubit across several physical wires. An erasure leaves one wire intact and tells the controller which wire survived. The encoding choice comes before that flag, so the encoder has to decide how much of the input's entanglement each possible survivor can retain. The protected classical record helps make that decision by predicting the flag sequence.

## Read the textbook anchor

Use John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), in the author's standard manuscript layout.

- **Chapter 2, §2.1.3, pp. 67–68.** Apply the partial trace rule in Eq. (2.30) to discard the erased wires and keep the reference paired with the survivor. [Open the section](https://jhwatrous.github.io/TQI.2.pdf#page=10).
- **Chapter 6, §6.4, Exercise 6.3, p. 385.** Eq. (6.437) defines entanglement of formation by minimizing the average pure-state entanglement over decompositions of a mixed state. Part (b) asks why local operations and classical communication cannot increase it. Follow the same proof strategy with qubit linear entropy to understand the tangle used here. [Open the exercise](https://jhwatrous.github.io/TQI.6.pdf#page=76).

Watrous's two registers in the exercise become the inaccessible reference $`R`$ and the controller's quantum system. Before erasure the controller's system consists of all encoded wires. After erasure it consists of one surviving wire. For a pure state across this cut, replace the entropy of the reference state $`\rho_R`$ by $`2(1-\mathrm{Tr}(\rho_R^2))`$. Minimize its average over pure decompositions to define the mixed-state tangle. A local instrument on the controller's side produces conditional reference states whose average equals $`\rho_R`$. Concavity of the linear entropy then bounds the average tangle, even when the controller retains each instrument outcome. For two qubits this tangle equals the square of Wootters's concurrence. [Wootters, 1998](https://doi.org/10.1103/PhysRevLett.80.2245).

## Verify one branch

Start with $`R`$ maximally entangled with the input and encode the input into wires $`A`$ and $`B`$. The encoder fixes $`p\in[0,1]`$ before learning which wire survives. Its isometry is

```math
|0\rangle\longmapsto|00\rangle_{AB},\qquad
|1\rangle\longmapsto\sqrt p\,|10\rangle_{AB}+\sqrt{1-p}\,|01\rangle_{AB}.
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

Continue with the [project milestones](MILESTONES.md), the [converse](../science/concurrence.md), or the [full routing construction](../science/routing.md).
