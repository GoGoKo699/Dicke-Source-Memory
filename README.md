# The memory cost of emitting a Dicke state

One apparatus releases n qubits in sequence. It has D levels of quantum memory and wants an equal coherent superposition of every string with exactly half the bits set.

**Enforcing the symmetry of the target can sharply reduce preparation fidelity.** When D is small compared with √n, the best squared fidelity falls from order D/√n to exp(−Θ(n/D²)) if every emission must conserve excitation number and fresh systems have definite charge.

An unrestricted source can count modulo D, putting several total excitation numbers into the same coherent state. A conserving source must keep the running count inside a limited set at every step. Its exact optimal squared fidelity is the fraction of balanced walks confined to a centered path with 2D vertices.

At n = 8 and D = 2 this gives 34/70 for the conserving source. The modulo-two source reaches 70/128.

## How much memory buys near-perfect emission?

Conserving and unrestricted sources require the same leading memory at vanishing infidelity. For a target error $`n^{-a}`$ with fixed $`a\gt0`$ both need asymptotically $`\sqrt{an\ln n/2}`$ levels. They differ sharply below the square-root memory scale. [Proof and example](science/vanishing-error.md)

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with Python 3.10 or later. It compares the path formula with exhaustive time-dependent restrictions through eight emissions.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
