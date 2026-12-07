# When part of a quantum readout must come first

A quantum source places one excitation in a coherent superposition over two banks of modes. Every mode has equal intensity and an unknown sign. A permutation pairs the left modes with the right ones. If the permutation arrives first, the reader can combine each matched pair at a balanced interferometer. One port reports equal signs and the other opposite signs. The index of the detected pair is already uniformly random.

Now the reader must publicly name the first few bits of that index while the pairing is still unknown. Measuring the entire left address at once would lose the interference that the question will ask for. A gentler instrument selects a block of left addresses while leaving every right address available at a reduced amplitude. It retains exactly enough interference to saturate a bound that applies to every early instrument. Even an arbitrarily large coherent memory faces this limit.

## The mathematical question

* **Input and output.** One quantum state encodes private left and right signs. After announcing a block of left addresses, the reader learns a permutation. It must finish with an address in that block and a sign. The ideal joint law samples addresses uniformly and reports whether the signs at the matched pair agree. Every run enters the score.
* **Resource.** Count the maximum number of coherent levels carried by any branch across the arrival of the question. The reader can retain unlimited classical data and use the full permutation when decoding. The model charges for retained coherent dimension. It imposes no runtime budget.
* **Guarantee.** The score must hold for every preparation and every allowed query. The proofs may draw a random preparation and query to upper-bound the worst-case score. The matching constructions deliver their claimed joint law input by input.

## How the proofs fit together

| Scientific question | Where to read |
| --- | --- |
| What is the cost of each early bit, and which modes must remain distinguishable at the ceiling? | [Optimal joint law and exact coherent dimension](exact-readout.md) |
| How does a collision of two candidate addresses affect the readout? What precision would an experiment need? | [Hashing, relative loss and observable gaps](precision.md) |
| How does near-optimal visibility force almost distinguishable states? Which conditional matrix moment needs three-address information? | [Random-list discrimination, square-root trace bound and affine separation](triple-uniform.md) |
| How much do independent preparations help? How many random bits does a single-copy source need? | [Copy bounds, Walsh preparation and dephasing](copies-and-sources.md) |
| How does the collective two-copy reader compare with one retained level under XOR and affine queries? | [Parity compression and exact finite certificates](two-copy-readout.md) |

Matrix multiplication enters twice. The early instrument and late measurement act in order on a column of complex amplitudes. In the memory converse, the columns of a matrix are the states representing the candidate right addresses. The inner products in its Gram matrix constrain the success of every measurement that tries to distinguish those candidates. The finite checks include two question families for which the first conditional matrix moment agrees and the second differs. [Numerical verification](../verification/README.md)

The sharp constants in the finite-precision memory bound, the exact multi-copy error in general, and efficient implementations of arbitrary late measurements remain open here. A comparison with classical learning would require a specified learning task and matched source access. [Relation to earlier work](../references/README.md)
