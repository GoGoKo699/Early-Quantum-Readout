# The timing law and the exact cost of coherent memory

## One copy and an early address prefix

Let $`N=2^n`$, let $`0\le h\le n`$, and partition the left address space into $`B=2^h`$ prefix blocks $`S_v`$, each of size $`L=N/B`$. The source gives the reader one state

```math
|\psi_{x,y}\rangle=\frac{1}{\sqrt{2N}}\sum_{i=0}^{N-1}
\big(x_i|0,i\rangle+y_i|1,i\rangle\big),\qquad x_i,y_i\in\{-1,+1\}.
```

It keeps the signs private. The reader announces $`v`$ before receiving a permutation $`\pi`$. It then emits an address $`i\in S_v`$ and a sign $`b`$. The target distribution assigns mass $`1/N`$ to each $`(i,x_i y_{\pi(i)})`$. All outcomes count. The reader can keep an unlimited classical record. Its coherent memory dimension $`D`$ is the maximum Hilbert-space dimension retained in any classical branch across the arrival of $`\pi`$.

Suppose some distribution on the allowed questions satisfies $`\Pr[\pi(i)=j]=1/N`$ for every $`i,j`$. Then the optimal worst-case parity success $`P_*`$ and minimum worst-case total variation distance $`\varepsilon_*`$ are

```math
P_* = \frac{1+B^{-1/2}}{2},\qquad
\varepsilon_* = \frac{1-B^{-1/2}}{2}.
```

**Converse.** Draw the signs independently and uniformly and draw the question from the specified distribution. Refine the early instrument to Kraus operators $`K_k`$ with recorded outcomes $`k`$ announcing $`v=v(k)`$. Granting the refinement to the reader can only help. Write $`\ell_{ki}=K_k|0,i\rangle`$ and $`r_{kj}=K_k|1,j\rangle`$. The second measurement in branch $`k`$ has effects $`E_{ki,+}^{\pi},E_{ki,-}^{\pi}`$. Set $`F_{ki}^{\pi}=E_{ki,+}^{\pi}+E_{ki,-}^{\pi}`$ and $`T_{ki}^{\pi}=E_{ki,+}^{\pi}-E_{ki,-}^{\pi}`$. Then $`\|T_{ki}^{\pi}\|\le 1`$. Expanding the Born probabilities and averaging the independent signs retains just the two cross terms associated with the requested pair. The resulting mean visibility $`V=2P-1`$ is

```math
V=\frac{1}{N}\sum_k\mathbb E_{\pi}
\sum_{i\in S_v}\operatorname{Re}\langle\ell_{ki},T_{ki}^{\pi}r_{k,\pi(i)}\rangle .
```

Set $`A_k=\sum_{i\in S_v}\|\ell_{ki}\|^2`$ and $`C_k=\sum_j\|r_{kj}\|^2`$. The contribution inside the outer sum is bounded by

```math
\frac1N\bigg(\sum_{i\in S_v}\|\ell_{ki}\|\bigg)
\bigg(\sum_j\|r_{kj}\|\bigg)\le \frac{\sqrt{A_k C_k}}{\sqrt B}.
```

Here uniform partners give the product of sums and Cauchy–Schwarz bounds each sum. Completeness implies $`\sum_k A_k\le N`$ and $`\sum_k C_k=N`$. A final Cauchy–Schwarz inequality gives $`V\le 1/\sqrt B`$. The worst-case success is at most this average success. Since the target assigns zero mass to the wrong parity, the observed wrong-parity probability lower-bounds the joint total variation distance.

**Optimal joint law.** For outcome $`v`$ keep the left modes in $`S_v`$, annihilate the other left modes, and multiply the entire right bank by $`1/\sqrt B`$. The corresponding $`B`$ Kraus operators are complete, and every outcome $`v`$ has probability $`1/B`$ on every input. After the question, measure each eligible pair in the basis $`(|0,i\rangle\pm|1,\pi(i)\rangle)/\sqrt2`$. On detecting an unused right mode, emit a uniform address in $`S_v`$ and a fair sign. The unconditional probability at each $`(i,b)`$ equals

```math
p(i,b\mid x,y,\pi)=\frac{1+b\,x_i y_{\pi(i)}/\sqrt B}{2N}.
```

Indeed, the paired modes contribute $`(1+B^{-1}+2b\,x_i y_{\pi(i)}/\sqrt B)/(4N)`$, and the unused modes contribute $`(1-B^{-1})/(4N)`$. This gives the uniform endpoint marginal and the claimed error on every input and every allowed question.

## Coherent memory at the exact ceiling

Assume the uniform-partner distribution has full support on the finite question family and $`L\ge2`$. For each early block $`S_v`$, form a graph $`G_v`$ on right addresses. Distinct addresses are adjacent when they both belong to $`\pi(S_v)`$ for at least one legal question. Let $`\xi_{\mathbb C}(G)`$ be the least dimension of complex unit vectors $`c_j`$ with $`\langle c_j,c_{j'}\rangle=0`$ on every edge. Then the least coherent dimension attaining the optimal worst-case parity success, and likewise the least attaining the optimal joint error, is

```math
D_*=L+\max_v\xi_{\mathbb C}(G_v).
```

**Necessity.** At the ceiling, every inequality in the averaged converse is saturated. Completeness gives $`\sum_k A_k=\sum_k C_k=N`$, so every left column outside its branch's block vanishes and $`A_k=C_k`$ in every active branch. Equality in the two norm-sum inequalities forces equal positive norms within the block and equal positive norms over the right bank. Each block has an active branch because the squared norms of the images of any left basis state must sum to one. Full support forces equality of the matrix-element bound for each eligible $`i`$ and each legal $`\pi`$.

For fixed $`k,\pi`$ omit their indices. In a Naimark dilation write $`T_i=W^*(P_{i,+}-P_{i,-})W`$ and $`F_i=W^*(P_{i,+}+P_{i,-})W`$. Since $`WW^*\preceq I`$, one has $`T_i^2\preceq F_i\preceq I`$. For the unit versions $`u_i`$ of $`\ell_{ki}`$ and $`c_{\pi(i)}`$ of $`r_{k,\pi(i)}`$, saturation gives $`|\langle u_i,T_i c_{\pi(i)}\rangle|=1`$. Self-adjointness and Cauchy–Schwarz imply that both vectors have expectation one under $`F_i`$, hence belong to its eigenvalue-one space. As $`\sum_i F_i=I`$, those spaces for different endpoints are orthogonal.

The $`L`$ left vectors are therefore mutually orthogonal. For each legal $`\pi`$ its $`L`$ right partner vectors are also mutually orthogonal, giving an orthogonal representation of $`G_v`$. To show $`u_i\perp c_j`$ for any $`i,j`$, choose a different left address $`i'\in S_v`$ and a legal $`\pi`$ with $`\pi(i')=j`$. The corresponding vectors lie in orthogonal endpoint spaces for that question. Each branch of block $`v`$ thus needs $`L`$ dimensions for its left vectors and at least $`\xi_{\mathbb C}(G_v)`$ for its right vectors.

**Sufficiency and the joint marginal.** For each $`v`$ choose the unit vectors of a minimum representation in a space orthogonal to left basis vectors $`e_i`$, $`i\in S_v`$. Let $`\chi_z(j)=(-1)^{z\cdot j}`$ be binary Walsh characters, with $`z`$ ranging over all $`N`$ masks. Define

```math
K_{v,z}|0,i\rangle =
\begin{cases}
e_i/\sqrt N & i\in S_v,\\
0 & i\notin S_v,
\end{cases}
\qquad
K_{v,z}|1,j\rangle=\frac{\chi_z(j)c_j}{\sqrt{BN}} .
```

Walsh orthogonality makes $`\sum_{v,z}K_{v,z}^*K_{v,z}=I`$. Retain $`v,z`$ classically. For the selected $`\pi`$, the vectors $`c_{\pi(i)}`$ are orthonormal. Measure the orthogonal modes $`(e_i\pm c_{\pi(i)})/\sqrt2`$ and multiply the raw sign by $`\chi_z(\pi(i))`$.

For a requested right address $`a`$, put $`m_a=\sum_j|\langle c_a,c_j\rangle|^2`$. Each $`j`$ belongs to $`\pi(S_v)`$ with probability $`1/B`$. Averaging Bessel's inequality for the orthonormal sets $`\{c_j:j\in\pi(S_v)\}`$ gives $`m_a/B\le1`$. After summing over $`z`$, the paired outcomes for $`i`$ have total mass $`[1+m_{\pi(i)}/B]/(2N)`$ and signed mass $`x_i y_{\pi(i)}/(N\sqrt B)`$. Give the remaining measurement outcome a fair sign and choose its endpoint in proportion to

```math
d_i=\frac{1-m_{\pi(i)}/B}{2N}\ge0.
```

The $`z`$-summed total mass of block $`v`$ is $`1/B`$, so the remaining mass equals $`\sum_{i\in S_v}d_i`$. If this sum is zero the remaining outcome has probability zero. This postprocessing recovers the full optimal joint law, including when different right vectors overlap.

| Family | Right graph for $`L\ge2`$ | Minimum $`D`$ |
| --- | --- | ---: |
| XOR shifts $`\pi_s(i)=i\oplus s`$ | Disjoint union of $`B`$ cliques of size $`L`$ | $`2L`$ |
| Field affine permutations $`\pi_{a,s}(i)=ai+s`$ over $`\mathbb F_{2^n}`$, $`a\ne0`$ | Complete graph on $`N`$ vertices | $`N+L`$ |

For shifts, each right image of a prefix block is an entire right prefix block, and the same $`L`$ basis vectors can be reused for each clique. For field affine permutations, a unique group element sends two fixed distinct left addresses to any ordered pair of distinct right addresses. Thus every pair is adjacent. A shift uses $`n`$ bits and the two field coefficients can be encoded in $`2n`$ bits.

There is also a shorter shift-specific instrument. Write $`i=(t,w)`$ in high and low bits, use the $`B`$ Walsh masks on the high bits, and set

```math
K_{v,z}|0,(t,w)\rangle=\frac{\mathbf 1_{t=v}}{\sqrt B}|0,w\rangle,
\qquad
K_{v,z}|1,(t,w)\rangle=\frac{\chi_z(t)}{B}|1,w\rangle.
```

The low shift $`s_\mathrm{lo}`$ pairs $`|0,w\rangle`$ with $`|1,w\oplus s_\mathrm{lo}\rangle`$. Correct its interference sign by $`\chi_z(v\oplus s_\mathrm{hi})`$. Walsh orthogonality gives trace preservation and the optimal joint law after summing over $`z`$.

For $`L=1`$, the exact minimum is $`D=1`$ for *any* permutation family with uniform partners. In the graph construction choose all right vectors equal to one unit vector. The block fixes $`i`$ completely, so the two-mode interference measurement can be performed immediately after the early filter, before the question. Retain $`i,z`$ and the raw sign as classical data. After receiving $`\pi`$, correct the sign by $`\chi_z(\pi(i))`$. Thus a private classical record suffices even though the sign to report depends on the future question. For $`N=1{,}024`$ and $`h=6`$, the optimal parity success is $`0.5625`$. Here $`L=16`$, so shifts require 32 coherent levels and field affine questions require 1,040.
