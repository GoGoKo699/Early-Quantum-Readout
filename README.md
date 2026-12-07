# Early Quantum Readout

How much can a quantum memory still reveal after it has announced part of its answer? A receiver holds one phase-encoded state. A later question pairs each of its left addresses with a right address. The receiver must report a uniformly sampled left address and the relative sign of the matched modes. Every trial counts.

Suppose the questions admit a distribution in which every left address has a uniform right partner. When $`h`$ leading address bits must be public before the question arrives, the best worst-case probability of a correct sign is

```math
P_{\mathrm{correct}} = \frac{1+2^{-h/2}}{2}.
```

| Address bits announced early | Best sign accuracy |
| --- | --- |
| 0 | 100% |
| 1 | 85.36% |
| 2 | 75% |
| 4 | 62.5% |

The device can attain this accuracy for every input while sampling its endpoint exactly uniformly. Classical measurement records are free. The source keeps its preparation data private.

## When do the possible questions change the memory cost?

Take sixteen addresses in each bank and announce the first two address bits. Four left addresses remain possible. The sign is correct with probability 75% at the ceiling. If the late question is a common XOR shift, eight coherent levels across the arrival of the question suffice and are necessary. If it can also multiply by a nonzero element of the sixteen-element field before shifting, the minimum rises to twenty levels. The pairs that can appear together in one question decide which modes must stay distinguishable. [Exact theorem and constructions](science/exact-readout.md)

A second example compares two ways of permuting the same square array of addresses. Both agree on the distribution of every pair and both have the same exact memory cost. What changes is the geometry of a whole list of eligible right addresses. Write $`L`$ for the length of one side, so the array has $`N=L^2`$ addresses and the early report selects one of $`L`$ rows. The following dimensions suffice and are necessary up to constant factors as $`L`$ grows. [Proof of the separation](science/triple-uniform.md)

| Accuracy target | Affine maps over the field with L elements | Affine maps on the binary addresses |
| --- | --- | --- |
| At the visibility ceiling | Exactly $`N+L`$ levels | Exactly $`N+L`$ levels |
| Fraction $`L/(L+1)`$ of the ceiling | $`\Theta(L)`$ levels | $`\Theta(N)`$ levels |
| Fixed relative loss $`0<\delta\le1/4`$ | $`\Theta(L)`$ levels | $`\Theta(L)`$ levels |

Visibility is twice the sign success probability minus one. At $`D=2L`$ coherent levels, the gap in optimal visibility between the two families is of order $`1/\sqrt L`$ for sufficiently large $`L`$. All dimensions count coherent levels. A device using qubits needs the ceiling of the base-two logarithm of that dimension. [Precision and observable gaps](science/precision.md)

## Follow the experiment

* Work a four-mode example from preparation to the two detector ports. [Worked example](learning/bridge.md)
* Follow the argument from the causal order through the memory lower bound and repeated preparations. [Scientific account](science/README.md) · [Thirty learning milestones](learning/milestones.md)
* Compare the results with Hidden Matching, quantum compression and list identification. [Related work](references/README.md)
* Reproduce the small-instance optimization, instruments and affine-plane checks using Python and NumPy. [Verification and expected results](verification/README.md)

```sh
python -m pip install numpy
python verification/check_readout.py
python verification/check_stability.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
