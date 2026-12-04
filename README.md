# From Heat Diffusion to Quantum Walks

Final project for C191A (Fall 2026): Grover search and welded-tree traversal
as continuous-time quantum walks.

This repository holds the paper draft, every figure in it, and the code that
produces the figures and the numbers quoted in the text.

- **Paper:** [`final_paper.pdf`](final_paper.pdf), source [`final_paper.tex`](final_paper.tex)
- **Status:** first full draft. The open items are listed under [To do](#to-do).

![Scaling with tree depth](figures/fig_scaling.png)

## What is in here

| Path | What it is |
|---|---|
| `final_paper.tex`, `final_paper.pdf` | The paper (12 pages; main text ends on page 10) |
| `figures/` | All figures as PDF (used by the paper) and PNG (for slides and the poster) |
| `common.py` | Shared helpers: the line model of the welded tree and the plot style |
| `fig_welded.py` | Figure 3: diffusion against the quantum walk on the welded tree |
| `fig_weld.py` | Figure 4c: transmission through the weld |
| `fig_merge.py` | Poster figure, not in the paper: one step from two vertices, classical chances against quantum amplitudes |
| `fig_scaling.py` | Figure 5: arrival time, success probability, classical cost |
| `fig_circuit.py` | Figure 6: the walk as a Qiskit circuit with oracle calls |
| `fig_disorder.py` | Figure 7: random vertex energies that break the symmetry |
| `check_search.py` | Numerical checks for the search section (no figure) |
| `archive/` | Earlier drafts: expanded proposal and interim report |

Each script prints the numbers that the paper quotes, so a number in the text
can be traced to the script that produced it.

## Building the paper

Any LaTeX installation works, and so does uploading `final_paper.tex` together
with the `figures/` folder to Overleaf.

```bash
pdflatex final_paper.tex && pdflatex final_paper.tex
```

With [Tectonic](https://tectonic-typesetting.github.io):

```bash
tectonic final_paper.tex
```

Two figures sit beside the text, so check the page breaks after any edit. The
main text has to end on page 10.

## Regenerating the figures

Python 3.9 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then run any script from the repository root. Each one writes into `figures/`.

```bash
python fig_scaling.py
```

`fig_disorder.py` takes about six minutes. `fig_circuit.py` is the only script
that needs Qiskit.

## The circuit

`fig_circuit.py` builds the welded-tree walk for depth 2 as a 10-qubit circuit,
following Childs et al. (2003): two oracle calls per edge colour with CNOT,
Hadamard, Toffoli and one controlled rotation in between.

![One colour step of the walk](figures/circuit_qiskit.png)

## To do

- [ ] Contribution statement: 2–4 sentences that all three authors agree on.
- [ ] Check the AI statement against what each of us did.
- [ ] Confirm the sentence on Babbush et al. in the discussion against
      Section VI.A of that paper (marked `% TODO` in the source).
- [ ] Add the scripts for Figures 1 and 2 (`fig_spectral.py`, `fig_grover.py`)
      and `check_welded.py`. Only their output is in `figures/` so far.
- [ ] Decide whether Section 4.7 (breaking the symmetry) stays.
- [ ] Poster: 30 × 42 inches, due December 7.

## Deadlines

- Paper: December 4, 11:59 pm, Gradescope
- Poster PDF: December 7, 5:00 pm, Gradescope
- Poster session: December 10
