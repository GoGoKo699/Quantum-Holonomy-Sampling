# Loop phase from one copy per run

Each labeled source supplies independent specimens of one fixed unknown pure ray. A new, independently chosen basis measurement on each specimen produces only a classical record. The estimator combines these records to learn the phase of the cyclic product of adjacent overlaps. Rotational invariance makes the leading overlap errors centered, and only neighboring terms in the estimated phase share data.

## Result and estimator

Use the [labeled-source model](model.md#1-independent-labeled-sources) with $`L\ge4`$, dimension $`d\ge2`$, adjacent overlap amplitudes at least $`0\lt c\le1`$ and circular error $`0\lt\epsilon\le\pi/16`$. With a single consumed specimen per coherent run, the estimator uses at most

```math
O\!\left(Ld+L^2c^{-2}\epsilon^{-2}\right)
```

copies and succeeds with probability at least $`2/3`$. For $`0\lt c\le1/4`$ and $`L\le d=O(Lc^{-2}\epsilon^{-2})`$, this attains the [unrestricted minimax copy order](lower-bound.md). In larger dimensions the $`Ld`$ term can dominate.

1. For each source $`j`$, measure $`s`$ fresh specimens in independent Haar-random orthonormal bases. Record the observed basis vector $`u`$ in a common classical coordinate system. Every run consumes exactly one specimen.
2. Form the mean $`S_j`$ of the observed matrices $`d\lvert u\rangle\langle u\rvert`$, and choose a normalized vector $`\lvert\widehat\psi_j\rangle`$ from its top eigenspace. The chosen phases are arbitrary.
3. Sum the arguments of the estimated adjacent overlaps and reduce modulo $`2\pi`$. This computes the cycle phase while avoiding underflow from multiplying many small overlaps. If any estimated overlap vanishes, report a fixed angle. A uniform angle grid with spacing of order $`\epsilon`$ suffices for the final answer. The proof uses $`s=\lceil C(d+Lc^{-2}\epsilon^{-2})\rceil`$ for a sufficiently large universal constant $`C`$.

## Concentration of the estimated rays

Write $`P_j=\lvert\psi_j\rangle\langle\psi_j\rvert`$. The law of a recorded ray $`u`$, relative to the uniform ray measure, has density $`d|\langle u|\psi_j\rangle|^2`$. Summing the Born probabilities over the exchangeable columns of the random basis gives this law. The Haar second moment gives the mean

```math
M_j=\mathbb E S_j=\frac{d}{d+1}(I+P_j),
\qquad g=\frac{d}{d+1},
```

where $`g`$ is its top eigengap. For any unit vector $`v`$ and positive integer $`k`$, the $`k`$-th moment of $`d|\langle v|u\rangle|^2`$ under the recorded-ray law is bounded by $`\sqrt{2(2k)!}\le\sqrt{2}\,2^k k!`$. To see this, apply Cauchy–Schwarz under uniform Haar measure to the density and the $`k`$-th power. For a uniform ray, $`\mathbb E |\langle v|u\rangle|^{2k}=k!/(d(d+1)\cdots(d+k-1))`$, from the beta distribution of its squared overlap. Combining this uniform moment bound with scalar Bernstein, a $`1/4`$-net of size at most $`9^{2d}`$ on the complex unit sphere, and the Hermitian net bound gives absolute constants $`a,C_0\gt0`$ with

```math
\Pr\bigl(\lVert S_j-M_j\rVert\gt x\bigr)
\le 2\exp\bigl(C_0d-as\min(x^2,x)\bigr),\qquad x\gt0.
```

Integrating the tail for $`s\ge C_1d`$ gives $`\mathbb E\lVert S_j-M_j\rVert^2=O(d/s)`$. Indeed, below a sufficiently large constant times $`\sqrt{d/s}`$, bound the tail by one. Above that cutoff the exponential bound has Gaussian decay until $`x=1`$ and exponential decay afterwards. By increasing the absolute sample constant, the events $`E_j=\{\lVert S_j-M_j\rVert\le g/4\}`$ all hold with probability at least $`11/12`$, since $`s`$ also exceeds a sufficiently large multiple of $`\log L`$.

For the proof rescale the estimated vector by its component along the actual ray, so that $`\lvert v_j\rangle=\lvert\widehat\psi_j\rangle/\langle\psi_j|\widehat\psi_j\rangle=\lvert\psi_j\rangle+\lvert t_j\rangle`$ and $`\langle\psi_j|t_j\rangle=0`$. The eigengap and choice of $`E_j`$ make this component nonzero. Projecting the top eigenvector equation orthogonally to $`\psi_j`$ gives

```math
\lVert(I-P_j)\lvert\widehat\psi_j\rangle\rVert
\le\frac{\lVert S_j-M_j\rVert}{g-\lVert S_j-M_j\rVert}.
```

On $`E_j`$, $`\lVert t_j\rVert^2=O(\lVert S_j-M_j\rVert^2)`$. The measured-ray law, the event and the rescaling are invariant or equivariant under unitaries fixing $`\psi_j`$. The conditional tangent law consequently has zero mean and covariance $`\alpha_j(I-P_j)`$, where $`\alpha_j=\mathbb E[\lVert t_j\rVert^2\mid E_j]/(d-1)=O(d/(s(d-1)))`$. Conditioning on all the $`E_j`$ preserves the independence of tangents from distinct labels. The product of the scalar rescalings around the cycle is positive real, so the rescaled overlaps give the same phase as the actual estimator.

## Error around the loop

In the following bounds condition on all $`E_j`$. Let $`z_j=\langle\psi_j|\psi_{j+1}\rangle`$ and let $`w_j=\langle v_j|v_{j+1}\rangle/z_j-1`$ be its relative error after rescaling. Its numerator after subtracting $`z_j`$ consists of two linear tangent terms and one bilinear term. All three have zero mean. The squared magnitudes of the linear terms have expectations at most $`\alpha_j`$ and $`\alpha_{j+1}`$. The bilinear term has second moment

```math
\mathbb E|\langle t_j|t_{j+1}\rangle|^2
=\alpha_j\alpha_{j+1}\,\mathrm{Tr}[(I-P_j)(I-P_{j+1})]
\le(d-1)\alpha_j\alpha_{j+1}.
```

Since $`s\ge C_1d`$ and $`|z_j|\ge c`$, this gives $`\mathbb Ew_j=0`$ and $`\mathbb E|w_j|^2=O(1/(sc^2))`$. Each $`w_j`$ depends only on the two adjacent source records. Disjoint edges give zero covariance, and Cauchy–Schwarz bounds each of the two adjacent terms in a row of the covariance matrix. As a result,

```math
\mathrm{Var}\!\left(\sum_{j=1}^L\mathrm{Im}\,w_j\right)
\le 3\sum_{j=1}^L\mathbb E|w_j|^2
=O\!\left(\frac{L}{sc^2}\right).
```

With the claimed choice of $`s`$, Chebyshev gives $`|\sum_j\mathrm{Im}\,w_j|\le\epsilon/4`$ and Markov gives $`\sum_j|w_j|^2\le\epsilon/8`$, each with conditional failure probability at most $`1/12`$. On the second event, every $`|w_j|\lt1/2`$. The expansion of $`\log(1+w_j)`$ gives $`|\arg(1+w_j)-\mathrm{Im}\,w_j|\le2|w_j|^2`$. Summing and reducing angles modulo $`2\pi`$ gives circular error at most $`\epsilon/2`$ on all three good events. This leaves room for numerical rounding and finite implementation at the claimed success level. The copy count is $`Ls`$.

## Dimension and implementation

The estimator uses a general basis rotation on one $`d`$-dimensional register per copy. A Haar basis can be generated classically through the QR decomposition of a complex Gaussian matrix, with the diagonal phases normalized. Arbitrary such rotations can be compiled through $`O(d^2)`$ two-level gates, plus the cost of implementing each two-level gate and synthesizing it at finite precision. To preserve the conclusion, keep the total variation error of the transcript below $`1/24`$ by approximating each of the $`Ls`$ rotations to operator-norm error at most $`1/(24Ls)`$. This follows by composing the channel error and applying the measurement. Classical covariance accumulation costs $`O(Lsd^2)`$ arithmetic operations, in addition to basis generation and $`L`$ top-eigenvector calculations. The gap on the good events also permits the estimated vectors to be rounded to order $`c\epsilon/L`$ before computing the final phase. Basis-generation and gate costs are polynomial in $`d`$ and may be large in the number of qubits.

There is also a dimension-dependent obstruction at one copy per run. Choose the [sparse cycles](lower-bound.md#1-a-normalized-family-of-sources) with phases $`0`$ and $`4\epsilon`$ and apply an unknown common Haar orientation throughout each experiment. For $`d\ge L`$ and $`0\lt c\le1/4`$, both hypotheses are physical. In the auxiliary model with independently refreshed orientation at every shot the transcript laws are identical, since the mean density operator of each requested label is $`I/d`$. Apply the [fixed-versus-refreshed likelihood comparison](coherent-runs.md#fixed-orientation-versus-independently-refreshed-stocks) at stock degree one, padding after termination with dummy shots to the worst-case cap $`N`$. After rank-one refinement of the measurements its pointwise lower factor is $`d^N/[d(d+1)\cdots(d+N-1)]`$. For $`N\le d/2`$ its deficit is $`O(N^2/d)`$, uniformly in the adaptive classical history. Comparing both hypotheses to the identical refreshed model gives total variation $`O(N^2/d)`$. The separated phase neighborhoods require total variation at least $`1/3`$, so the one-copy minimax cost is at least $`\Omega(\sqrt d)`$ as well as the unrestricted lower bound. The two bounds leave a gap in the intermediate dimension range.

The [collective four-bank estimator](run-tradeoff.md) attains the unrestricted four-label copy order at its long-run endpoint, with separately charged coherent runs, simultaneous registers and spectral walk gates. The [streaming transport estimator](algorithm.md) uses $`O(L^2c^{-2}\epsilon^{-2}\log^2(L/\epsilon))`$ copies independently of $`d`$ and keeps polynomial dependence on $`L,c^{-1},\epsilon^{-1}`$ in its circuit costs, with classical phase-sequence compilation charged separately. See [related work](../references/related-work.md#8-single-copy-loop-phase-estimation) for the measurement ingredients and comparison, and [verification](../verification/README.md#single-copy-phase-checks) for finite reproducible checks.
