# Memory for a predictive observation

The [finite-record theorem](concurrence.md) makes record design a partition problem. The uniform source admits an exact streaming solution. A separate exponent describes nonuniform independent sources when the controller may process the whole training block before storing its record.

## Uniform replay and a streaming implementation

Suppose $`Y=S`$, and all $`N=m^n`$ words are uniform. A class of $`L`$ words contributes $`\sqrt L/N`$. Splitting a class increases the sum whenever a spare record value is available. The optimum for a fixed number of classes has balanced class sizes, since moving one word from a class of size $`u`$ to one of size $`v`$ increases the sum when $`u\ge v+2`$. Taking $`K'=\min(K,N)`$, $`a=\lfloor N/K'\rfloor`$ and $`r=N-K'a`$ gives

```math
C_K=\frac{(K'-r)\sqrt a+r\sqrt{a+1}}{N}.
```

For $`m=2`$ and $`K=2^b\le 2^n`$, this is $`2^{-(n-b)/2}`$. A buffer deficit of $`n-b`$ bits determines the exact surviving concurrence for this test.

The balanced partition can be computed with one $`K'`$-state register. Read the symbols from most to least significant in base $`m`$. Starting at zero, update the residue $`u\leftarrow (mu+y)\bmod K'`$ for each incoming symbol $`y`$. During replay, when $`\ell`$ symbols remain, interpret $`u`$ as the target residue of the remaining suffix. For prospective next symbol $`j`$, compute

```math
u_j=(u-jm^{\ell-1})\bmod K',\qquad
L_j=\max\!\left(0,1+\left\lfloor\frac{m^{\ell-1}-1-u_j}{K'}\right\rfloor\right).
```

The number $`L_j`$ counts compatible suffixes. Use $`a_j=L_j/\sum_i L_i`$ in the routing isometry. After the survivor flag $`j`$ arrives, replace $`u`$ by $`u_j`$. The round index is public, and the same register carries all persistent dependence on the predictive outcomes and replay flags. The formula specifies ideal rotation angles. It does not assign a gate-synthesis cost to finite-precision implementations.

## Nonuniform independent replay

For perfect prediction and an independent identically distributed word from a finite alphabet law $`p`$, suppose $`K_n=\max(1,\lfloor 2^{nR}\rfloor)`$ for a rate $`R\ge0`$. With logarithms to base two, the block record optimum obeys

```math
\lim_{n\to\infty}-\frac1n\log_2 C_{K_n}
=\min_{\nu\ll p}\left[D(\nu\|p)+\tfrac12\bigl(H(\nu)-R\bigr)_+\right].
```

For an empirical distribution $`\nu`$, let $`N_\nu`$ be its type-class size and $`w_\nu=2^{-n(H(\nu)+D(\nu\|p))}`$ be the common word probability. The method of types gives $`\log_{2} N_{\nu}=nH(\nu)+O(\log n)`$ and a polynomial number of types. If a partition allocates $`L_{b,\nu}`$ words of that type to class $`b`$, its contribution after separating types by the triangle inequality is bounded by $`w_\nu\sum_b\sqrt{L_{b,\nu}}`$. This is at most $`w_\nu\min(N_\nu,\sqrt{K_{n} N_{\nu}})`$. Summing the polynomially many contributions gives the converse exponent. For achievability, select one type and divide its words into $`\min(K_n,N_\nu)`$ balanced classes. Assign all other words arbitrarily. Their joint weights can only increase the class norms. This achieves, up to a constant factor, the selected type's upper bound. Taking types tending to a minimizer gives the limit.

At zero rate the exponent is $`H_2(p)/2`$, where $`H_2(p)=-\log_2\sum_x p(x)^2`$ is Rényi entropy of order two. This also follows directly from $`C_1=\|p^{\otimes n}\|_2`$. The exponent is positive for $`R\lt H(p)`$ and vanishes for $`R\ge H(p)`$. The type argument uses block access before forming the record. The uniform residue construction above supplies an exact streaming implementation for its source model.


## Reference

The type-class estimates use [Csiszár](https://doi.org/10.1109/18.720546).
