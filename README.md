# Predictive Erasure Memory

**How much of a noise history must a controller keep to protect one qubit through future erasures?** In each replay round, the controller encodes a qubit into several wires, one wire survives, and the survivor flag arrives after encoding. A finite classical record from an earlier observation helps the controller predict where the qubit should go.

With a uniformly random binary survivor string, perfect observation before replay, and $`b`$ retained bits for $`n`$ rounds, the exact final concurrence with the original Bell reference is

```math
C_{\mathrm{opt}}=2^{-(n-b)/2},\qquad 0\le b\le n.
```

| Eight binary erasure rounds | Retained bits | Optimal concurrence |
| --- | ---: | ---: |
| No predictive record | 0 | 1/16 |
| Half the history retained | 4 | 1/4 |
| Full history retained | 8 | 1 |

For a noisy observation and a fixed record map, the general answer is the probability-weighted mean Euclidean norm of the posterior over survivor strings. The converse applies to adaptive encoding and decoding with classical measurement outcomes. A single-excitation encoder attains it by dividing its amplitude among the possible survivors according to their remaining squared likelihoods. The same concurrence survives after all flags and internal outcomes are discarded.

## A predictive record for a reusable array

The sister project [Quantum Memory Record Capacity](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity) asks what happens when many sites survive and only vacancies receive fresh zeros. A label groups loss masks that must share one encoder. The full mask arrives after loss.

On eight sites, [three labels are necessary and sufficient](science/preview.md#three-labels-on-eight-sites) to preserve four logical qubits and replenish two zeros after any pair of losses, starting with two further arbitrary residual wires.

With independent loss probability $`1/4`$, raising long-term storage from $`1/4`$ to $`1/2`$ logical qubit per site costs **0.0737613082… preview bits per site per round**. This repository proves [the price of a label](science/preview.md#the-bitwise-inequality). The sister project supplies the [reversible construction and quantum entropy bounds](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md). The mean entanglement infidelity of the whole register must vanish over all trials as the round count $`T`$ grows with $`\log T=o(n)`$ for $`n`$ sites.

## Read the replay science

| Question | Read |
| --- | --- |
| What does the controller know at each step, and what crosses an erasure? | [Replay model](science/model.md) |
| Why does a finite record bound final concurrence, even with adaptive instruments? | [Exact law and monogamy proof](science/concurrence.md) |
| How can a controller attain the bound after discarding the record? | [Single-excitation routing](science/routing.md) |
| How do uniform and nonuniform sources change the memory cost? | [Finite streaming encoder and rate exponent](science/memory.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The result prices predictive information in a sequential, one-qubit interface. Each round permits ideal local operations and fresh ancillas. Exactly one physical qubit survives and no coherent side register crosses the erasure. Concurrence measures entanglement retained with the reference. The theorem gives the optimum for that score and that interface.

## Learn and reproduce

The [Wilde bridge](learning/WILDE_BRIDGE.md) follows Bell coherence through a replay tree and shows how an eight-site preview changes the conditional loss probabilities. The [30-milestone map](learning/MILESTONES.md) and [reading guide](llms.txt) connect the model, proof and construction.

Run the [finite checks](verification/README.md) from the repository root with Python 3.10 or newer.

```bash
python3 verification/check_replay.py
python3 verification/check_preview_labels.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
