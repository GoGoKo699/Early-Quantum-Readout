# Repeated preparations and experimental sources

## Independently prepared copies

Suppose the source supplies $`K\ge1`$ copies of the *same* private-sign state, in a tensor product, and retain the unrestricted-memory model. Let $`\varepsilon_K`$ be the minimum worst-case joint total variation distance. For XOR questions or any family containing all XOR shifts, put $`\lambda=1-1/B`$ with $`B\ge2`$. Then

```math
\frac{1-\sqrt{1-\lambda^{2K}}}{2}\le\varepsilon_K\le\frac{\lambda^K}{2}.
```

The upper bound works for arbitrary permutations. Announce a uniformly random block $`v`$. After receiving $`\pi`$, each copy can be projected onto the left sites in $`S_v`$ and the right sites in $`\pi(S_v)`$, jointly forming a $`2L`$-dimensional subspace. The projection succeeds with probability $`1/B`$ regardless of the signs and the question. Measuring the paired modes of the first successful copy gives an exactly uniform endpoint in $`S_v`$ and its correct parity. If all copies miss, draw a uniform eligible endpoint and a fair sign. This gives a uniform overall marginal and a wrong-parity rate of $`\lambda^K/2`$, with every trial included.

**A tighter upper bound.** Use the optimal single-copy early filter on copy 1 to announce $`v`$, and keep this filtered copy. Try the exact delayed projection on copies 2 through $`K`$. If one succeeds, read its pair. If all miss, use the optimal delayed measurement on the filtered first copy. Conditional on $`v`$, the remaining copies are independent of copy 1, and the probability they all miss is $`\lambda^{K-1}`$ on every input. Both alternatives give uniform eligible endpoints, hence

```math
\varepsilon_K\le \frac{1-B^{-1/2}}{2}\,\lambda^{K-1}.
```

The bound recovers the exact single-copy error at $`K=1`$ and improves the preceding upper bound by the factor $`1/(1+B^{-1/2})`$.

**Binary discrimination lower bound.** Draw reference signs $`x,y`$ independently and uniformly and choose a right prefix block $`S_J`$ uniformly. Give $`x,y,J`$ to a discriminator. With equal prior probability, its $`K`$ copies are prepared either with reference signs or with every $`y_j`$ in $`S_J`$ negated. The single-copy inner product is $`(2N-2L)/(2N)=\lambda`$, so the optimal binary discrimination error is $`(1-\sqrt{1-\lambda^{2K}})/2`$ for each reference and block.

Run any proposed reader and collect its early label $`v`$. Query it with an XOR shift whose high bits are $`v\oplus J`$ and whose low bits are chosen uniformly. Each eligible left endpoint then pairs with $`S_J`$. For the emitted $`(i,b)`$ compare $`b`$ with the reference sign $`x_i y_{i\oplus s}`$. The comparison identifies the hypothesis exactly when the reader's answer has correct parity under the actual signs. For either hypothesis, the actual signs are uniformly distributed independently of $`J`$, since the sign flip is a bijection for each $`J`$. Conditional on the actual signs, $`J`$ is independent of the reader's entire early output and residual state. Therefore even conditional on that record the constructed shift is uniform, and the reader has the same mean parity error as under an independent uniform shift. That error is at most its worst-case joint total variation guarantee. The pure-state discrimination bound yields the lower bound. Field affine questions include all shifts in the binary representation.

For $`0<\varepsilon\le1/4`$, the number of copies needed is $`\Theta(B\log(1/\varepsilon))`$. In fact the converse requires $`K\ge\log[1/(4\varepsilon(1-\varepsilon))]/[2(-\log\lambda)]`$, and the first strategy suffices when $`K\ge\log[1/(2\varepsilon)]/(-\log\lambda)`$. The exact value of $`\varepsilon_K`$ between the bounds for general $`K`$ remains open here. For $`B=1`$ one copy already gives the ideal readout.

## Exact two-copy visibility at four addresses per bank

With two supplied copies and one early address bit, odd-multiplicity compression yields a 29-label representation. An exact finite calculation gives unrestricted visibility 0.8930274 for XOR and field affine. A rank-sensitive converse rules out three retained levels at joint TV 0.06. Certified receivers use ten levels for XOR and thirteen for field affine. Classical flags suffice when the full endpoint is announced early. [Two-copy theorem and verification](two-copy-readout.md)

## A compact single-copy experimental ensemble

Sample independent uniform $`p,q\in\mathbb F_2^n`$ and a uniform bit $`c`$. Set $`x_i=(-1)^{p\cdot i}`$ and $`y_j=(-1)^{q\cdot j+c}`$. The source can prepare $`\big(|0,p\rangle+(-1)^c|1,q\rangle\big)/\sqrt2`$ and apply Hadamards to the $`n`$ address qubits. This requires $`O(n)`$ elementary gates and $`2n+1`$ seed bits, retained privately by the source.

Let $`\rho=|\psi_{x,y}\rangle\langle\psi_{x,y}|`$. The random bit $`c`$ kills the within-bank terms in the signed moment. Walsh orthogonality in $`p`$ and $`q`$ gives

```math
\mathbb E[x_i y_j\rho]
=\frac{|0,i\rangle\langle1,j|+|1,j\rangle\langle0,i|}{2N}.
```

This is precisely the one-copy moment in the timing converse. The optimal instrument attains the same joint law on every seed, so testing this ensemble suffices for the one-copy ceiling, even if the reader knows the ensemble. The many-copy lower bound above used independently uniform site signs and has not been inferred from this single-copy moment.

For a real visibility $`0\le\nu\le1`$, suppose a noise map preserves the two within-bank density-matrix blocks and multiplies the two cross-bank blocks by $`\nu`$. The signed moment, and hence the mean parity bias of every instrument, is multiplied by $`\nu`$. The optimal reader produces

```math
p_\nu(i,b\mid x,y,\pi)=\frac{1+b\,\nu\,x_i y_{\pi(i)}/\sqrt B}{2N}
```

on each input, giving optimal visibility $`\nu/\sqrt B`$ and worst-case joint error $`(1-\nu/\sqrt B)/2`$ for this noise model.
