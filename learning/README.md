# How much charge crosses each cut?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 6 and 7.

The Schmidt decomposition labels a cut in a Dicke state by the number of excitations already emitted. A finite register can represent only a few such labels. With conservation the allowed labels at consecutive cuts must also form a consistent path.

The first 8 steps establish the objects needed to ask **how much charge crosses each cut?** The remaining 22 develop the argument for **when does limited memory become a path constraint?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Write the amplitudes of a balanced Dicke state.

**M02** · Count its computational basis strings.

**M03** · Define unconditional squared fidelity for a mixed source output.

**M04** · Specify what can survive between consecutive emissions.

**M05** · Resolve local environments into pure output branches.

**M06** · Factor each pure branch across a memory cut.

**M07** · Compute the Dicke Schmidt coefficients at the middle cut.

**M08** · Bound the largest coefficient using central binomial estimates.

## When does limited memory become a path constraint?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Turn the rank constraint into a fidelity upper bound.

**M10** · Choose the terminal weight congruence for modulo counting.

**M11** · Compute completion counts backwards on residues.

**M12** · Check the residue transition is an isometry.

**M13** · Telescope the amplitudes of every allowed string.

**M14** · Evaluate the modulo source overlap at n equal to eight.

**M15** · Bound the sum of shifted binomial coefficients.

**M16** · Define a definite-charge input supply.

**M17** · Relate each prefix weight to the current memory charge.

**M18** · Convert the balanced strings into nearest-neighbor returning walks.

**M19** · Bound the overlap of a branch by its allowed support.

**M20** · Count common neighbors of selected positions on the next slice.

**M21** · Derive the partial-sum inequality for arbitrary allowed positions.

**M22** · Order even and odd sites on the centered interval.

**M23** · Verify simultaneous equality for every partial sum.

**M24** · Prove optimality by induction over time slices.

**M25** · Compute suffix counts on the finite path.

**M26** · Construct the alternating input charges for the emitter.

**M27** · Extend the necessary isometries in each total-charge sector.

**M28** · Diagonalize the path using its sine eigenvectors.

**M29** · Bound the return amplitude using the paired spectral tail.

**M30** · Compare exact symmetric representation with unrestricted approximate preparation.

[Return to the result](../README.md)

## How much memory buys near-perfect emission?

Give the source half as many persistent levels as qubits. Count the balanced strings removed at the lower barrier. Compare with the smallest squared Schmidt coefficient across the middle cut before adding one more memory level.

[Work through the argument](../science/vanishing-error.md) · [Check a finite case](../verification/check_vanishing_error.py)
