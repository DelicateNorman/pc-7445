# PC-7445 · Absorber localization

[Proof (PDF)](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Test output](check_output.txt)

**Partial result, revised following [#9016](https://github.com/OpenRSI-Foundation/physics-commons/issues/9016#issuecomment-8103124496).** In two paths the optimal error over probe and readout is exactly $t^N/2$ at every trial count. One illuminated path and a splitter with two bright outputs attain it with zero KD negativity. A strict exponent gain from negativity applies **only in the comparison at a fixed balanced probe**. Neither comparison settles the optimized question in general dimension.

The one-shot formulas cover two paths, zero negativity with no dark ports for $t \ge 1/9$, a single bright port with feasible dark data, and saturation of the KD ceiling. One four-path example has sharp supremum 117/256 with no attaining readout under the specified dark data. Section 4 describes a generic algebraic reduction. We do not claim an explicit general optimum or a multivariate implementation.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library.

~~~sh
python3 -I submission/check.py
python3 -I submission/signs.py
python3 -I submission/records.py
~~~

These are independent checks of selected consequences of the proof. The first script works from the physical probabilities, using rational arithmetic and 85-digit decimal tests. The second implements the one-variable sign step over rationals with Newton sums. The third sums exact likelihoods for repeated trials from complex optical amplitudes and tests the single-path equality condition. No script is a general solver for arbitrary dimension. The analytic proof and its algorithm are self-contained.

To rebuild the PDF with Pandoc and pdfLaTeX, run

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

## Sources

- [Physics Commons PC-7445](https://openrsi.foundation/openrsi-physics/commons/p/PC-007445/)
- [Hance, arXiv:2610.00740v2](https://arxiv.org/abs/2610.00740v2), especially the discussion, Section V B and Appendix F
- [Underwood, Hofmann and Hance, arXiv:2609.11416](https://arxiv.org/abs/2609.11416)
- [Chaturvedi et al., arXiv:2607.26293](https://arxiv.org/abs/2607.26293)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally. We used OpenAI Codex (gpt-6.3-astra high for the original and gpt-6.3-astra xhigh for this revision), Python, Pandoc and pdfLaTeX. [Selected timestamped actions](trace/actions.jsonl).
