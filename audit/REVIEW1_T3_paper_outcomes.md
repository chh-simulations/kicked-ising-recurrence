# REVIEW1: outcomes of the independent review of draft 5

Topic T3, paper "Exact recurrence of the Clifford kicked Ising chain and ring". 1 December 2026.

The review is a text that the author sent at 20:00 on 1 December 2026 (copy: audit/REVIEW1_T3_paper_draft5_review.txt, 8496 bytes, md5 2d44193cd18573135c1a6f8606e4e8b5). The author states that it was not made with AI. It reviews draft 5 (paper/T3_paper_d5.pdf). Every finding was recomputed before the text was changed (rule 3 of the method); the gate is facts3t_review1_gates.py (27 checks, all passed; parts T1 to T7). Changes are in draft 6 (paper/patch_T3_paper_d6.py) unless draft 7 is named.

Classes of outcome: ADOPTED; ADOPTED WITH CHANGE; NOT ADOPTED (with the reason); ARTEFACT (the place is right in the source and in the PDF, and the review read a text layer that lost a symbol); WRONG (recomputed, the paper is right); KNOWN (already in the paper or on the list of open points).

## Part A of the review: readiness

| No. | Finding | Outcome |
| --- | --- | --- |
| A1 | Bracketed notes are still in the text (general references, Hunziker et al. not read, Ref. Guan and He not available, bibliographic data). | KNOWN. They were the open marks of the draft. The paper of Hunziker, Machiavelo and Park was read and is cited (draft 6, gate T6). The other marks are cleared in drafts 7 and 8, at the author's instruction of 20:39. |
| A2 | The revisions of drafts 4 and 5 are not audited; the reference list needs verification entry by entry. | KNOWN. The fourth audit was ordered by the author at 20:39 and covers them. The reference list is gated entry by entry against the PDF files (facts3u, draft 7). |

## Part B: notation and tables

| No. | Place | Finding of the review | Outcome | Evidence |
| --- | --- | --- | --- | --- |
| B1 | Sec. 2.2 | "x" missing in "x, z in F_2^N"; the form printed as "(,)" | ARTEFACT | T1: the source has both symbols and the angle brackets. |
| B2 | Theorem 2 | "y" for the phase gamma | ARTEFACT | T1. |
| B3 | Theorem 3 | the bar missing in "3 \| c" | ARTEFACT | T1. |
| B4 | Lemma 3(b) | V_q changed to Psi_q | ARTEFACT | T1: the source has Psi_q throughout and no V_q. |
| B5 | Lemma 10 | an incomplete parenthesis "M preserves (...)" | ARTEFACT | T1: the angle brackets of the form were lost. |
| B6 | Lemma 13 | delta missing | ARTEFACT | T1. |
| B7 | Lemma 14 | an overline in a power of M_C | ARTEFACT | T1g: the source has T^(2^t) M_C^(2^t) at this place, and no overline anywhere in the paper. |
| B8 | Theorem 7(c) | the matrix M_1 written with three rows | ARTEFACT | T1: two rows in the source. |
| B9 | Theorem 7(d) | "M_g1" and "fixesy" | ARTEFACT | T1: the subscript is "gl". ADOPTED WITH CHANGE all the same: the subscript is now written "glider" (10 places), which no reader can take for "g1". |
| B10 | Table 1, N = 35 | reads 6721; proposes 336, from P(35) = 168 | WRONG | T2, T3: the table has 672 with a dagger, and the text layer has no "6721". P(35) = 336 (v = 2, q = 9, e = v + 2 = 4, o(9) = 7) and T_rec(35) = 672, by the stored table, by the formula and by iteration of the recurrence. The review took e = v + 1. ADOPTED WITH CHANGE all the same: the mark of the table is now an asterisk. |
| B11 | Table 2 | header "CL" | ARTEFACT | T1: the header is "C" and "L(C)" in two columns. |
| B12 | Sec. 9 and Sec. 2.4 | "N <= 41" twice | No inconsistency: the second implementation recomputes the orders for the sizes of Table 1, which are N = 2 to 41. |

Answer to the artefacts as a class: draft 6 maps every glyph of the PDF to Unicode (glyphtounicode), so that a reader of the text layer gets the symbols. The one bitmap font of draft 5 (the bullet of the list of checks) is gone.

Same error looked for elsewhere (section 3 of the method): the value at N = 35 and the exponent e occur in the paper only (Table 1 and Theorem 1); the plan, the README and the letters carry no table values.

## Part C: scope

| No. | Finding | Outcome |
| --- | --- | --- |
| C1 | The results hold at Clifford angles only. | KNOWN: the paragraph on the scope in Sec. 1 and open question 4 say so. |
| C2 | The phase gamma at the recurrence is not determined. | KNOWN at the time of the review: the paragraph on the scope and open question 2. See audit/SUGGEST1_T3_paper_outcomes.md for what draft 7 does about it. |

## The assessment of novelty

The table of the review agrees with Sec. 3 of the paper: the order of the matrix on the path is Sutner's; the ring formula is proved here and agrees with Sutner's unproved formula except at powers of two; the signs, the shift recurrence, the circuit of von Keyserlingk et al. and the link of the numbers o(d) to partners are what the paper adds. No change.

## Suggestions

| No. | Suggestion | Outcome |
| --- | --- | --- |
| S1 | Present the doubling by the signs through fixed operators and symmetry. | ADOPTED: four sentences at the end of the paragraph on the method (Sec. 1). Gated: T5 and T7 (the fixed space of the ring matrix from the explicit matrix for C = 3 to 130; no fixed vector other than zero is invariant under translation; for 3 \| C the three fixed strings are permuted by the translation). |
| S2 | Say what the failure of the bound 12 C means for system sizes. | ADOPTED: Remark 3 (L(2^w c) = 2^w L(c) for odd c >= 3; the ratio L(C)/C depends on the odd part alone) and one sentence in Sec. 3. Gated: T4, T7e. |
| S3 | A guide by the factorisation of the size. | ADOPTED WITH CHANGE: Remark 3 states the rule; no figure or regime map was added. |
| S4 | Wider open questions (angles near the Clifford points; growth of o(d)). | NOT ADOPTED as text about other angles: nothing is established there, and open question 4 says so. The growth of the periods is open question 1. |
| S5 | A unified voice; every source verified; a clean AI disclosure. | The marks of the AI disclosure statement are cleared in drafts 7 and 8. The verification of each cited source by the author himself is a condition of the publisher and stays with the author. |

## Counts

Rows of the tables above: 21. ARTEFACT: 10 rows (B1 to B9, which are the eleven places of notation, and B11; B9 with a change adopted). WRONG: 1 (B10, with a change adopted). No inconsistency: 1 (B12). KNOWN: 4 (A1, A2, C1, C2). Suggestions: 5 (2 adopted, 1 adopted with change, 1 not adopted, 1 with the author).
