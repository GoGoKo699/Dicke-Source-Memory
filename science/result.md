# A symmetry penalty in sequential preparation

## Model and theorem

Let n be even and let

```math
|D_n\rangle=\binom{n}{n/2}^{-1/2}
\sum_{x:\,|x|=n/2}|x\rangle
```

where $`|x|`$ is Hamming weight. At each step a source releases one qubit, with no further access to it. At most D quantum levels persist between steps, including all coherent control and retained environments. Fresh systems are independent, local operations may depend on time, and classical records and local randomness are allowed. The score is unconditional squared fidelity $`\langle D_n|\rho|D_n\rangle`$. No external postselection is allowed.

In the conserving model each emitted one carries one unit of charge and each zero carries none. Initial memory and fresh supplies have definite charge or incoherent mixtures of charge sectors. Operations admit charge-conserving dilations with such supplies. Classical records are neutral and obtained without a phase reference, for example by reading invariant pointer sectors. No coherent reservoir is available outside the counted memory.

Let $`F_{\rm free}`$ and $`F_{\rm cons}`$ be the best scores. Write A for the adjacency matrix of the path with vertices $`1-D,\ldots,D`$, indexed by their integer labels. Then

```math
F_{\rm cons}=\frac{(A^n)_{0,0}}{\binom n{n/2}}.
```

For $`D=o(\sqrt n)`$ we have

```math
F_{\rm free}=\Theta(D/\sqrt n),\qquad
F_{\rm cons}=\Theta\!\left(
 \frac{\sqrt n}{D}\cos^n\frac{\pi}{2D+1}
\right)=\exp[-\Theta(n/D^2)].
```

The exact path formula refers to integer walks starting and ending at zero. Only D of the 2D vertices have the parity accessible at any given step.

## Unrestricted emission

Refine local channels by Kraus labels and resolve the final memory in a basis. Each resulting pure branch has Schmidt rank at most D across any time cut. Contracting across the memory index expresses the branch as a sum of at most D product vectors. This argument holds with classical feedback because every classical choice has been fixed in a branch. The final score is an average of branch scores.

Across the middle cut the target has squared Schmidt coefficients
$`\binom{n/2}{j}^2/\binom n{n/2}`$, by grouping strings according to their first-half weight. The largest is $`O(1/\sqrt n)`$ by the central binomial bounds. Projecting the target onto the left Schmidt support of a branch bounds its score by the sum of at most D such coefficients.

For the matching order, emit a uniform coherent superposition over all strings of weight congruent to n/2 modulo D. At time t the memory records the prefix weight residue r. Compute backwards the number $`C_t(r)`$ of suffixes completing an admissible string, starting with $`C_n(r)=[r=n/2\bmod D]`$. On each reachable residue the isometry is

```math
|r\rangle\mapsto
\sum_{b=0}^1
\sqrt{\frac{C_{t+1}(r+b)}{C_t(r)}}\,|b\rangle|r+b\bmod D\rangle ,
```

using residue arguments throughout. Distinct inputs have orthogonal outputs for each b. Normalization follows from the counting recursion, and the amplitude products telescope. All strings end at the same residue, so no information about the string remains in memory. The design uses n emissions and at most $`O(nD)`$ classical count updates on integers of at most n+1 bits. The model permits exact rotations and arbitrary known local isometries.

The score is

```math
\frac{\binom n{n/2}}{\sum_{j\in\mathbb Z}\binom n{n/2+jD}} .
```

Binomial coefficients outside their range are zero. For a positive displacement s the ratio to the central coefficient equals a product of factors $`1-(2i-1)/(n/2+i)`$ for $`1\le i\le s`$, at most $`e^{-s^2/n}`$ after multiplication. Reflection gives the other side. The normalized denominator is therefore at most $`1+\sqrt{\pi n}/D`$ by integral comparison. This proves the lower bound without assuming D divides n.

## Why a conserving branch is confined

Refine mixtures to definite charges, resolve each discarded environment in a charge eigenbasis and refine final memory likewise. This is proof bookkeeping. It leaves the unconditional output unchanged. In each branch, the fresh charges and all discarded charges are fixed. After t emissions the prefix weight plus the current memory charge equals a fixed number. Thus at most D prefix weights can have nonzero amplitudes at each time, even with charge degeneracy or adaptive classical control.

For each string let $`y_t=2|x_1\cdots x_t|-t`$. Each bit moves this walk one unit, and balanced strings end at zero. If a branch can contain at most B balanced strings, Cauchy–Schwarz bounds its fidelity by $`B/\binom n{n/2}`$. We must maximize the number of returning walks with at most D allowed positions on each time slice. The allowed sets may move and may be disconnected.

### Counting the optimal paths

Let v list the counts of partial walks at one time, rearranged in nonincreasing order, padded with zeros. Use $`V_r=\sum_{i=1}^r v_i`$ and $`V_0=0`$. At the next time each position receives the sum of its two neighboring counts. For any r distinct next positions there are 2r neighbor incidences, no previous position contributing more than twice. At most r−1 can contribute twice, since only consecutive selected positions at distance two share a neighbor. Therefore the new largest r counts have sum bounded by

```math
2V_{r-1}+v_r+v_{r+1}=V_{r-1}+V_{r+1},\qquad 1\le r\le D .
```

This follows by assigning the largest admissible multiplicities to the largest counts. Missing positions can be padded before taking a maximum. For $`r=D`$ use $`V_{D+1}=V_D`$.

The fixed path from 1−D to D attains **all** these bounds simultaneously. Order its even positions as $`0,2,-2,4,-4,\ldots`$ and its odd positions as $`1,-1,3,-3,\ldots`$, keeping the first D entries of the corresponding list. If the counts are decreasing in that order, the next list in the opposite parity order is

```math
v_1+v_2,\quad v_1+v_3,\quad v_2+v_4,\quad v_3+v_5,\ \ldots .
```

It is again nonincreasing. Its first r terms sum to $`V_{r-1}+V_{r+1}`$. This works also for D=1 by zero padding. Starting with a unit mass at zero, induction gives simultaneous domination of all partial sums for every competing sequence of allowed sets, since the update of the bounds is monotone in those sums. At even n the path’s largest count is the count at zero. It bounds every competitor's return count.

### A conserving source attaining that count

Use the same suffix-count isometry as above, now for paths confined to the fixed interval and ending at zero. Replace each residue transition by $`y\mapsto y+2b-1`$ and assign zero count to illegal transitions. This yields equal amplitudes on precisely the allowed returning walks.

To implement it with physical charge, on the parity slice at t use the D distinct memory charges

```math
q_t=\left\lfloor\frac{D-y_t}{2}\right\rfloor
=\left\lfloor\frac{D+t}{2}\right\rfloor-|x_1\cdots x_t|.
```

They range from zero to D−1. Initialize at $`\lfloor D/2\rfloor`$. At step t+1 supply a qubit in the charge eigenstate of charge
$`\lfloor(D+t+1)/2\rfloor-\lfloor(D+t)/2\rfloor`$.
The sum of the emitted charge b and the next memory charge exactly equals the previous memory charge plus this input. The required isometry on reachable inputs therefore extends to a unitary separately within each total-charge sector. The final charge is fixed by the return to zero. No outcome is discarded conditionally. This proves the finite optimum.

## Size of the penalty

The matrix $`A/2`$ has orthonormal eigenvectors with components $`\sqrt{2/(2D+1)}\sin(\pi rj/(2D+1))`$ at ordinal vertex j, with $`1\le r,j\le2D`$. Their eigenvalues are $`\cos(\pi r/(2D+1))`$, as the sine addition formula verifies. Vertex zero has ordinal D. For even n every spectral term in the return probability is nonnegative. The first term gives a lower bound of order $`D^{-1}\cos^n(\pi/(2D+1))`$.

For the reverse bound pair opposite eigenvalues. With $`a=\pi/(2D+1)`$, for $`1\le r\le D`$,

```math
\frac{\cos^n(ra)}{\cos^n a}\le
\exp[-na^2(r^2-1)/2].
```

Integrate $`(\ln\cos x)'=-\tan x\le-x`$. For $`n\ge D^2`$ the displayed bounds sum to an absolute constant, and every squared component is at most $`2/(2D+1)`$. Dividing the return probability by $`2^{-n}\binom n{n/2}=\Theta(1/\sqrt n)`$ proves the stated order. Since $`-\ln\cos a=\Theta(D^{-2})`$, the prefactor cannot change the exponential order when $`n/D^2\to\infty`$.

## Relation to earlier work

[Sequential generation via matrix product states](https://arxiv.org/abs/quant-ph/0612101) explains the rank constraint. [Dicke states as matrix product states](https://arxiv.org/abs/2408.04729) gives an exact minimal-bond construction. [Singh and Vidal](https://arxiv.org/abs/1307.1522) show that enforcing symmetry need not raise the minimum dimension for exact tree representations of symmetric states. Here a good approximate output may have support on several total charges. Forbidding that freedom has a sharp fidelity cost even along a single open chain.

[Thermal Graph State Scheduling](https://github.com/GoGoKo699/Thermal-Graph-State-Scheduling) varies emission order for mixed graph states. Permutation invariance removes that resource here. Our unrestricted formula is an achievable score, with optimality established in order for small D. The exact walk optimum is for the conserving model.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)
