# PC-7445 · Absorber localization

[Proof (PDF)](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Test output](check_output.txt)

Two-path localization can gain from negative real Kirkwood–Dirac entries even after arbitrarily many repetitions at the same dose. At a fixed balanced probe with no empty-device dark ports, the error exponent improves strictly over every nonnegative readout for every transmittance strictly between zero and one. The proof also compares one fixed readout with path resolution throughout a weak-absorption interval.

The one-shot result gives the complete two-path formula, closed cases for any number of paths and an exact but potentially expensive prescription using roots of univariate polynomials at general parameters. One four-path example has sharp supremum 117/256 with no attaining readout under the specified dark data.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library.

~~~sh
python3 -I submission/check.py
python3 -I submission/signs.py
~~~

These are independent checks of selected consequences of the proof. The first script works from the physical probabilities, using rational arithmetic and 85-digit decimal tests. The second implements the one-variable sign step over rationals with Newton sums. Neither script is a general solver for arbitrary dimension. The analytic proof and its algorithm are self-contained.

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

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally. We used OpenAI Codex (gpt-6.3-astra high), Python, Pandoc and pdfLaTeX. [Selected timestamped actions](trace/actions.jsonl).
