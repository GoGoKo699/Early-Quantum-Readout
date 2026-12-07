# Reproducing the finite checks

The one-copy numerical scripts run locally on a CPU with Python 3.10 or later and a compatible NumPy. The numerical results below used Python 3.12.16 and NumPy 2.3.5. From the repository root, run the following commands in your Python environment.

```sh
python -m pip install numpy
python verification/check_readout.py
python verification/check_stability.py
```

To reproduce the tested dependency version with Python 3.12, install `numpy==2.3.5`. Use ordinary Python execution so the numerical assertions are active. Each script prints its measurements and exits successfully when the assertions pass. The inputs are deterministic. The last few digits can vary with the linear algebra library.

## One-copy readout and question geometry

[check_readout.py](check_readout.py) performs three independent calculations.

| Calculation | Instances | What to look for |
| --- | --- | --- |
| Semidefinite optimization of parity success | All choices of early prefix length for 2 and 4 addresses per bank under XOR shifts, plus the 4-address field-affine family with one early bit | The numerical lower and upper objectives enclose the predicted success. The largest interval width across the five shift cases was below $`8\times10^{-10}`$. |
| Direct Born probabilities | All input sign strings, shifts, addresses and output signs at 2 and 4 addresses per bank. The general filter also runs against all 24 permutations and 256 sign strings at 4 addresses. | The measured joint law agrees with the predicted law to within $`2\times10^{-16}`$ per outcome. The fully early XOR reader reproduces the same probabilities after measuring its last quantum degree of freedom before the question. |
| Finite question geometry | Block-image graphs at 4 and 8 addresses. A separate calculation enumerates the 20 field lines and 140 binary affine planes of size 4 on 16 addresses. | The graph clique sizes match the shift and field-affine predictions. Every pair belongs to the same fraction of lines and planes, while 80 of the 560 triples occur on a field line and all 560 occur on a binary plane. |

The optimization represents each late question by positive terminal effects on the original input space. Summing effects over outcomes in an early block must give the same early effect for every late question. The solver maximizes mean success over uniform signs and questions with unrestricted residual memory. Its displayed $`D`$ is the coherent dimension of the accompanying shift construction. The exact lower bound on $`D`$ comes from the graph proof. Likewise, the graph calculation enumerates cliques, which supply a lower bound on orthogonal rank.

The first table printed by the script distinguishes solver residuals from physical probability checks. The primal and dual residuals measure convergence of the iterations. The affine error measures violation of the common-early-effect and normalization equations. The Kraus error measures the deviation of the summed Kraus squares from identity. The Born error is the largest absolute discrepancy for an individual address/sign probability. The reported objective bounds use floating-point eigendecompositions and roundoff corrections.

## Conditional moments and the trace bound

[check_stability.py](check_stability.py) uses $`N=16`$ addresses, a list of length $`L=4`$, and fixed complex unit vectors in dimension $`D=2`$. It exhausts all 3,360 ordered images of the list under the binary affine group and all 240 under the field-plane affine group. Both groups have uniform ordered pair statistics. The binary group also has uniform ordered triples.

At each reveal step, $`X`$ is the sum of the projectors for the preceding list entries. Conditional on the next address, the script compares the empirical averages of $`X`$ and $`X+X^2`$ with the formulas obtained by drawing earlier sites without replacement. It also checks the conditional matrix lower bound on $`X(I+X)^{-1}`$ and the rank-one trace-square-root increment. The conditional moment errors below are operator norms. The conditional matrix margin is the least eigenvalue of the observed left side minus the stated lower bound, minimized over sites and reveal steps.

| Quantity | Binary affine lists | Field-affine lists |
| --- | ---: | ---: |
| Maximum conditional first-moment error | $`3.22\times10^{-15}`$ | $`4.48\times10^{-16}`$ |
| Maximum conditional second-moment error | $`1.07\times10^{-14}`$ | $`0.273`$ |
| Minimum conditional matrix margin in the qubit example | $`0.0176`$ | $`0.0176`$ |
| Mean Gram trace deficit for a separate four-bin encoding | $`0.65966605`$ | $`0.40000000`$ |

The field example has a nonzero second-moment discrepancy even though its first moment agrees. Its positive conditional matrix margin is an observation for the chosen vectors. For the binary lists, the mean deficit $`L-\mathrm{tr}\sqrt G`$ was $`1.36430702`$, above the proved finite lower bound $`0.00627849`$. A square-root measurement on these vectors had mean success probability $`1.76525627/4`$, below the trace upper bound $`2.63569298/4`$.

These calculations test specified inputs, constructions and inequalities at small sizes. The general coherent-dimension results, the dependence on relative loss, and the many-copy guarantees rely on the analytic proofs.

## Two-copy bounds and receivers

The following scripts use only the Python standard library. Run them from the repository root with assertions enabled.

```sh
python verification/verify_xor_rank_bounds.py
python verification/verify_xor_rank10.py
python verification/verify_affine_rank1.py
python verification/verify_affine_rank13.py
```

| Check | Exact certificate | Result |
| --- | --- | --- |
| [XOR upper bounds](verify_xor_rank_bounds.py) | Diagonal domination for all one-level endpoint strategies and the square deficit for rank at most three | One-level visibility at most 0.758878125. Visibility below 0.879 through dimension three. |
| [XOR receiver](verify_xor_rank10.py) | Positivity, completeness and orbit budgets for [16 terminal effects](xor_rank10_receiver.json) | Dimension ten, worst-case TV below 0.057817. |
| [One-level affine comparison](verify_affine_rank1.py) | Diagonal domination for the affine family and a scalar XOR construction | Affine visibility at most 0.7226. XOR visibility at least 0.732376. |
| [Affine receiver](verify_affine_rank13.py) | Positivity, completeness and orbit budgets for [48 terminal effects](affine_rank13_receiver.json) | Dimension thirteen, worst-case TV below 0.058723. |

The [two-copy proof](../science/two-copy-readout.md) relates these positive matrices to a physical instrument with an exactly uniform endpoint. The dimension checks establish attainability for the displayed receivers and rule out dimensions through three. The threshold dimensions remain open.
