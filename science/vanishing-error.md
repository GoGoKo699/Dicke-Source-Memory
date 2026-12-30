# How much memory buys near-perfect emission?

Use the [sequential model](result.md), even $`n`$ and unconditional squared fidelity to the balanced Dicke state. Let $`e=1-F`$ denote optimal infidelity for either class of source and $`D`$ the number of persistent levels. Define

```math
I(z)=\tfrac12[(1+z)\ln(1+z)+(1-z)\ln(1-z)]
```

on $`[0,1]`$, taking $`0\ln0=0`$. For every sequence with $`D/\sqrt n\to\infty`$ and $`D\le n/2`$,

```math
-\ln e=(1+o(1))n I(2D/n).
```

At $`D=n/2+1`$ both classes can emit the target exactly. Conversely if $`D/\sqrt n`$ stays bounded along a subsequence then the unrestricted error is bounded below by a positive constant there. Thus vanishing error occurs precisely above the square-root scale.

## A conserving construction with exponentially small error

Each balanced walk in the [optimal conserving source](result.md) stays on the integer path from $`1-D`$ through $`D`$. A discarded walk must touch $`-D`$ or $`D+1`$. Reflect a suffix after the first hit of the specified barrier. This bijects returning walks touching the barrier with unrestricted walks ending at twice its position. Therefore

```math
e_{\rm free}\le e_{\rm cons}\le
\frac{\binom{n}{n/2+D}+\binom{n}{n/2+D+1}}{\binom{n}{n/2}} .
```

The estimate is a union bound. It does not assume independent visits to the two barriers. The suffix-count isometries of the finite construction attain the surviving fraction without external postselection.

## Why an unrestricted source cannot beat the exponent

Write $`m=n/2`$. Across the middle cut the target has squared Schmidt coefficients

```math
p_j=\binom mj^2/\binom{2m}m,\qquad 0\le j\le m .
```

Each refined branch has Schmidt rank at most $`D`$, even with classical feedback. The sum outside the largest $`D`$ coefficients lower bounds the infidelity. Since $`p_j`$ decreases with distance from $`m/2`$, the right tail starting at $`j_0=\lceil(m+D)/2\rceil`$ is available as a lower bound. In case of ties choose the left member among the retained coefficients. This endpoint convention keeps $`j_0=m`$ when $`D=m`$.

First suppose $`D\ge n/4`$. The single mass $`p_{j_0}`$ has logarithm $`-n I(2D/n)+O(\ln n)`$ by the binomial entropy bounds. Rounding by at most one changes the exponent by at most $`O(\ln n)`$ even at the last lattice point. The same estimate holds for the first ratio in the reflection bound, which dominates the second. Here the leading exponent is linear in $`n`$.

For $`\sqrt n\ll D\lt n/4`$ a logarithmic error in $`n`$ could swamp the desired exponent. Stirling estimates away from the edges instead give the first reflection ratio within absolute constant factors of $`e^{-nI(2D/n)}`$ and

```math
p_{j_0}\asymp n^{-1/2}e^{-nI(2D/n)}.
```

Retain $`\max\{1,\lfloor n/(16D)\rfloor\}`$ consecutive tail masses starting there. Each is within a constant factor of the first because $`p_{j+1}/p_j=((m-j)/(j+1))^2`$ and the accumulated log decrease is $`O(1)`$ over this range. Thus the lower bound is a constant times $`(\sqrt n/D)e^{-nI(2D/n)}`$. The logarithmic remainder $`O(1+\ln(D/\sqrt n))`$ is negligible compared with $`nI(2D/n)\ge2D^2/n`$. For $`D\le C\sqrt n`$ instead, an interval of order $`\sqrt n`$ masses just beyond the central list each has order $`n^{-1/2}`$ with a constant depending on $`C`$. That proves the claimed obstruction.

## Inverting the law

For target infidelity $`\epsilon_n\to0`$ with $`\ln(1/\epsilon_n)=o(n)`$, expansion at zero and monotonicity give both minimum memory sizes asymptotic to

```math
\sqrt{n\ln(1/\epsilon_n)/2}.
```

For $`\ln(1/\epsilon_n)/n\to a\gt0`$ the minimum dimension divided by $`n`$ tends to $`I^{-1}(\min\{a,\ln2\})/2`$. As a check, at $`D=n/2`$ the two bounds coincide exactly at $`1/\binom{n}{n/2}`$. For any strictly larger exponential demand than $`\ln2`$ per qubit, one must use the exact dimension eventually.

The [exact matrix-product representation](https://arxiv.org/abs/2408.04729) and [symmetry of exact tree representations](https://arxiv.org/abs/1307.1522) address the endpoint. This argument treats the approach to it. It leaves the optimal unrestricted crossover at fixed $`D/\sqrt n`$ open.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_vanishing_error.py) with `python3 verification/check_vanishing_error.py`. Its final line ends in `OK`. The integer counts test all even lengths through 60. The moderate-deviation statement uses uniform tail estimates.

[Learning route](../learning/README.md) · [Project overview](../README.md)
