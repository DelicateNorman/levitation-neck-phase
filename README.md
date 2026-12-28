# Vapour flux and neck phase in the central levitation film

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — equal contributions.

[11-page note](proof.pdf) · [Markdown](proof.md) · [Selected development records](development.jsonl)

The question is whether the two central data are determined by (total vapour flux, phase of the large necks). This concerns the radial equations in Section 1; it is not a claim about a complete experimental matching rule. Sections 2–6 give our arguments for existence of these observables, their continuity, the eighth-power recurrence and the phase winding. They need mathematical review and do not establish injectivity.

## Reproduction

Tested on Python 3.12.3 with python-flint 0.9.0, NumPy 2.5.5, SciPy 1.18.1 and SymPy 1.14.0. Run without disabling assertions:

```
python identities.py
python neck.py
python audit.py
python passage.py
```

- [Identities](identities.py): check the radial monotonicity identity and the normalization of the source, pressure and recurrence coefficient.
- [Constant enclosure](neck.py): incoming power-series bounds, 1792 verified Taylor steps at 240 bits, outgoing tail bound, two excluded point values and rejection of an oversized step. See Section 7. The result is an enclosure of the curvature of the **limiting neck**, not a checker for uniqueness at infinity.
- [Alternate numerical integration](audit.py): start with asymptotic data at large finite height, use log height, then integrate directly through the turn.
- [Full radial passes](passage.py): compare tolerance settings on four axis and four annulus examples. Uses ODE integration, log-height branches and scaled variables. The printed next scale is a prediction from outgoing pressure, not the location of another measured crossing. Changing center data from example to example does not test the late-neck limit for one fixed profile.

The numerical comparisons in the last two programs are not rigorous bounds. To check an actual nonuniqueness claim, both limiting data would have to agree, including phase modulo one; nearby finite-radius values are insufficient.

PDF build with [layout](layout.tex), Pandoc, pdfLaTeX, New TX and Source Sans Pro:

```
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programs, checking and writing. The records are selected public excerpts.
