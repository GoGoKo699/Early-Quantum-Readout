# Related work and bibliography

The late pairing comes from Hidden Matching. The timing question here starts with a supplied state or multiple copies, a compulsory *public piece of the eventual answer*, a later measurement choice, and a uniform distribution of reported endpoints. The coherent dimension is charged between those events in the presence of unrestricted classical records. These assumptions determine which earlier results apply.

## Measurement and quantum memory

1. **John Watrous.** *The Theory of Quantum Information*. Cambridge University Press (2018). Sections 2.1, 2.2.2 and 2.3 give the register, channel and measurement formalism used for every branch of the reader. Theorem 2.42 supplies projector dilation. Sections 2.3.1–2.3.2 also describe the positive terminal effects in the two-copy receivers. Section 3.1, Theorem 3.4 supplies the binary state-discrimination formula used for the copy converse. The [worked bridge](../learning/bridge.md) develops the early-readout experiment from this book. [Author's edition and chapters](https://cs.uwaterloo.ca/~watrous/TQI/)

2. **Manuel A. Ballester, Stephanie Wehner and Andreas Winter.** “State Discrimination With Post-Measurement Information.” *IEEE Transactions on Information Theory* **54**, 4183–4198 (2008). An unknown future basis or label affects which quantum information a receiver needs to retain alongside classical records. Their discrimination framework motivates the split between early processing and the late query. In this project the early public outcome constrains the legal final endpoint, even with unlimited private memory. [Paper](https://doi.org/10.1109/TIT.2008.928276)

3. **Andreas Bluhm, Lukas Rauber and Michael M. Wolf.** “Quantum Compression Relative to a Set of Measurements.” *Annales Henri Poincaré* **19**, 1891–1937 (2018). The required coherent dimension can depend on the family of future observables when classical side information is free. Here the score to be preserved is the maximal visibility attainable after an early address announcement. Different pairing geometries can share that ceiling. [Paper](https://doi.org/10.1007/s00023-018-0660-z)

## Matching, lists and repeated use

4. **Ziv Bar-Yossef, T. S. Jayram and Iordanis Kerenidis.** “Exponential Separation of Quantum and Classical One-Way Communication Complexity.” *SIAM Journal on Computing* **38**, 366–384 (2008). Hidden Matching asks for one matched edge and its parity. The phase-state interference measurement is the starting readout here. The original communication lower bound compares encodings of a classical string. The present receiver is given a specified quantum encoding and must announce part of its chosen edge before learning the pairing. [Paper](https://doi.org/10.1137/060651835)

5. **Jop Briët, Harry Buhrman, Debbie Leung, Teresa Piovesan and Florian Speelman.** “Round Elimination in Exact Communication Complexity.” TQC 2015, *LIPIcs* **44**, 206–225. Exact one-way quantum list identification is characterized by the orthogonal rank of the graph joining labels that can occur together. In the present problem, orthogonality is forced by equality in the noisy readout bound. Achievability must also reproduce a uniform endpoint. The finite-precision comparison instead uses the distribution of candidate lists. [Published paper](https://doi.org/10.4230/LIPIcs.TQC.2015.206) · [Extended version](https://arxiv.org/abs/1812.09290)

6. **Dar Gilboa, Siddhartha Jain and Jarrod R. McClean.** “Consumable Data via Quantum Communication.” APPROX/RANDOM 2025, *LIPIcs* **353**, Article 39. Repeated questions about an encoded input can consume quantum information in asymmetric direct-sum problems. The resource studied by the copy theorem here is the number of independently supplied copies for *one* readout with an early public prefix. [Paper](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.39)

## Learning and source access

7. **Casper Gyurik, Riccardo Molteni and Vedran Dunjko.** “Limitations of measure-first protocols in quantum machine learning.” ICML 2025, *Proceedings of Machine Learning Research* **267**, 21530–21545. The restrictions of a fixed early measurement can separate classes of quantum learning procedures. This project allows arbitrary early instruments, retains a coherent residual system, and scores the joint readout on supplied states. [Paper](https://proceedings.mlr.press/v267/gyurik25a.html)

8. **Eric R. Anschuetz, Hong-Ye Hu, Jin-Long Huang and Xun Gao.** “Interpretable Quantum Advantage in Neural Sequence Learning.” *PRX Quantum* **4**, 020338 (2023). The paper studies quantum recurrent sequence models and their memory requirements. The results here concern measurement timing and coherent dimension. Establishing a learning benefit would also require a task, training model and comparison under matched input access. [Paper](https://doi.org/10.1103/PRXQuantum.4.020338)

A related repository studies how a model that has read a classical prompt can draw independent answers from a learned later query. Its encoder has access to the preparation data. The early-readout experiment fixes the supplied quantum state and lets the late query act on the part of that state retained after the first public output. [Quantum Context Reuse](https://github.com/GoGoKo699/Quantum-Context-Reuse)

The [two-copy proof](../science/two-copy-readout.md) uses the sister project’s odd-multiplicity representation to obtain the 29-label description of the supplied specimens. It evaluates the later matching query after an early public endpoint bit.
The local proofs cover the [timing and graph laws](../science/exact-readout.md), [finite precision](../science/precision.md), [triple-uniform estimates](../science/triple-uniform.md) and [copy bounds](../science/copies-and-sources.md). The comparison above identifies the sources of the main ingredients and related physical questions. It does not establish exhaustive priority.
