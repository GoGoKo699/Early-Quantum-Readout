# What precision does the memory advantage require?

Each trial returns an endpoint and a sign. Score it $`+1`$ when the sign is correct and $`-1`$ otherwise. Its mean, the **visibility** $`V`$, equals $`2P_\mathrm{correct}-1`$. With $`N`$ addresses per bank, $`B`$ possible early reports and $`L=N/B`$ endpoints per report, the unrestricted ceiling is $`V_*=1/\sqrt B`$ for the question families considered here. A relative loss $`\delta`$ permits an absolute drop of $`\delta/\sqrt B`$ in visibility, or $`\delta/(2\sqrt B)`$ in success probability. [Exact readout law](exact-readout.md)

## How hashing spends the error budget

Keep one left mode for each of the $`L`$ possible endpoints. Map the right addresses into $`d`$ bins, keeping one coherent mode per bin. After the question arrives, the reader can interfere one eligible partner in each occupied bin with its left mode. Random signs recorded during encoding cancel contributions from other addresses in the bin when the results are averaged. The reader can still return every endpoint with its required uniform probability.

For independent uniform hash values, a bin has no eligible partner with probability $`(1-1/d)^L`$. The fraction of the full visibility retained is the expected number of occupied bins divided by $`L`$,

```math
\eta=\frac dL\big[1-(1-1/d)^L\big]\ge1-\frac{L-1}{2d}.
```

The inequality counts pairs that collide. Thus $`d=\lceil (L-1)/(2\delta)\rceil`$ suffices for any permutation, using $`L+d`$ coherent levels. When that is more expensive than keeping a distinct mode for each right address, $`L+N`$ levels attain the ceiling exactly. [Construction and bounds](triple-uniform.md)

## Two different experimental comparisons

Take $`N=L^2`$ and $`B=L`$, with $`L`$ a power of two. For affine questions on the plane over $`\mathbb F_L`$, the eligible partners form a line. A random nonzero linear hash into $`L`$ bins separates the entire line with probability $`L/(L+1)`$. On the remaining trials the reader emits a fair sign. This yields $`V=[L/(L+1)]V_*`$ with $`D=2L`$ coherent levels. The full binary affine group has identical pair statistics but uniform triples. At the same relative accuracy $`\delta=1/(L+1)`$ it needs $`\Theta(L^2)`$ levels. [Affine separation](triple-uniform.md)

| Quantity measured | Absolute visibility scale | Independent parity-score trials at fixed confidence |
| --- | --- | --- |
| Distance from the field-plane reader's visibility to the unrestricted ceiling | $`1/[(L+1)\sqrt L]`$ | $`\Theta(L^3)`$ |
| Gap between the two families' optimal visibilities at the same memory $`D=2L`$, for sufficiently large $`L`$ | $`\Theta(L^{-1/2})`$ | $`\Theta(L)`$ |

For the second row, the uniform-triple lower bound forces the binary family to lose at least a constant fraction of $`V_*`$ when $`D=2L`$ and $`L`$ is sufficiently large. The explicit field-plane reader loses only $`1/(L+1)`$ of $`V_*`$. The converse also bounds the average over uniform signs and a uniform binary affine question, so this comparison admits a randomized score test.

The trial counts describe estimation to a fixed fraction of the indicated gap. An independent sign score near success probability $`1/2`$ has standard error of order $`m^{-1/2}`$ after $`m`$ trials. A measured average addresses the chosen prompt distribution. A guarantee on every prompt also requires a theoretical argument or coverage of the worst cases.

At $`L=4`$, for example, the eight-level plane reader wins with probability $`0.70`$, against a ceiling of $`0.75`$. The asymptotic dimension bounds leave open whether an eight-level binary reader can match $`0.70`$ at this size.
