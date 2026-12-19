# Thin principal stars of entire functions

Letian Cheng · 19 December 2026 · Research draft

[Read the paper](output/pdf/Fermant189.pdf) · [LaTeX](paper.tex) · [Sources and proof checks](SOURCES.md) · [Local calculations](check.py)

## Scottish Book Problem 189

A. F. Fermant asked whether a universal disc fits in the principal star of every normalised holomorphic function on the unit disc. Start with the inverse taking zero to zero and continue it along straight segments in the value plane. The endpoints reached by regular continuation form the star. The disc may be centred anywhere in it.

This draft proposes a **negative answer**. For every positive radius there is a polynomial with $P(0)=0$ and $P'(0)=1$ whose principal star on the unit disc contains no disc of that radius. Each individual star contains a neighbourhood of zero.

## Results

- Theorem 1 constructs an entire function whose inverse star in the whole plane has inradius one. It can become thin at any prescribed decreasing positive rate. The exceptional directions can be any countable dense set.
- Scaling this function gives arbitrarily small inradii even if the inverse may continue through the whole plane.
- Section 6 constructs polynomials by attaching finitely many sheets. With the source restricted to the unit disc, the infimum over normalised polynomials of degree at most $d$ satisfies
  $$B_d=O\left(\frac{(\log\log\log d)^2}{\log\log d}\right).$$
- Section 7 gives a second argument for the qualitative polynomial result by approximation.

Bloch's theorem still guarantees a disc on some inverse branch. Fermant's question specifies a branch at zero and the paths from which it must be reached.

## Reading and reproducing the draft

The diagrams on pages 3 and 5 illustrate the placements of the cuts and the terminal boundary data. The central estimate in Sections 3–5 is the small Dirichlet energy of the cutoff, with all auxiliary sheets counted.

- Run `pdflatex paper.tex` twice for a plain copy with the supplied vector diagrams.
- Run `python build.py` with pdfLaTeX, ReportLab and pypdf for the illustrated PDF with running heads.
- Run `python check.py` with SymPy for the local checks. These calculations cover selected estimates only.

This is a proposed solution awaiting independent mathematical scrutiny. No priority or formal verification is claimed.
