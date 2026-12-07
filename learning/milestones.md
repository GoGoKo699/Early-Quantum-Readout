# Thirty milestones in early quantum readout

The first eleven milestones assemble the source, apparatus and score, ending with a complete four-mode experiment. The next nineteen trace the timing law, the memory converse, the geometric separation and the two-copy comparison. The [worked bridge][bridge] gives the notation and points to John Watrous's *The Theory of Quantum Information*, Cambridge University Press, 2018.

## Background and preliminaries

### M01 · What does the source actually supply?

Identify the bank bit, the address register, and the unknown signs in its amplitudes. The reader receives one state over twice as many modes as addresses per bank. The source retains its preparation data. This fixes what a classical measurement record could possibly contain. [Watrous §2.1][ch2] · [Four modes][bridge]

### M02 · Where can a relative sign be observed?

Start from two equal-magnitude amplitudes in M01. Compute their sum-port and difference-port probabilities and explain why changing one sign exchanges the two outputs. A plain address measurement sees equal squared magnitudes in both cases. [Two-mode readout][bridge] · [Watrous §2.3][ch2]

### M03 · How does a question choose the interference?

Use M02 on each left address paired with its right partner under a known permutation. Trace how a symmetric or antisymmetric output specifies the sign product and how the named left address specifies the entire pair. This gives the reference measurement for a question revealed in time. [Worked exchange and identity][bridge] · [Exact readout][exact]

### M04 · Why score a joint distribution?

Use M03 to compare a reader that reports only one perfectly labeled pair with the desired reader, which names every left address uniformly. Total variation can detect bias in the reported endpoint, the sign error, or both. The probability of any wrong sign alone is always a lower bound for that distance. [Model and timing law][exact]

### M05 · What is already public when the question arrives?

Split an address into a high prefix and low suffix. Announcing the prefix restricts the final endpoint to its block in every subsequent branch. Distinguish this public output from private intermediate outcomes known to the reader. Together M03–M05 define the causal task. [Early report in the worked example][bridge] · [Model][exact]

### M06 · How can one read leave another read possible?

An early Kraus operator maps the input to an unnormalized residual vector. Its norm squared gives the branch probability. Multiple Kraus branches can produce the same public prefix. Adding their probabilities and tracking their residual states implements the public/private distinction in M05. [Watrous §2.2.2][ch2] · [Early instrument][exact]

### M07 · What does an all-trial calculation include?

Use the branch in M06 that announces zero in the four-mode example. Compute the unused right mode's probability and the probability of correct parity when it yields a fair sign. Keeping those trials gives a normalized law and the score in M04. [Worked probability table][bridge]

### M08 · What resource does a quantum level count?

A residual register of dimension D can occupy D mutually orthogonal states per classical branch and uses the ceiling of log₂ D qubits in a qubit implementation. Private classical labels can select among different decoding measurements. Relate this to M06 by writing a classical branch label and its quantum residual separately. [Watrous §§2.1–2.2][ch2] · [Resource model][exact]

### M09 · Which observable tests the reported sign?

For one endpoint take the difference of its positive- and negative-sign measurement effects. Its expectation counts correct versus incorrect mass after multiplication by the target sign. Adding endpoint effects gives an ordinary probability. This turns M04 into quantities that can also be bounded for an arbitrary reader. [Watrous §§2.3.1–2.3.2][ch2] · [Converse][exact]

### M10 · Why does uniform pairing simplify the proof?

Hold a left address fixed and sample a question from a family that sends it uniformly to right addresses. Explain why a sum over its possible partners can be replaced by the mean over the full right bank. This uniformity concerns a single address; later milestones ask how several partners co-occur. [Timing converse][exact] · [Geometry example][bridge]

### M11 · Can the entire experiment be reconstructed from four modes?

For each of the two pairing questions, follow one public branch from its probability through the last sign read. Identify the data available at each time, the full endpoint law, and where the imperfect visibility arises. This joins the state, causal order, and scoring rule of M01–M10. [Four-mode bridge][bridge]

## Narrative and innovation

### M12 · Which early filter preserves the attainable sign signal?

Apply M06 independently to the two banks. The reader projects the left bank onto the announced block and attenuates every right amplitude equally. Check completeness by summing over all early labels and derive the probability of one label. This constructs the memory to be read after the question. [Optimal filter][exact]

### M13 · Where does the square root of the number of blocks enter?

Given M12, the coherent cross term of a matched pair is proportional to the product of its two amplitudes. Splitting right-bank probability among B announcements scales its amplitude by the inverse square root of B. Combine this with the unused-mode completion of M07 to recover the full endpoint and sign law. [Achieving the timing law][exact]

### M14 · How can all early strategies be bounded at once?

Use the signed effects of M09 and average over independent input signs. Terms survive only when their two modes match the sign product in the score. Bound those remaining terms by the norms of the two Kraus columns. The uniform-partner property in M10 now exposes a Cauchy–Schwarz bound over the two banks and over branches. [Single-copy converse][exact]

### M15 · Which operational optimum do the two directions establish?

The construction in M13 keeps every endpoint uniform and has the same success on every allowed input. The average impossibility in M14 supplies a worst-case ceiling. Explain how the wrong-sign event in M04 closes the joint-total-variation bound. [Exact minimax statement][exact]

### M16 · What does equality force about two possible endpoints?

Trace equality from M14 down to each nonzero Kraus branch and each edge. Both matched columns must lie in the eigenvalue-one space of that endpoint's effect. Distinct endpoint effects in one measurement have orthogonal such spaces. This converts an accuracy optimum into a constraint on the quantum levels counted in M08. [Equality conditions][exact]

### M17 · Which right addresses must use orthogonal directions?

Make a graph for an early block. Join two right addresses precisely when they can both be partners of the block in one question. Use M16 to infer that their stored unit vectors must be orthogonal. A graph's complex orthogonal rank is the smallest dimension supporting this assignment. [Graph characterization][exact] · [List identification][refs]

### M18 · How can a graph representation give a physical reader?

Start with the vectors of M17 and use a separate left space. Walsh sign masks, recorded classically, remove interference from unwanted right addresses after summing over the masks. Account for probability left outside the paired subspaces using a fair sign and the required endpoint deficits. This completes the converse with a realizable uniform-endpoint construction. [Graph realization][exact]

### M19 · Why do translations and affine field questions have different costs?

Apply M16–M18 to two families. Translations create disjoint right cliques of size L, the number of remaining endpoints. Affine field questions can map two specified sites to any two distinct partners, giving a complete right graph. Reconstruct the exact coherent dimensions 2L and N + L for L at least two. [Dimension comparison][exact] · [Sixteen-address example][bridge]

### M20 · What changes when the full left address is named early?

Inspect the step in M16 that maps a *different* left address to a specified right site. A singleton block has no such second address. Follow the optimal classical sign correction to see why one coherent level now suffices, although the timing loss in M15 persists. [Singleton block][exact]

### M21 · How can occasional collisions save quantum space?

Allow a fractional loss of optimal parity bias. Hash all right addresses into a smaller set of quantum labels. For a given question count how many eligible partners receive distinguishable bins, and explain how randomized sign masks preserve the relative phase on a retained pair. This relaxes the zero-collision demand implicit in M17. [Hash reader and accuracy][precision]

### M22 · Why does the precision scale matter?

Use M21 to contrast fixed relative tolerance with exact attainment in M19. An allowed relative loss δ means a fraction δ of the ideal parity bias, which itself shrinks with the early report. Convert this to an absolute change in the actual binary score before comparing memory costs. [Finite coherent dimension][precision]

### M23 · How does nearly optimal readout give list identification?

Return to M14 with a reader close to its ceiling. Find why an adequately performing branch must have nearly balanced column norms on average. Its endpoint measurement can then identify a typical unit right vector from the list of eligible partners. This links a physical performance guarantee to discrimination of a list in D dimensions. [Near-optimal branch][triples] · [Watrous §3.1][ch3]

### M24 · What does a Gram matrix reveal about distinguishability?

For the candidate vectors in M23, the nonzero eigenvalues of the Gram matrix also describe the sum of their projectors. Explain why perfect identification corresponds to orthogonal list vectors and why the sum of square roots of the Gram eigenvalues controls average success. This opens a route to a quantitative dimension lower bound. [Gram-matrix estimate][triples]

### M25 · Why do three-address statistics enter that estimate?

Condition on the next address in a list. Uniformity of ordered triples makes the preceding one- and two-address moments equal those of sampling without replacement from the remaining addresses. Identify which matrix second moment these facts control in M24. Pairwise uniformity alone supplies only the first conditional moment. [Triple-uniform converse][triples]

### M26 · Which physical comparison makes that distinction visible?

Regard the same addresses as points of a two-dimensional field plane or vectors of a larger binary affine space. Both affine groups give identical one- and two-partner laws. Use M25 and a line-specific hash to explain why a certain shrinking tolerance allows order √N coherent levels for one family and requires order N for the other. Compare levels and their logarithms in qubits. [Asymptotic separation][triples] · [Sixteen-point counts][bridge]

### M27 · How can extra copies compensate for an early announcement?

Choose the early block uniformly and retain independent preparations. After the question, test each copy for membership in the left block and its right partner set. Each hit permits an exact interference read. Include the probability of all misses and its fair-sign output as in M07. Then expand two copies and distinguish the empty label from the 28 pair labels at eight sites. [Copy construction][copies] · [Two-copy input representation][twocopy]

### M28 · How can state discrimination lower-bound the number of copies?

Reverse every right sign in a chosen block of a reference input. Determine the overlap of the two possible source states and its K-copy power. A suitable question makes a valid reported sign discriminate between them. Explain why averaging the randomized block and reference signs respects the fixed-question scoring rule. For two copies, relate this use of signed differences to the signed link operators and the endpoint effects. [Discrimination reduction][copies] · [Two-copy visibility][twocopy] · [Watrous §3.1][ch3]

### M29 · What could a finite experiment verify?

Separate three checks. A small unrestricted causal optimization tests the timing score in M15, explicit Born probabilities test a reader's output law, and enumeration of sixteen-site questions tests the incidence counts in M26. Identify why the asymptotic converse still needs M23–M25. For two copies, distinguish a numerical search from the rational positivity and normalization checks on the reported receiver. [Verifier][verify] · [Watrous §§2.3.1–2.3.2][ch2]

### M30 · Which scientific claim survives each change in the experiment?

Bring M15, M19, M22, M26 and M28 together. Given a proposed implementation, identify when its address is due, which future pairings it supports, hence what precision and coherent space it needs, and how many independent inputs it receives. Use these quantities to compare the unrestricted score, the one-level separation and the finite-rank bounds. Explain why the certified two-copy receivers give upper bounds on the unknown minimum dimension. [Scientific account][science] · [Two-copy results][twocopy] · [Reproduction][verify]

[bridge]: bridge.md
[science]: ../science/README.md
[exact]: ../science/exact-readout.md
[precision]: ../science/precision.md
[triples]: ../science/triple-uniform.md
[copies]: ../science/copies-and-sources.md
[twocopy]: ../science/two-copy-readout.md
[verify]: ../verification/README.md
[refs]: ../references/README.md
[ch2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[ch3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
