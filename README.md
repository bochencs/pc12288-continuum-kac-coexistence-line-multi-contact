# PC-12288: Persistence of the Liquid-Vapor Coexistence Line for Continuum Finite-Range Kac Pair Potentials

- **Problem**: OpenPhysics Commons `PC-12288` (*Persistence of the liquid-vapor coexistence line for ordinary continuum Kac pair potentials*)
- **Author**: Bo Chen (University of Hong Kong, GitHub: `bochencs`)
- **Status**: Partial result (covers all dimensions $d \ge 2$, every fixed positive temperature and coupling for finite-range hard-core reference interactions and bounded nonnegative radial almost-everywhere continuous Kac kernels positive at some continuity point, for both exact two-contact coexistence and finite multi-contact gap coexistence; infinite-range reference tails, infinitely many contacts, and full DLR tail triviality remain open)

## Main Results

1. **Two-Contact Continuum Coexistence Line (`modules/PROOF-12288.md`, Theorem 1)**: For any dimension $d \ge 2$, fixed $\beta > 0$ and $\alpha > 0$, finite-range hard-core reference potential, and Kac attraction $J_R(x) = R^{-d} J(x/R)$ ($J \ge 0$ bounded, radial, compactly supported, integrable, almost everywhere continuous, positive at a continuity point), if the mean-field free energy $f_0(\rho) - \frac{\alpha}{2}\rho^2$ has a supporting line of slope $\lambda^*$ meeting its convex envelope at exactly two densities $c_- < c_+$, then for every sufficiently large $R$ there exists a coexistence chemical potential $\lambda_R \to \lambda^*$ with at least two translation-invariant ergodic Gibbs states whose densities converge to $c_-$ and $c_+$.
2. **Finite Multi-Contact Stability Extension (`modules/MULTIPLE-12288.md`)**: Extends the Peierls contour framework via a small/large-contour stability induction to any finite contact set, proving coexistence across every prescribed density gap for all sufficiently large $R$.
3. **Relation to Prior Submission `#11206` (`PC-12287`)**: Shares the underlying two-contact continuum contour framework with `#11206` (which applied Corollary 2 specifically to the 3D hard-core square well for `PC-12287`). The present submission addresses the general $d \ge 2$ finite-range continuum problem `PC-12288` and includes the finite multi-contact stability induction (`modules/MULTIPLE-12288.md`).

## Repository Structure

- `paper.pdf` / `paper/main.pdf` (17 pages) and `paper/main.tex`: Self-contained manuscript combining `PROOF-12288.md` and `MULTIPLE-12288.md`.
- `modules/PROOF-12288.md`: Main two-contact proof for all $d \ge 2$ finite-range continuum systems.
- `modules/MULTIPLE-12288.md`: Finite multi-contact stability induction across arbitrary gaps.
- `audit/REVIEW_12288.md`: Independent adversarial review of both modules (including resolution of an exceptional exterior-count omission identified during review).
- `scripts/check_contours_12288.py` and `scripts/check_shell_identity_12288.py`: Exact finite verification scripts (Python standard library only).
- `trace/session_trace.jsonl` and `AI_TRAJECTORY.md`: Curated derivation and audit trajectory.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and SHA-256 checksums.

## Verification

```bash
python3 -B scripts/check_contours_12288.py
python3 -B scripts/check_shell_identity_12288.py
```

Both scripts pass (`65,535` nonempty subsets of $4 \times 4$ verifying rim connectivity, fill nesting, and exterior connectivity across `37,196` connected supports and `593` supports with holes; `36` exact rational transfer-matrix verifications of the contour replacement identity (16)–(17) through radius 8 with `4,374` physical label profiles). Finite scripts check combinatorial geometry and the algebraic replacement identity only and do not certify infinite-volume analytic estimates.
