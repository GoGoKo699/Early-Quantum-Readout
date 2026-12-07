# Two banks, one early address bit

A memory contains two lists of signs. Each sign is the phase of one address in one of two banks. The source gives the reader a single quantum state and keeps the preparation data. Later, a question pairs each left address with a right address. The ideal answer names a uniformly random left address and reports whether its sign agrees with its partner. What changes if the reader must start naming the address before seeing the question?

## Reading the state

John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018) gives the measurement language needed for this experiment. Chapter 2 describes how a register can yield both a classical outcome and a remaining quantum state. Chapter 3 gives the optimal test between two known state preparations. [Author's edition and chapter downloads](https://cs.uwaterloo.ca/~watrous/TQI/)

| Reading | Meaning in this experiment |
| --- | --- |
| [§2.1, registers and states][ch2] | One bank bit and one address bit label four orthogonal modes. Write their signed amplitudes as a column vector. |
| [§2.2.2, representations of channels][ch2] | The early instrument has one or more Kraus operators for each announced prefix. The squared norm of a branch is its probability. |
| [§§2.3.1–2.3.2, measurements][ch2] | The question selects which two modes interfere. Positive measurement effects give endpoint and sign probabilities. Theorem 2.42 supplies the dilation used in the memory converse. |
| [§3.1, state discrimination][ch3] | Theorem 3.4 bounds the probability of distinguishing two possible inputs. In the copy bound, they differ by flipping one block of right signs. |

The calculations below supply the causal split and the pairing geometry. The [scientific account](../science/README.md) contains their proofs.

## Four modes allow a complete calculation

Use left signs $`(+1,-1)`$ and right signs $`(-1,+1)`$. In mode order left 0, left 1, right 0, right 1, the amplitudes are $`(1,-1,-1,1)/2`$. Each mode alone is equally likely. To read a relative sign, combine a left mode and its matched right mode in their sum and difference basis. With equal input magnitudes, equal signs add at the sum port, and opposite signs add at the difference port.

Let the later question exchange the two right addresses, pairing left 0 with right 1, and left 1 with right 0. Both pairs have equal signs. If the question arrives first, the apparatus returns either left address with probability one half and reports agreement every time. The same apparatus with the identity pairing reports disagreement every time on this input.

Now require the single address bit early. In the branch announcing 0, the first operation keeps left 0, removes left 1, and multiplies each right amplitude by $`1/\sqrt{2}`$. The branch announcing 1 exchanges the roles of the left modes. Summing the two branch probabilities gives one for every input. Branch 0 occurs with probability one half. After normalization its amplitudes in the original mode order are

```math
\left(1/\sqrt{2},\;0,\;-1/2,\;1/2\right).
```

When the exchange question arrives, interfere left 0 with right 1. The left amplitude is $`1/\sqrt{2}`$ and the right amplitude is $`1/2`$. The sum port wins more often. The unused right 0 mode still has probability $`1/4`$; it produces a fair sign and the reader keeps its announced endpoint.

| Outcome conditional on announcing 0 | Probability | Contribution to a correct answer |
| --- | --- | --- |
| Sum port | $`(3+2\sqrt{2})/8`$ | $`(3+2\sqrt{2})/8`$ |
| Difference port | $`(3-2\sqrt{2})/8`$ | 0 |
| Unused right mode | $`1/4`$ | $`1/8`$ |

The conditional probability of agreement is $`(1+1/\sqrt{2})/2`$, about 85.36%. Branch 1 gives the same success. Each early address is exactly uniform. Choosing the identity pairing reverses the correct sign and leaves the success rate unchanged. This calculation verifies an achievable reader on the example. The general converse bounds every reader, including those carrying an unlimited classical record. [Timing law and optimal instrument](../science/exact-readout.md)

## What needs to stay coherent?

Here the early bit names the entire left endpoint. A different optimal implementation can measure everything before the question and use the question to correct a classical sign. The example above demonstrates the timing loss. To see a genuine residual quantum-memory requirement, give each bank sixteen addresses and announce two of the four address bits. Four left addresses remain eligible. The optimal success is then 75%.

If each question translates binary addresses by a common XOR shift, eight coherent levels suffice and are necessary for this accuracy. If the question can also multiply by a nonzero field element before translating in the field of sixteen elements, exact attainment requires twenty levels. These figures mean three and five qubits, respectively, when implemented in registers of qubits. The two experiments have the same achievable accuracy and the same early report length. The larger family permits every pair of distinct right addresses to occur together among the candidates. [Exact memory theorem](../science/exact-readout.md)

## Which difference survives imperfect accuracy?

Arrange the sixteen addresses in a four-by-four affine plane over the field of four elements. Its twenty lines each have four points. A second family regards the same addresses as four-bit strings and uses the 140 two-dimensional binary affine planes. A particular pair belongs to one field line and seven binary planes. Its inclusion probability is thus the same in both families. Three points behave differently. Of the 560 triples, 80 lie on a field line, while every triple lies on one binary plane.

The finite count explains what an observation of pairs misses. The asymptotic proof connects uniform triples to the accuracy of discriminating among right-address states in a late list. At the precision used for the separation, the two families require different numbers of coherent levels. At a fixed fractional loss of parity bias, randomized compression uses the same order of levels in both. [Precision and hashing](../science/precision.md) · [Triple statistics and the separation](../science/triple-uniform.md) · [Finite checks](../verification/README.md)

## Two copies change the interference graph

Now give each bank four addresses and supply two copies of the same phase state. The equal-address terms of the two-copy expansion share one sign-independent vector. The two orders of each distinct pair share a second kind of vector, whose phase is the product of that pair's signs. One empty label and 28 pair labels therefore suffice. The signs stay private.

Fix an early block and its two queried edges. The empty label couples to either edge label. This three-vertex component has one shared amplitude, so the endpoint effects must split its contribution. Apply [Watrous §§2.3.1–2.3.2][ch2] to write the positive effects for the sum and difference on each link and check that their sum uses each label's allocation once. The same calculation on the other components gives the unrestricted visibility. As in [Watrous §3.1][ch3], a signed operator organizes the bias, with the additional choice here of which endpoint to return.

For a single retained level, only the early classical flag selects the endpoint and sign. Comparing all deterministic choices gives a bound for that reader. The XOR receiver with ten levels still has a quantum state when the question arrives. Its four positive late effects sum to the identity for every allowed question. The [two-copy proof](../science/two-copy-readout.md) gives both bounds and the [exact checks](../verification/README.md#two-copy-bounds-and-receivers) verify the effects.

Continue with the [30 milestones](milestones.md) or go directly to [independent preparations and the source model](../science/copies-and-sources.md).

[ch2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[ch3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
