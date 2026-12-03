# Exact recurrence of the Clifford kicked Ising chain and ring: scripts, outputs and sources

This repository holds the data of the paper

> Plamen Stoychev, *Exact recurrence of the Clifford kicked Ising chain and ring*,
> preprint, doi:[10.5281/zenodo.24726489](https://doi.org/10.5281/zenodo.24726489).

The data are the scripts of all checks, their outputs, the dated predictions written before the
runs, the sources of the paper and of its supplement, and the reports of the audits with the
outcome of each finding. The same files are in the Zenodo record named above.

State of this copy: draft 10 of the paper, 3 December 2026.

## What the paper is about

At the Clifford points of the kicked Ising model the Floquet operator maps Pauli strings to Pauli
strings, and a power of it is a multiple of the identity. The paper determines the least such
power, the recurrence period, for the open chain with boundary fields of arXiv:2610.17137 at every
size, and for the same model on a ring, together with the phase at the recurrence. The abstract and
Section 3 of the paper say what is new and what is due to earlier work.

## Contents

| Path | What it is |
|---|---|
| `paper/T3_paper.pdf`, `paper/T3_supplement.pdf` | the paper and its supplementary material (the list of checks, statement by statement) |
| `paper/T3_onefile.pdf` | the two as one file, as in the Zenodo record |
| `paper/T3_paper_d0.tex` to `paper/T3_paper_d10.tex` | every draft; `paper/patch_T3_paper_d1.py` to `d10.py` make each from the one before, by replacements that must match exactly; `paper/changes_*.txt` list them |
| `facts3*.py`, `facts4a_audit5_gates.py`, `clifford.py` | the checks; each prints lines of the form `[PASS] label: got X, expected Y (tol Z)` and a `SUMMARY` line |
| `*_out.txt` | the stored output of each check |
| `facts3_table.json`, `facts3b_ring_out.txt` | the stored periods of the chain (N = 2 to 128) and orders of the ring (C = 2 to 130) |
| `predictions_T3_*.md` | the predictions written and dated before the runs, and the checks that were made without one |
| `audit/` | five audits by separate AI agents that had not seen the work: brief, report as received, outcome of each finding, and the auditors' own programs; the report of a second agent that was asked for suggestions; the outcome files of two reviews |
| `run_all.sh`, `run_new.sh`, `run_paper.sh` | the run scripts of the three stages |
| `make_public_copy.py` | the script that made this copy from the working archive |

## How to run the checks

Needed: Python 3 (the gates use the standard library; the dense checks and the tables use numpy),
`pdftotext`, `pdfinfo` and `pdffonts` (poppler), and a LaTeX installation for the paper.

1. `sh run_all.sh` computes the periods and orders and the checks of the first stage (about 30
   minutes on two cores). Its stored results are in this repository, so this step can be skipped.
2. `sh run_paper.sh FILE1.pdf ... FILE23.pdf` runs the paper stage: the ten patches, the gates, the
   three LaTeX builds and the scan of the text. The 23 files are the cited papers, in the order
   listed at the head of `run_paper.sh`. They are not in this repository, because they belong to
   their authors and publishers; the checks that compare the paper with its sources need them.
   Keep them outside this folder. `SKIP_LONG=1 sh run_paper.sh ...` leaves out the two long steps
   (dense phases, about ten minutes; the program of the second agent, about five) and uses their
   stored outputs.

In the run of 3 December 2026, from a clean folder, the outputs held 790 check lines, all `PASS`,
in 30 files.

The dated record of the work (the working notes of the sessions) is not part of this copy. A run
in this copy therefore prints `WARN` for three checks of `facts3y_audit4_gates.py` and leaves out a
fourth, prints `WARN` for three checks of `facts4a_audit5_gates.py`, and does not make the two
extracts of the predictions again. These checks compare statements of the paper about the work
with that record. The stored outputs of these two
gates were made with the record present.

## How the work was made

The derivations, the scripts, the checks and the text were produced with the AI model Claude
(Anthropic) in sessions directed by the author, under a written protocol: every statement is gated
by a kept script before it enters a document, statements quoted from other papers are compared
with their PDF files by a script, expected outcomes are written and dated before the runs, and the
proofs are audited by a separate agent that has not seen the work. The AI disclosure statement of
the paper describes this, including what has not been audited.

## What is left out of this copy

- The dated record of the work, and the READMEs of the working archives, which describe it.
- The texts of two reviews of the paper, which were written by other people. Their points and the
  outcome of each are in `audit/REVIEW1_T3_paper_outcomes.md` and
  `audit/REVIEW2_T3_paper_outcomes.md`.
- Two sentences of the outcome files of the second and the fourth audit that speak of a working
  document of the author. Each is replaced by a note in square brackets.
- The PDF files of the cited papers, and the class file of a journal.

Some scripts and outcome files refer to "the board" or to an "Entry": that is the dated record
named above.

## Licences

The programs (files ending in `.py` and `.sh`) are under the MIT licence, see `LICENSE`. Everything
else (the paper, its supplement, the outputs, the predictions, the audit files) is under the
Creative Commons Attribution 4.0 International licence, see `LICENSE-TEXT.txt`.

## Contact

Plamen Stoychev, Information Physics Institute, Sofia; ORCID 0009-0006-7994-1816;
plamen.stoychev@informationphysicsinstitute.net
