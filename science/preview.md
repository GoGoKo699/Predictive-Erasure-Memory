# How many bits of warning does a reusable array need?

A predictive record groups possible future events that must share an encoder. In [one-qubit replay](concurrence.md), one wire survives each round and the weights in a group determine the attainable concurrence. In a reusable array, the decoder must protect a whole logical register **and** leave room to encode it again. Two masks in the same group can force incompatible demands on the surviving wires.

The sister project [Quantum Memory Record Capacity](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity) develops the [storage curve, recovery circuit and quantum entropy bounds](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md). This page proves the finite label optimum and converts the entropy bounds to the sharp preview rate. At loss probability $`1/4`$, the cost to store half a logical qubit per site is **0.0737613082… bits per site per round**.

## Three labels on eight sites

Start each round with four logical qubits, two zeros and two arbitrary residual wires. A monitor knows the pair $`E`$ of sites about to disappear and sends one label before encoding. After the loss the controller learns $`E`$ and each vacancy receives a fresh zero. Only array unitaries are available. The goal is exact recovery for every pair and every input, including its reference, with two clean zeros available again. The residual outputs may change.

**The minimum is three labels.** Use the first applicable row.

| Label | Loss condition | What to place on the array | Pairs |
| --- | --- | --- | ---: |
| 1 | Site 1 or 2 lost | Residuals on 1 and 2, code on the rest | 13 |
| 2 | Site 3 or 4 lost | Residuals on 3 and 4, code on the rest | 9 |
| 3 | Both losses in 5–8 | Logical qubits directly on 1–4 | 6 |

For rows 1 and 2, use the $`[[6,4,2]]`$ code with checks $`X^{\otimes 6}`$ and $`Z^{\otimes 6}`$. For a four-bit string $`x`$, form $`v`$ by appending its parity and a zero. Encode by

```math
|x\rangle\longmapsto\frac{|v\rangle+|\bar v\rangle}{\sqrt 2},
```

where the bar flips all six bits. If all six code sites survive, the inverse basis permutation returns the data and two auxiliary outputs. These can serve as the next residuals. Otherwise exactly one code site is lost. Even parity lets the five surviving bits determine the missing bit $`w`$. The sixth bit, reconstructed if necessary, indicates whether to complement the word to read $`x`$. This gives a reversible permutation of the five surviving bits to $`(x,w)`$. The two complementary words have opposite $`w`$, so the output $`w`$ and the lost bit form a Bell pair independent of $`x`$. The other residual output is the surviving reserve wire.

For row 3 the logical qubits are untouched. Put the two residual wires and two zeros on 5–8. The two survivors there can serve as the next residuals. In all three rows the vacancies supply both fresh zeros, so the operation repeats. Three fixed reserve pairs would miss a pair outside their union. Row 3 changes the **size** of the reserve. Three alternatives cost $`\log_2 3`$ bits in alphabet size, or two bits in a fixed-length binary field.

## Why two labels fail

A single encoder cannot correct three disjoint pairs. To see this, use four Bell pairs with reference $`R`$ and take the two input residuals maximally mixed, purified by $`G`$. Then $`S(G)=2`$ and the joint state of reference, array and purifier is pure. Write site sets also for their quantum registers. Exact correction of $`E`$ forces $`I(R;GE)=0`$ by data processing, so the survivors $`C_E=E^c`$ have entropy $`4+S(GE)`$.

Suppose disjoint $`E,F`$ are both correctable under that encoder. Let $`D`$ be the four sites surviving both. Purity, independence of $`R`$ from $`F`$ and subadditivity give

```math
\begin{aligned}
 S(D\mid GE)&=S(RF)-S(GE)\\
 &=4+S(F)-S(GE)\\
 &\ge 4+S(C_E)-4-S(GE)=4 .
\end{aligned}
```

This is the exact disjoint case of [the two-mask bound (1)](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md#two-possible-losses). For a third pair $`H\subset D`$, the chain rule and strong subadditivity give $`4\le S(H\mid G)+2`$. Thus $`S(GH)=4`$. Correcting $`H`$ would require eight bits of entropy on its six survivors.

Color each edge of the complete graph on eight sites by one successful label. With two colors, remove vertex-disjoint paths of two differently colored edges until two paths have been taken or none remains.

- After two paths, take the edge on the two remaining vertices and one edge of its color from each path.
- After one path, the remaining five vertices form a monochromatic clique. Take two disjoint edges there and one of that color on the path.
- With no such path the whole graph is monochromatic.

Each case gives three disjoint pairs of one color, a contradiction. The [finite check](../verification/README.md) verifies coherent recovery for all 28 masks and enumerates the forbidden matchings.

## Two masks under one label

For the asymptotic question, let the $`n`$ sites be lost independently with probability $`0\lt p\lt 1/2`$ each round. Start with $`k`$ logical qubits and zeros. The monitor compresses the next mask to at most $`2^{nB}`$ labels before encoding. The full mask arrives after loss. The array has only unitaries and zero refills at vacancies, with no protected wires, measurements or elective discards. Require vanishing entanglement infidelity of the entire register at readout, averaged over all trials, as $`T\to\infty`$ with $`\log T=o(n)`$. Here $`K=\lim k/n`$ is the storage rate and $`B`$ is the preview budget in bits per site per round. We take the infimum of limiting preview rates. All logarithms are base two.

Fix the available classical history $`L`$, including the current label. A label can correlate loss bits even though the original mask is independent across sites. Generate two masks $`E,F`$ from their common conditional law, one site at a time in an order fixed by $`L`$. Let $`q,r`$ be the next loss probabilities given their respective prefixes. At each site take a fresh uniform draw on the unit interval. Put the first loss event at the left end and the second at the right end. The probabilities of joint loss and joint survival are respectively

```math
z=\max(0,q+r-1),\qquad 1-q-r+z.
```

The proof alone uses the second mask. The encoder sees only $`L`$. Let $`G`$ purify the pre-loss array and reference, and write $`E_{\lt i}`$ for earlier sites lost under $`E`$. Define

```math
\begin{aligned}
x&=\tfrac12[1-S(A_i\mid G A_{E_{\lt i}})],\\
y&=\tfrac12[1-S(A_i\mid G A_{F_{\lt i}})],\\
W&=(1-q-r+z)(x+y)/2-z .
\end{aligned}
```

A qubit's conditional entropy lies between $`-1`$ and $`1`$, hence $`x,y\in[0,1]`$. Put $`d=1-p-K`$. The [storage entropy bounds (2)–(4)](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md#accounting-for-lost-entropy) imply

```math
\begin{aligned}
\mathbb E(qx)=\mathbb E(ry)&=p/2+o(1),\\
\mathbb E W&\le d-p+o(1).
\end{aligned}
```

The average includes a uniform round and site, the classical history and both coupled prefixes. The first line counts the entropy change of all lost systems across the run. The second charges the entropy required on sites surviving both masks. Neither line assumes that the encoder uses reserve sites.

## The bitwise inequality

Take $`0\lt a\lt b\lt1`$ with $`a+b\le1`$. Use binary relative entropy

```math
D_a(q)=q\log\frac{q}{a}+(1-q)\log\frac{1-q}{1-a}.
```

Set the coefficients to

```math
\begin{aligned}
\gamma&=\log\frac{b(1-b)}{a(1-a)}\ge0,\\
\tau&=\log\frac{1-a}{1-b}\gt0.
\end{aligned}
```

**Inequality (5).** For every $`q,r,x,y\in[0,1]`$ and the overlap $`z`$ above,

```math
D_a(q)+D_a(r)\ge\gamma(qx+ry)-2\tau W.
```

The right side is affine in $`x,y`$, so check the four vertices. At $`x=y=1`$ the slack is $`D_b(q)+D_b(r)`$ because

```math
D_a(q)-D_b(q)=(\gamma+2\tau)q-\tau .
```

If $`q+r\ge1`$, joint survival has zero probability and that vertex maximizes the right side. If $`q+r\le1`$, the zero vertex follows from nonnegativity of relative entropy. At $`(x,y)=(1,0)`$ the slack is

```math
\begin{aligned}
&D_a(q)-(\gamma+\tau)q\\
&\quad +D_a(r)-\tau r+\tau .
\end{aligned}
```

For any real $`u`$, subtracting $`uv`$ from $`D_a(v)`$ changes the reference parameter to $`a2^u/(1-a+a2^u)`$ and adds the constant $`-\log(1-a+a2^u)`$. Apply this with $`u=\gamma+\tau`$ and $`u=\tau`$. The resulting lower bound on the slack is

```math
\begin{aligned}
&\tau-\log(1-a+b)\\
&\quad-\log\!\left(1-a+a\frac{1-a}{1-b}\right)\\
&=-\log(1-(b-a)^2)\gt0 .
\end{aligned}
```

Swapping the masks proves the remaining case. At $`a=1/6`$ and $`b=1/2`$ the only equality points $`(q,r,x,y)`$ are $`(a,a,0,0)`$ and $`(b,b,1,1)`$. Indeed, the mixed vertices have positive slack, and the two other vertices reach equality at different probability pairs. This strict separation enters the proof of [what an optimal preview reveals](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md#what-an-optimal-preview-reveals).

## The preview rate

Write $`h`$ for binary entropy. By the classical chain rule, $`n\mathbb E h(q)`$ is the average conditional mask entropy given $`L`$. The label can remove at most $`nB`$ bits from the independent mask entropy $`nh(p)`$. Since $`\mathbb E q=\mathbb E r=p`$ and both masks have the same law, averaging (5) gives **bound (6)**.

```math
\begin{aligned}
B&\ge h(p)-\mathbb E h(q)\\
 &=\mathbb E D_a(q)-D_a(p)\\
 &\ge\gamma p/2+\tau(p-d)-D_a(p)-o(1).
\end{aligned}
```

For $`0\lt d\lt1/2`$, put $`d_*=(1-\sqrt{1-2p})/2`$. Use the [storage construction](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/6f5fdbd9cf77947deba4f686352dd94256839aa7/science/preview.md#the-storage-curve) with reserve fraction $`s`$ and loss probabilities $`a,b`$ within the active and reserve blocks.

| Regime | $`s`$ | $`a`$ | $`b`$ |
| --- | --- | --- | --- |
| $`d\ge d_*`$ | $`d`$ | $`p/[2(1-d)]`$ | $`p/(2d)`$ |
| $`d\lt d_*`$ | $`(p-d)/(1-2d)`$ | $`d`$ | $`1-d`$ |

Both rows give $`(1-s)a+sb=p`$ and $`s(2b-1)=p-d`$. In the first row $`sb=p/2`$, while in the second $`\gamma=0`$. Using the identity for $`D_a-D_b`$, the limiting lower bound in (6) becomes

```math
\begin{aligned}
&sD_a(b)-D_a(p)\\
&\quad = h(p)-(1-s)h(a)-s h(b).
\end{aligned}
```

This is exactly the mutual information between a loss bit and the binary choice of reserve membership. The construction attains it. Predicting loss on reserve sites alone makes a fraction $`(1-s)a+s(1-b)=d`$ of errors. In the second row the expression becomes $`h(p)-h(d)`$, the binary Hamming rate-distortion function. At $`d=0`$ let $`a\downarrow0`$ and $`b=1-a`$ in (6) to obtain $`h(p)`$. For $`d\ge1/2`$ no preview is needed. A rate above $`1-p`$ exceeds the mean surviving width.

For $`p=1/4`$ and $`K=1/2`$, take $`s=1/4`$, $`a=1/6`$ and $`b=1/2`$. The optimum is

```math
B_* = h(1/4)-\tfrac34 h(1/6)-\tfrac14 .
```

A quarter of the sites can absorb half the losses. The converse shows that even arbitrary array unitaries cannot lower the cost of reaching this storage rate.
