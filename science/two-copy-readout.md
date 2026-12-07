# Two-copy early readout at four addresses per bank

The receiver gets two physical copies of one private-sign phase state. It announces one leading left-address bit before it learns a permutation. After the query it returns a left address consistent with the announced bit and a prediction of the matched relative sign. The endpoint must be exactly uniform for each input and query. Every trial counts.

Let $`V`$ be twice the sign success probability minus one. With exact uniformity the joint TV error is the wrong-sign probability, $`(1-V)/2`$. The target TV $`0.06`$ requires $`V\ge0.88`$.

| Query and announcement | Best unrestricted visibility | One retained level | Certified threshold receiver |
| --- | ---: | ---: | --- |
| XOR shift, one leading bit | $`0.89302742381947`$ | $`0.732376\le V\le0.758878125`$ | $`D=10`$, TV $`\lt 0.057817`$ |
| Field affine over $`\mathbb{F}_4`$, one leading bit | $`0.89302742381947`$ | $`V\le0.7226`$ | $`D=13`$, TV $`\lt 0.058723`$ |
| Entire endpoint disclosed | $`\sqrt{31}/8=0.6959705454`$ | $`\sqrt{31}/8`$, attained | $`D=1`$ attains the unrestricted optimum |

A rank-sensitive XOR converse rules out $`D\le3`$. It applies to the affine family because that family contains all shifts. The certified intervals at TV $`0.06`$ are $`4\le D_{\rm XOR}\le10`$ and $`4\le D_{\rm affine}\le13`$. The exact threshold dimensions remain open. Searches found visibility $`0.878896`$ with nine XOR levels and $`0.878046`$ with twelve affine levels, below the required $`0.88`$. The converse applies only through dimension three.

## Input representation and symmetry

Number the left sites $`0,1,2,3`$ and the right sites $`4,5,6,7`$. The source state is $`\sum_k s_k|k\rangle/\sqrt{8}`$ with private signs $`s_k\in\{-1,+1\}`$. An isometry on the supplied two-copy span yields

```math
|\phi_s\rangle=\sum_{A\in\mathcal{P}}a_A s_A|A\rangle,\qquad
\mathcal{P}=\{\varnothing\}\cup\{\{k,l\}:k\lt l\}.
```

The amplitudes are $`a_\varnothing=1/\sqrt{8}`$ and $`a_{\{k,l\}}=1/\sqrt{32}`$. Here $`s_A=\prod_{k\in A}s_k`$. The empty label is the normalized sum over equal-copy addresses. Each pair label represents the normalized symmetric vector of the two orderings. The 29 orthogonal labels carry total mass $`1/8+28/32=1`$. This fixed isometry acts directly on the two supplied specimens.

For an edge $`e=\{i,4+j\}`$, the signed input moment under uniform private signs is

```math
M_e=\mathbb{E}_s[s_e|\phi_s\rangle\langle\phi_s|]
    =[a_Aa_B\,\mathbf{1}_{\{A\triangle B=e\}}]_{A,B\in\mathcal{P}}.
```

An average over signs and queries upper-bounds worst-case visibility. Refine the Kraus outcomes of any early instrument into classical flags. Each refined Kraus map $`K`$ has rank at most the retained dimension $`D`$. If $`F_{e,+},F_{e,-}`$ are its delayed effects, the branch contributes $`\sum_e\mathrm{tr}[(F_{e,+}-F_{e,-})KM_eK^\dagger]`$.

Sign-character twirling averages over sign twists and corrects the reported sign by the twist on the output edge. Independent translations relabel the two banks and act transitively on pairs $`(\pi,i)`$ for the XOR family. For affine maps also multiply right addresses by a nonzero field element. Each relabeling maps legal pairs to legal pairs. If the receiver returns sign $`b`$, its twirled output mass on $`(i,b\,s_{\{i,4+\pi(i)\}})`$ is constant over signs, queries and endpoints. This gives exact endpoint uniformity and converts an average visibility into a pointwise guarantee.

## Unrestricted optimum

For each announced prefix $`v`$, the sign-twirled early effect $`Q_v`$ is diagonal. With unrestricted memory one can use the canonical filter $`Q_v^{1/2}`$. To see this, pull the original flagged decoder back to effects that sum to $`Q_v`$, then conjugate them by its inverse square root on its support. Address translations and within-block symmetry reduce the diagonal to two variables for $`v=0`$.

- The empty label, right-only pairs and left pairs crossing prefixes have weight $`1/2`$.
- The active left pair has weight $`p`$, and the other left pair weight $`1-p`$.
- A mixed pair has weight $`q`$ when its left site lies in the announced prefix and $`1-q`$ otherwise.

For a fixed query, join parity labels that differ by either eligible edge. Put $`w_A^2=a_A^2(Q_v)_{AA}`$. In any nontrivial bipartite component let $`L,R`$ be the total masses on its two parts. Its visibility is at most $`2\sqrt{LR}`$. A diagonal dual for the terminal measurement puts $`w_A^2\sqrt{R/L}`$ on the first part and $`w_A^2\sqrt{L/R}`$ on the second. Each signed outcome connects disjoint pairs, so domination of an effect's signed moment reduces to positive $`2\times2`$ blocks. Zero weights follow by a limit.

The nontrivial components are a three-vertex star, a four-cycle and eight single edges. To attain the bound on the star, split the empty label equally between endpoint choices. In the four-cycle, split each of the left- and right-pair centers equally between endpoint choices. For each tail, allocate between its two incident links in proportion to the centers' masses. For a link whose endpoint allocations are $`\alpha,\beta`$, use the two effects generated by $`(\sqrt\alpha|A\rangle\pm\sqrt\beta|B\rangle)/\sqrt{2}`$. These give exactly the visibility $`2\sqrt{LR}`$. An isolated label may supply any eligible endpoint and a fair sign.

Including both early prefixes gives

```math
V(p,q)=\frac{(4+2\sqrt{2p+1}+4\sqrt{2})\sqrt q+4\sqrt{2}\sqrt{1-q}}{16}.
```

The graph and weights depend only on the two distinct right partners, so the formula holds for both query families. The maximum occurs at $`p=1`$ and

```math
\begin{aligned} A &= \frac{1+\sqrt{3}/2+\sqrt{2}}{4},\\ q_\star &= \frac{A^2}{A^2+1/8},\\ V_\star &= \sqrt{A^2+1/8}. \end{aligned}
```

## One level with arbitrary flags

A scalar Kraus row is followed by a choice of one endpoint and a sign for each query. Taking entrywise absolute values only improves the upper bound because $`M_e`$ has nonnegative entries. With $`g=|K|`$, a flag with deterministic endpoint selector $`\sigma`$ contributes at most

```math
g^\mathsf{T} H_\sigma g,\qquad
H_\sigma=\frac{1}{|\mathcal{Q}|}\sum_{\pi\in\mathcal{Q}}M_{e(\sigma(\pi),\pi)}.
```

There are $`2^4`$ XOR and $`2^{12}`$ affine endpoint selectors for each early prefix. A common diagonal $`\Gamma\succeq H_\sigma`$ bounds their sum by $`\mathrm{tr}\Gamma`$, since the squared Kraus entries sum to one for every label. The scripts verify the diagonal inequalities by exact elimination. The XOR script equivalently uses unweighted adjacency and weights the trace by $`a_A^2`$. The affine rank-one script also checks a one-level XOR receiver. Its scalar seed uses the even or odd left endpoint according to the low shift bit and outputs the positive raw sign. The same sign and address twirl gives pointwise visibility $`0.732376`$. This exceeds the affine upper bound $`0.7226`$ and proves a strict separation at one retained level.

## Rank-sensitive XOR converse

For an XOR query the two right partners lie in one right prefix block. Of its single-edge links, four join an active-left/other-right pair label to a right-pair label crossing prefixes. The two queries to the same right block, differing in the low shift bit, split these links into two squares. In a square, fix one outside right address. The four labels are two cross-prefix right pairs $`x,y`$ and two active-left mixed pairs $`u,w`$. The queries score the matchings $`\{xu,yw\}`$ and $`\{yu,xw\}`$. Every one of the four columns has a different two-query string of preferred endpoints. There are four squares across all queries.

For a Kraus flag the columns are $`X_A=a_A K|A\rangle`$. Scale the right-pair columns by $`\sqrt a`$ and the mixed columns by $`1/\sqrt a`$, where $`a=\sqrt{2q}`$. Their edge products stay the same. Write $`m_j`$ for the scaled column norms and $`n_j=m_j^2`$. The unrestricted diagonal budget across the two queries is $`2\sum_j n_j`$.

The signed contribution of an edge is at most both $`2m_rm_s`$ and the sum of its two endpoint-correct masses. In fact, if $`P=F_++F_-`$ is the endpoint effect, then $`-P\preceq F_+-F_-\preceq P`$. Its off-diagonal matrix element has absolute value at most the geometric mean of the two endpoint-correct masses. Interpolate the two resulting bounds with weight $`\theta=7/20`$ on the norm-product bound. The resulting lower bound on the deficit from the unrestricted square budget is

```math
\theta m^\mathsf{T} L_{C_4}m+(1-\theta)\sum_j n_j(2-\|P_{a_j}+Q_{b_j}\|).
```

Here $`P,Q`$ are the endpoint measurements for the two queries. Their subscripts select the column's required endpoint. When upper-bounding total endpoint-correct mass for the given columns, optimize each binary effect separately. Its optimum can be taken to be a projector, by spectral decomposition of the signed density difference.

Two projectors decompose into invariant one- and two-dimensional spaces. At $`D\le3`$ a commuting pair misses at least one of the four endpoint strings. Its deficit diagonal is bounded below by $`(0,0,0,1)`$ up to square symmetry. A two-dimensional block assigns deficits $`1-\cos t`$ and $`1-\sin t`$ to opposite corners, for $`0\le t\le\pi/2`$. One scalar block can eliminate at most one such deficit. Up to symmetry and interchange of sine and cosine the worst-case diagonal has entries $`(0,1-\sin t,1-\cos t,1-\sin t)`$ in cyclic order. The exact rational certificate proves that the displayed quadratic form is at least $`0.09\sum_j n_j`$. It checks the full angle interval by rational bounds on the tangent half-angle.

The local deficit removes $`4.5\%`$ of the crossing-right visibility contribution $`\sqrt q/(2\sqrt{2})`$. The bound uses each strategy's own aggregate $`q`$ and extends to $`q=0`$ by a limit. Optimizing $`q`$ yields

```math
V_{D\le3}\le
\sqrt{\left(A-\frac{0.045}{2\sqrt{2}}\right)^2+\frac18}\lt 0.879\lt 0.88.
```

## Retained-dimension receivers

For a fixed active prefix, the signed matrices separate into a 16-label main block, two six-label spectator blocks (one per inactive left address), and one isolated label. The main block contains the empty label and all pairs of the two active left and four right sites. Each spectator includes pairs of its inactive left site with the six other sites in the main block.

The receiver data give weighted columns $`X_A=a_A K|A\rangle`$ for the main block and four terminal effects per query. Sign and address orbits turn each seed into a physical instrument. Let $`G`$ be the address relabeling group and let $`Z=\{-1,1\}^8`$ be the sign-mask group. Use Kraus maps $`\sqrt{2/(|G||Z|)}\,K U_g D_z`$ and retain the seed and group elements as flags. Announce the original prefix mapped to template prefix zero by $`g`$. Apply the terminal measurement for the transformed query and undo both relabelings on its output. For XOR, include the common leading-bit-preserving shear $`i\mapsto i\mathbin{\mathrm{XOR}}(i\gg1)`$ on both banks to make the cross-prefix right-pair orbit transitive. For affine, independent left translations and right affine maps suffice.

The sign average kills every off-diagonal element of the early Gram. The exact squared-column budgets imply the sum of the early effects is at most the identity after orbit averaging. Complete any residual diagonal weight with basis flags, a uniform left endpoint and a fair sign. The completion supplies an output on every trial.

For inactive left site $`k`$ in a spectator branch, map each active left pair $`\{k,i\}`$ to its own direction with weighted norm $`1/8`$. Map the right pairs $`\{k,4+j\}`$ to right directions with weighted norm $`\sqrt{(1-b)/32}`$, where $`b`$ is the main block's mixed-label allocation. For XOR two right directions indexed by the low bit suffice, and for affine use four orthogonal right directions. After the query apply the two pair interferometers and give a uniform eligible endpoint with a fair sign on any unused space. The spectators contribute $`\sqrt{(1-b)/8}`$ across both announcements. The scripts certify a rational lower bound for this term and the exact rational main score, giving visibility greater than $`0.88436`$ for XOR and $`0.88255`$ for affine. The largest branch determines $`D`$.

## Entire-endpoint control

If the entire endpoint is announced, a query selects one partner for that known left address. Average the decoder over the queries with that partner. Then independently permute all four sites in each bank and twirl the signs. After the announcement, a relabeled partner is a legal late query for the relabeled left endpoint.

The empty label and each right pair allocate $`1/4`$ of their diagonal mass to each announcement. A left pair allocates equally to the two announcements that ask for one of its sites. Only those two can use that pair. Each mixed pair allocates $`q`$ to announcement of its own left site and $`(1-q)/3`$ to each of the other sites. All scored links are disjoint, so their unrestricted visibility summed over the four announcements is

```math
\frac{5\sqrt q+\sqrt6\sqrt{1-q}}{8}.
```

It is maximized at $`q=25/31`$. A scalar Kraus row with positive entries equal to the square roots of the announcement's diagonal weights achieves the same signed score on every link. Twirl the row over signs and addresses, and store only the classical flags. The decoder undoes the known sign twist on the selected edge. This attains $`\sqrt{31}/8`$ with exactly uniform endpoints and one retained level.

## Source and verification

The [copy model](copies-and-sources.md) supplies the timing, retained-memory cost and matched-edge score. [Quantum Context Reuse's parity representation](https://github.com/GoGoKo699/Quantum-Context-Reuse/blob/4d74f018c874bff6fec897a68f6a3349e60fd85f/science/context-reuse.md) gives the two-copy isometry. The [timed-readout comparison](https://github.com/GoGoKo699/Quantum-Context-Reuse/blob/main/science/timed-readout.md) explains what transfers between the two tasks. The state in that work is formed during classical prompt encoding. In the timed readout here, the receiver applies the isometry to two physical specimens with private preparation data.

The [references](../references/README.md) identify the Hidden Matching readout and Watrous's measurement and discrimination framework. The [exact verification instructions](../verification/README.md#two-copy-bounds-and-receivers) give runnable checks for the rational converses and both receivers.
