# Quantum Holonomy Sampling

**How many copies of unknown quantum states are needed to learn the geometric phase around a loop?** The copy cost depends polynomially on the loop length and local overlap, even when direct cyclic interference has exponentially small visibility. In a dimension range that grows with the required accuracy, one measurement per specimen attains the unrestricted copy order.

There are $`L`$ classically labeled sources of independent pure states $`|\psi_j\rangle`$. Neighboring overlap amplitudes obey $`|\langle\psi_j|\psi_{j+1}\rangle|\ge c\gt 0`$, with $`|\psi_{L+1}\rangle=|\psi_1\rangle`$. The target is

```math
\Phi=\arg B\pmod{2\pi},
\qquad
B=\prod_{j=1}^{L}\langle\psi_j|\psi_{j+1}\rangle.
```

The receiver gets quantum copies and can process their registers coherently. State-preparation unitaries, inverse preparation circuits and a coherent source-index oracle are not supplied.

## How the coherent-run limit changes the copy cost

For a four-state loop, the [matched tradeoff](science/run-tradeoff.md) describes the cost of a receiver that consumes at most $`b`$ copies within each coherent run and retains only a classical record after each complete reset. At circular accuracy $`\epsilon`$, with overlap amplitudes at least $`c`$ and a cap of at least four copies, the total cost is

```math
N^*=\Theta(T),\qquad
T=\epsilon^{-2}\max\left\{c^{-2},\,c^{-8}b^{-3}\right\}.
```

The construction applies in any dimension. The matching lower bound requires $`d\ge9216T^2`$ when $`4\le b\lt c^{-2}`$. At $`b\ge c^{-2}`$ it holds for $`d\ge4`$. The weak-overlap regime is $`0\lt c\le1/4`$, with $`0\lt\epsilon\le\pi/16`$ and success probability at least $`2/3`$. This gives an inverse-cube saving in the total copy count as the run cap grows below the crossover. The receiver measures the spectrum of a coherent average of cycles over four banks. The exact variance of this observable supplies the saving.

The [block-information account](science/block-information.md) gives the exact four-copy optimum. [Coherent runs](science/coherent-runs.md) proves the original endpoint and the fixed-source comparison, with the general transcript method supplied by [Quantum Fidelity Coherence](https://github.com/GoGoKo699/Quantum-Fidelity-Coherence). A consumed-copy bound per run is distinct from a live-width bound.

## Principal result

For circular accuracy $`0\lt \epsilon\le\pi/16`$ and success probability at least $`2/3`$:

| Result | Total source copies | Scope |
|---|---|---|
| [Streaming coherent transport](science/algorithm.md) | $`O\!\left(L^2c^{-2}\epsilon^{-2}\log^2(L/\epsilon)\right)`$ | Polynomial circuit cost and copy budget independent of $`d`$ |
| [Single-copy measurements](science/single-copy.md) | $`O\!\left(Ld+L^2c^{-2}\epsilon^{-2}\right)`$ | One consumed specimen per run and a general basis rotation on its register |
| Minimax lower bound | $`\Omega\!\left(L^2c^{-2}\epsilon^{-2}\right)`$ | $`L\ge4`$, $`d\ge L`$, $`0\lt c\le1/4`$; arbitrary collective and adaptive protocols |

The single-copy upper bound matches the unrestricted order for $`L\le d=O(Lc^{-2}\epsilon^{-2})`$ in the stated weak-overlap regime. Measure each specimen in an independent random basis, extract one ray per source from the observed covariance, and take the phase of the product of reconstructed adjacent overlaps. The phase estimate benefits from the directions of the random ray errors even when the rays themselves are still imprecise in norm. The [precise model](science/model.md) defines the worst-case copy cap and the overlap-amplitude convention.

## Run the loop-phase estimator

1. **Prepare the target and phase register.** Request one specimen from source 1 and keep it coherent as the target. For the desired circular accuracy $`\epsilon`$, [prepare](science/algorithm.md#1-an-ideal-phase-estimation-circuit) $`t=\lceil\log_2(16\pi/\epsilon)\rceil`$ phase qubits in the uniform superposition. The grid has $`F=2^t`$ points.
2. **Apply the controlled loops.** For phase qubit $`k`$, execute $`2^k`$ controlled traversals in loop order. Use the overlap bound $`c`$ and the [per-edge tolerance](science/algorithm.md#2-compile-every-transport-coherently) to compile each edge transport. The [selector circuit](science/transport.md#5-the-inherited-polar-compiler-and-its-clean-ancilla-guarantee) calls reflections associated with the two endpoint labels. Across the phase register there are exactly $`F-1`$ traversals. The ideal loop returns the target ray with eigenvalue $`e^{-i\Phi}`$.
3. **Realize each reflection from fresh specimens.** Count the reflection occurrences $`Q`$ in the expanded circuit and assign $`m=\lceil400\pi^2Q\rceil`$ specimens to each. For a reflection associated with label $`j`$, request a fresh specimen from that source, apply a [controlled partial swap](science/resources.md#gate-implementation-and-live-memory) to the target and specimen with angle $`\pi/m`$, and discard the specimen. Repeat $`m`$ times while retaining the target and controls. The partial swap uses two controlled swaps and a known phase gate with a clean work qubit. Count the allocated copies even on inactive control branches.
4. **Read and decode the phase.** Apply the inverse quantum Fourier transform to the phase register and measure it in the computational basis. For outcome $`y`$, return $`-2\pi y/F\pmod{2\pi}`$, equivalently the integer pair $`(y,F)`$ with this sign convention. The [combined error budget](science/algorithm.md#4-finite-gate-errors-and-the-final-success-bound) gives circular error at most $`\epsilon`$ with probability at least $`2/3`$.

This schedule consumes $`1+Qm`$ specimens, including the initial target, and keeps only one current program specimen alongside the target and work registers. Charge the classical polar phase-sequence compilation and the known gates separately. The [related-work account](references/related-work.md) credits the direct-rotation, QSVT, phase-estimation and sample-simulation ingredients.

## Why weak visibility is avoidable

The lower-bound family has

```math
B=c^Le^{i\phi},
```

with nonzero overlaps only between neighbors on a ring. Direct full-cycle measurements require order $`c^{-2L}\epsilon^{-2}`$ repetitions on this family, each consuming $`L`$ copies. The coherent algorithm uses polynomially many copies, while the finite discrimination argument establishes its intrinsic polynomial scale. This is a comparison with the specified direct-cycle measurement strategy; no general classical-versus-quantum separation is asserted.

## Read the science

| Question | Account |
|---|---|
| What exactly is supplied, estimated and counted? | [Model and main theorem](science/model.md) |
| How is the geometric phase preserved locally? | [Canonical transport](science/transport.md) |
| How do the controlled loop and error budgets fit together? | [Complete algorithm](science/algorithm.md) |
| What are the copy, gate, memory and compilation costs? | [Resource accounting](science/resources.md) |
| Why can no collective or adaptive protocol beat the stated scale? | [Finite lower bound](science/lower-bound.md) |
| What can the optimal four-copy block reveal about phase? | [Block information](science/block-information.md) |
| How does the copy cost depend on the coherent-run cap? | [Run tradeoff](science/run-tradeoff.md) and [adaptive transcript theorem](science/coherent-runs.md) |
| When does one basis measurement per specimen suffice at the optimal copy order? | [Single-copy phase estimation](science/single-copy.md) |
| What happens on a sparse loop, and what does the direct test cost? | [Worked examples and comparison](science/examples.md) |
| What does the result change operationally? | [Physical interpretation](science/interpretation.md) |
| Which results are inherited, and which models differ? | [Related work](references/related-work.md) and [bibliography](references/references.bib) |

The [scientific overview](science/README.md) gives proof and interpretation routes. The [LLM reading guide](llms.txt) maps specific questions to authoritative files.

## Learn the project

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**, using the author-hosted 2018 manuscript. The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects measurements, discrimination, entropy and symmetry to the transport algorithm and the complete-reset converse. Primary research sources supply the polar-compilation and sample-simulation ingredients.

The [30-milestone map](learning/MILESTONES.md) contains **12 background/preliminaries milestones** and **18 narrative/innovation milestones**. It joins the coherent transport construction, the finite copy lower bound and the phase-specific coherent-run obstruction. Each milestone states an understanding target, earlier dependencies, a conceptual connection and source pointers.

Start with the [learning overview](learning/README.md) for the study routes. The canonical scientific pages above own the precise claims and complete proofs; the bridge explains how the selected source connects to them.

## Processing resources

For the streaming transport algorithm, write $`n=\lceil\log_2 d\rceil`$. Its known-angle quantum gate count is $`O(nN)`$, where $`N`$ is the explicit copy budget. Program copies can be streamed using $`2n+O(\log(1/\epsilon))`$ live qubits. A finite universal gate set adds synthesis logarithms. Classical phase-sequence compilation is charged separately and can dominate quantum processing in some parameter regimes. The [four-bank implementation](science/run-tradeoff.md#finite-precision-implementation) stores its banks simultaneously and resolves the quadratures at scale $`\epsilon c^4`$. The [single-copy receiver](science/single-copy.md#dimension-and-implementation) uses a random basis rotation on each measured $`d`$-dimensional register, with classical covariance and eigenspace computation.

## Reproduce the finite checks

With the dependencies in [verification/requirements.txt](verification/requirements.txt), run from the repository root:

```bash
python verification/checks.py
python verification/block_phase_checks.py
python verification/stock_information_checks.py
python verification/run_tradeoff_checks.py
python verification/single_copy_checks.py
```

The [verification guide](verification/README.md) covers transport and gauge identities, sparse Gram families, coherent Fourier readout, controlled sample simulation with entangled references, the bank variance and spectral readout, and the single-copy estimator. The numerical checks inspect finite circuits, statistical examples and algebraic identities. General complexity guarantees follow from the analytical proofs and their cited dependencies; the suite does not compile a complete QSVT instance or numerically optimize a diamond norm.

## Operational scope

The sources are pure, stationary and independently sampled. The quantity is a specified discrete geometric phase. Mixed-state targets, a continuum Berry-phase limit and source-noise robustness require additional analysis.

The receiver can coherently address the supplied state registers and perform controlled swaps. This is stronger than passive optical access to inaccessible internal photon states. Producing the quantum data remains a source cost; applying the theorem to a classical input also requires accounting for preparation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

The repository retains its [MIT license](LICENSE).
