# Early Quantum Readout

How much can a quantum memory still reveal after it has announced part of its answer? A receiver holds one phase-encoded state. A later question pairs each of its left addresses with a right address. The receiver must report a uniformly sampled left address and the relative sign of the matched modes. Every trial counts.

Announcing $`h`$ leading address bits before the pairing arrives fixes the best possible worst-case probability of a correct sign:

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
