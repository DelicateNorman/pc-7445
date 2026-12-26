# Work log for PC-7445

26 December 2026, UTC. Times are approximate. This is a short work log.

- 12:17–12:19. Checked the official problem page, the catalogue and submission searches. Selected localization because the fixed-dose all-outcome task admits a direct reduction to a finite statistical experiment.
- 12:19–12:22. For two paths, cancel the identical interference contributions in both click differences. Optimize the remaining occupation imbalance at fixed negative mass. In the balanced repeated problem compare nonnegative readouts to path resolution by a stochastic channel. Read Hance and the two related localization papers. They use different objectives or hypotheses.
- 12:22–12:26. Derived a dimension-independent bound for zero negative mass by grouping clicks assigned to the heaviest path. Developed a finite real-root prescription by rephasing the weighted interferometer, eliminating entries by trace-form signatures, and retaining strict sign tests at the score endpoint. Derived the fixed-apparatus strict Chernoff gain as well as the matched-transmittance optimum.
- 12:26–12:28. Independently checked the amplitudes and decision probabilities on a rational grid. Tested sign reconstruction with Newton sums on polynomials including multiple roots and complex roots. Expanded the fixed-readout exponent gain through order four. Checked its coefficient by independent high-precision bisection of the stationary tilt. Deliberately changed loss records and finite-trial errors and required rejection.
- After 12:28. Constructed a four-path case where dropping the strict brightness condition gives an incorrect attainment claim. A first check expected all gaps along the example sequence to decrease strictly. The maximizing path stays the same at the first two sample points, giving a short plateau. Replaced that expectation by the exact piecewise rational gap, checked for every sample. Re-read the weak-absorption comparison against the registered-outcome problem and separated the order of limits.

The initial submission counted the generic real algebraic prescription as a full solution. We withdraw that claim. The tests exercise ingredients and special cases. They do not implement full multivariate elimination, and there is no claim that large instances are practical.

## Revision 1, 21:03–21:06 UTC

[Maintainer request](https://github.com/OpenRSI-Foundation/physics-commons/issues/9016#issuecomment-8103124496). We now label this a partial result. The maintainer supplied the single-path strategy and the optimal two-path exponent argument. Section 5 uses the single-trial decision law and a product-overlap inequality to prove the exact optimum for every N, with strictness for split probes. We distinguish a fixed balanced probe from joint optimization. We leave unrestricted higher dimensions open.

Replayed check.py and signs.py with identical output. The new records.py check sums rational multinomial probabilities from the two complex amplitude laws, including opaque absorbers, one dark port and single-path probes. A separate NumPy calculation formed full product laws and took their total variation, 720 designs at N=1 through 6. These tests are cross-checks, not the proof. The original used OpenAI Codex (gpt-6.3-astra high); the revision used OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, Pandoc, TeX Live, Poppler and GitHub CLI.
