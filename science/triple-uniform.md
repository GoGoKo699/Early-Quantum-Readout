# Near-optimal delayed readout under uniform triples

## Statement and model

Let $`N=2^n`$, let $`B`$ divide $`N`$, and partition the left addresses into $`B`$ blocks of size $`L=N/B\ge2`$. The source supplies one copy of

```math
|\psi_{x,y}\rangle=\frac{1}{\sqrt{2N}}
 \left(\sum_i x_i |0,i\rangle+\sum_j y_j |1,j\rangle\right),
 \qquad x_i,y_j\in\{-1,1\}.
```

An instrument announces a block before seeing a permutation $`\pi`$, retains a quantum system of dimension at most $`D`$ per classical branch, and may keep an unrestricted classical record. After seeing $`\pi`$ it returns $`i`$ in the announced block and a sign $`b`$. Its visibility on a fixed input is $`\mathbb E[b x_i y_{\pi(i)}]`$. Let $`D_\delta`$ be the least dimension giving visibility at least $`(1-\delta)/\sqrt B`$ for every legal permutation and every sign string.

Suppose $`N\ge3`$ and there is a distribution on the legal permutations such that the images of any fixed three distinct left addresses are uniform on ordered triples of distinct right addresses. For $`0<\delta\le1/4`$, with absolute implied constants,

```math
D_\delta=\Theta\!\left(\min\{N,L/\delta\}\right).
```

The lower bound also applies under the stronger requirement that the joint endpoint and sign distribution have total variation distance at most $`[1-(1-\delta)/\sqrt B]/2`$ from the uniform, correct-sign distribution. Every wrong sign contributes to that distance. The upper bounds below produce uniform endpoint marginals and attain the stated joint accuracy. For $`N=2`$, the triple condition is vacuous and the order bound follows separately from $`1\le D_\delta\le 2N`$.

## 1. Extracting a vector discrimination problem

Average the score over independent uniform signs and the chosen question distribution. Refine the early instrument into individual Kraus branches $`K_a`$ and grant the decoder their labels. For a branch announcing $`S`$, write $`\ell_i=K_a|0,i\rangle`$, $`r_j=K_a|1,j\rangle`$. If the late effects at endpoint $`i`$ are $`E_{i,+}^\pi,E_{i,-}^\pi`$, set $`F_i^\pi=E_{i,+}^\pi+E_{i,-}^\pi`$ and $`T_i^\pi=E_{i,+}^\pi-E_{i,-}^\pi`$. The $`F_i^\pi`$ form a POVM. A projective dilation writes $`T_i^\pi=V^*(P_{i,+}-P_{i,-})V`$, so $`(T_i^\pi)^2\preceq F_i^\pi`$.

Averaging the signed score cancels all input matrix elements except the matched left–right terms and their adjoints. The branch contributes

```math
\frac1N\,\mathbb E_\pi\sum_{i\in S}
 \operatorname{Re}\langle\ell_i,T_i^\pi r_{\pi(i)}\rangle .
```

Set $`A_a=\sum_{i\in S}\|\ell_i\|^2`$ and $`C_a=\sum_j\|r_j\|^2`$. Branches with $`A_a C_a=0`$ contribute zero. In each remaining branch choose units $`u_i,c_j`$ in the directions of $`\ell_i,r_j`$, with arbitrary units for zero columns, and define

```math
\alpha_i=\sqrt{L/A_a}\,\|\ell_i\|,\qquad
\beta_j=\sqrt{N/C_a}\,\|r_j\|,\qquad
t=|\langle u_i,T_i^\pi c_j\rangle|.
```

Here $`i`$ is uniform on $`S`$, independently of $`\pi`$, and $`j=\pi(i)`$. Uniform one-point marginals make $`i,j`$ independent, even though $`t`$ can depend on the entire permutation. Thus $`\mathbb E[\alpha_i^2\beta_j^2]=1`$. Write $`p_a=\mathbb E\langle c_j,F_i^\pi c_j\rangle`$. Cauchy–Schwarz and $`(T_i^\pi)^2\preceq F_i^\pi`$ give

```math
\mathbb E[\alpha_i\beta_j t]\le\sqrt{\mathbb E t^2}\le\sqrt{p_a}.
```

The branch score is consequently at most $`w_a\sqrt{p_a}/\sqrt B`$, where $`w_a=\sqrt{A_a C_a}/N`$. Completeness gives $`\sum_a A_a\le N`$, $`\sum_a C_a=N`$ and $`\sum_a w_a\le1`$. Some positive-weight branch therefore obeys $`p_a\ge(1-\delta)^2`$ (or take a limit of branches approaching this value). The same argument with integrals covers classical outcome spaces with a density of Kraus operators. Fix such a branch. Its right vectors encode a uniformly selected member of the list $`\{\pi(i): i\in S\}`$. Its average list error satisfies

```math
e=1-p_a\le 2\delta-\delta^2.
```

The decoder may know the full permutation, including the assignment of list addresses to left labels. The estimates below hold for each of its measurements. For any list, $`\sum_{i\in S}\langle c_{\pi(i)},F_i^\pi c_{\pi(i)}\rangle\le\sum_i\operatorname{tr} F_i^\pi\le D`$. In particular $`D\ge(1-\delta)^2 L\ge L/2`$.

## 2. Error forces the Gram matrix close to the identity in trace square root

For a fixed ordered list let $`M`$ have the $`L`$ unit columns $`c_{\pi(i)}`$ and let $`G=M^*M`$. Dilate its endpoint POVM to orthogonal projectors $`P_i`$ and let $`V`$ be the isometry of the dilation. Put $`p_i=\|P_i Vc_{\pi(i)}\|^2`$. The normalized nonzero projections $`d_i=P_i Vc_{\pi(i)}/\sqrt{p_i}`$ are orthonormal. Set $`d_i=0`$ when $`p_i=0`$, so the matrix $`W`$ with columns $`d_i`$ is a contraction. Trace-norm duality yields

```math
\sum_i p_i\le\sum_i\sqrt{p_i}
 =\operatorname{Re}\operatorname{tr}(W^*VM)
 \le\|VM\|_* =\operatorname{tr}\sqrt G .
```

It follows that $`Le\ge\mathbb E[L-\operatorname{tr}\sqrt G]`$.

## 3. A one-vector increment

Let $`X\succeq0`$, let $`c`$ be unit and write $`f(X)=X(I+X)^{-1}`$. With $`C_0=(\sqrt2-1)/(6\pi)`$,

```math
1-\operatorname{tr}\!\left(\sqrt{X+cc^*}-\sqrt X\right)
 \ge C_0\,c^*f(X)c.
```

To verify this, use
$`\sqrt s=(2\pi)^{-1}\int_0^\infty t^{-1/2}\log(1+s/t)\,dt`$ for $`s\ge0`$, obtained by differentiation for $`s>0`$ and continuity at zero. Applying the identity to eigenvalues and using the determinant lemma expresses the left side as the integral of

```math
\log(1+1/t)-\log\!\left(1+c^*(tI+X)^{-1}c\right)
```

with weight $`t^{-1/2}/(2\pi)`$. The difference is nonnegative for all $`t>0`$. The derivative of $`\log(1+u)`$ on $`[0,1/t]`$ is at least $`1/(1+1/t)`$, so the difference is at least $`c^*X(tI+X)^{-1}c/(1+t)`$. For $`1\le t\le2`$ this is at least $`c^*f(X)c/6`$. Integrating just that interval proves the claim, including for singular $`X`$.

## 4. Uniform triples control a conditional second moment

Write $`P_j=c_jc_j^*`$, $`\rho=N^{-1}\sum_jP_j`$, and reveal images of the sites in $`S`$ in a fixed order. Let $`X`$ be the sum of the first $`k`$ projectors, and condition **only on the next address** being $`j`$. Each earlier address is uniform outside $`j`$; two earlier addresses are jointly uniform without replacement outside $`j`$. Put $`R=(N\rho-P_j)/(N-1)`$. Then $`\mathbb E[X\mid j]=kR`$. For two distinct earlier positions with addresses $`a,b`$,

```math
\mathbb E[P_aP_b\mid j]=
 \frac{((N-1)R)^2-(N-1)R}{(N-1)(N-2)}
 =\frac{(N-1)R^2-R}{N-2}.
```

The expression is Hermitian because the average includes both orders. No positivity of the individual products is needed. Since $`P_a^2=P_a`$ and $`(N-1)/(N-2)\le2`$,

```math
\mathbb E[X+X^2\mid j]\preceq 2kR+2k^2R^2.
```

The block matrix with diagonal blocks $`f(X),X+X^2`$ and off-diagonal blocks $`X`$ is positive semidefinite, as diagonalization of $`X`$ shows. Average it conditionally and enlarge its second diagonal block to $`2kR(I+kR)`$. Taking the Schur complement on the support of $`R`$ gives, for $`k\ge1`$,

```math
\mathbb E[f(X)\mid j]\succeq (kR)[2kR(I+kR)]^\dagger(kR)
 =\tfrac12 f(kR).
```

The symbol $`\dagger`$ denotes the Moore–Penrose inverse in this display. For $`k=0`$ the same bound holds with both sides zero. As $`\|R-\rho\|\le1/(N-1)`$ and $`f(A)=I-(I+A)^{-1}`$, the resolvent identity gives $`\|f(kR)-f(k\rho)\|\le k/(N-1)`$. The next address is uniform. Averaging in $`j`$ and writing $`\lambda_s`$ for the eigenvalues of $`\rho`$ (padded with zeros up to $`D`$), we obtain

```math
\begin{aligned}
\mathbb E[c_j^*f(X)c_j]
&\ge \tfrac12\operatorname{tr}(\rho f(k\rho))-\frac{k}{2(N-1)}\\
&=\frac k2\sum_{s=1}^D\frac{\lambda_s^2}{1+k\lambda_s}
 -\frac{k}{2(N-1)}
\ge\frac{k}{2(D+k)}-\frac{k}{2(N-1)}.
\end{aligned}
```

The final inequality is Cauchy–Schwarz and $`\sum_s\lambda_s=1`$. If $`D\le N/8`$, then $`N-1\ge7D`$ and $`k<L\le2D`$, so the last bound is at least $`2k/(21D)`$. Summing the one-vector increment over $`k=0,\dots,L-1`$ telescopes. The final $`X=MM^*`$ has the same nonzero eigenvalues as $`G=M^*M`$, hence

```math
Le\ge\mathbb E[L-\operatorname{tr}\sqrt G]
 \ge\frac{C_0 L(L-1)}{21D}.
```

Combining with $`e\le2\delta`$ gives $`D\ge C_0 L/(84\delta)`$ for $`L\ge2`$. The remaining case $`D>N/8`$ already gives $`D\ge\min\{N,L/\delta\}/8`$. This proves the lower bound with universal constants. The argument does not assume that the four-point or full list law is uniform.

## 5. A matching upper bound for arbitrary permutations

Choose a uniformly random hash $`H`$ assigning addresses independently to $`d`$ bins. Take an independent uniform Walsh label $`z`$ with signs $`\chi_z(j)=(-1)^{z\cdot j}`$. In the branch with announced block $`S`$, use $`L`$ orthonormal left vectors $`e_i`$ and $`d`$ orthonormal right bin vectors $`g_b`$ in perpendicular subspaces. The Kraus map sends the left input column $`i\in S`$ to $`e_i`$ and the other left columns to zero. It sends the right input column $`j`$ to $`\chi_z(j)g_{H(j)}/\sqrt B`$. Multiply each map by the square root of the joint sampling weight for $`H,z`$. The sum of the Kraus squares is the identity because averaging the Walsh signs kills all off-diagonal right terms. Summing the Walsh outcomes at fixed $`H,S`$ gives block probability $`1/B`$ for every input.

Once $`\pi`$ is known, choose one eligible partner uniformly in each occupied bin of $`\pi(S)`$. For each representative $`i`$, measure the two directions $`(e_i\pm g_{H(\pi(i))})/\sqrt2`$, with the known Walsh sign correcting the output. On the orthogonal complement, draw an independent uniform eligible endpoint and a fair sign. The signed mass for a selected endpoint, after averaging over $`z`$, is $`x_i y_{\pi(i)}/(N\sqrt B)`$, because only its own right address survives the Walsh average. The unsigned masses after that average depend only on the bin occupancies and representative choices. The hash and these choices treat the eligible partners exchangeably, so the averaged total mass of each endpoint is $`1/N`$.

The selection probability $`\eta`$ of a fixed eligible endpoint equals the expected fraction of occupied bins among the $`L`$ partners. Each discarded partner can be charged to a colliding pair. Therefore

```math
\eta=\frac dL\left[1-(1-1/d)^L\right]\ge1-\frac{L-1}{2d}.
```

The joint output probability at $`(i,b)`$ is $`[1+b x_i y_{\pi(i)}\eta/\sqrt B]/(2N)`$. Taking $`d=\lceil(L-1)/(2\delta)\rceil`$ gives the promised accuracy with $`L+d`$ dimensions. Keeping $`N`$ distinct right modes with the same early left filter yields the exact benchmark using $`L+N\le2N`$ dimensions. Taking the smaller cost proves the upper bound.

## 6. Two affine groups with the same pair statistics

Set $`q=L=2^r`$, $`N=q^2`$, $`B=q`$, and identify the addresses with $`\mathbb F_q^2`$ using a fixed binary basis. Take the early blocks to be the parallel lines of one direction. Compare the uniform groups $`\operatorname{AGL}(2,q)`$ and $`\operatorname{AGL}(2r,2)`$ on the same addresses. In either group an invertible linear map can send a prescribed nonzero difference to any other, and a translation fixes the image of the first point. Both groups therefore send every ordered pair of distinct points to the same uniform distribution.

For $`\operatorname{AGL}(2,q)`$ each partner set is an affine line. Use the hash reader above with a uniform nonzero field-linear functional $`H:\mathbb F_q^2\to\mathbb F_q`$ and $`d=q`$. For a line with nonzero direction $`v`$, exactly $`q-1`$ of the $`q^2-1`$ functionals satisfy $`H(v)=0`$. Each of the others is a bijection on this line, and every global bin contains exactly $`q=B`$ addresses. On this event each endpoint is a representative and has unsigned mass $`[1+q/B]/(2N)=1/N`$ after averaging over Walsh labels. Its signed mass is $`x_i y_{\pi(i)}/(N\sqrt B)`$. On the exceptional event output a uniform eligible endpoint and a fair sign. This gives, on every input, visibility

```math
\frac{q}{q+1}\frac1{\sqrt B}
```

with $`2q`$ coherent levels. The trace bound of Section 1, which needs only uniform one-point marginals, also gives $`D\ge[q/(q+1)]^2q`$. The minimum for this family is thus $`\Theta(q)`$ at loss $`\delta=1/(q+1)`$.

For $`\operatorname{AGL}(2r,2)`$ two distinct nonzero differences from a base point are linearly independent over $`\mathbb F_2`$. An invertible linear map takes any ordered independent pair to any other by extending each to a basis. A translation then sets the base point. Thus this action is uniform on ordered triples. The theorem gives $`D_{1/(q+1)}=\Theta(q^2)`$ as $`r`$ grows. Both groups have the same one- and two-address marginals while their memory requirements at this precision differ by a factor of order $`q`$.

Both families require $`N+L`$ levels at zero loss. Pair uniformity makes their co-occurrence graphs complete, so the [exact memory theorem](exact-readout.md) applies.

## Boundary checks

* If the $`N`$ right vectors are orthonormal, every list has $`G=I`$. The finite-population correction and the separate large-$`D`$ case allow this zero deficit.
* The third-order hypothesis cannot in general be weakened to pair uniformity. In the field-plane example, fix one nonzero functional and let each right vector be the basis vector of its hash bin. A uniform field-affine partner line has $`G=I`$ with probability $`q/(q+1)`$. Otherwise all list members have the same vector, giving $`\operatorname{tr}\sqrt G=\sqrt q`$. The mean deficit is exactly $`(q-\sqrt q)/(q+1)`$ in dimension $`D=q`$. A lower bound of order $`L(L-1)/D`$ from pair uniformity alone would grow linearly in $`q`$.
* For $`L=2`$, the conditional two-address calculation in Section 4 has coefficient $`k(k-1)=0`$ throughout. Pair uniformity already suffices in this special case. For $`L=1`$, the telescoping sum vanishes and the stated lower bound does not apply.
