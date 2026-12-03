# SUGGEST1: outcomes of the suggestions of the fresh agent (on draft 6)

Topic T3, paper "Exact recurrence of the Clifford kicked Ising chain and ring". 1 December 2026.

The author asked at 20:39 that a fresh agent be asked what it would suggest to expand the novelty of the paper and to improve it, and that the suggestions be worked on. The agent was started at 20:44 without context; its report arrived at 21:31 and is kept as received in audit/SUGGEST1_T3_paper_report.md; its scripts and outputs are in audit/suggest_agent_files/. The report is model output. Every item was recomputed before it changed the paper (rule 3 of the method). Gates: facts3w_phase_gate.py (23 checks), facts3x_suggest_gate.py (24 checks), facts3u_biblio_gate.py (47 checks); all passed. Changes are in draft 7 (paper/patch_T3_paper_d7.py, replacements marked P and N).

Classes of outcome: ADOPTED; ADOPTED WITH CHANGE; NOT ADOPTED (with the reason); ALREADY DONE (found in this session before the report arrived).

## Part A of the report: novelty

| No. | Suggestion | Outcome | What was done, and the gate |
| --- | --- | --- | --- |
| A1 | The phase at the recurrence of the chain, with a closed form; a proof sketch through Gauss sums; for the ring a formula, conjectural at odd L. | ALREADY DONE, and ADOPTED WITH CHANGE for the form. | While the agent ran, the session computed the phase from dense state vectors (facts3v), found the rule, and proved it by another route: the step is omega^g times a matrix over Z[i, 1/2], and an automorphism of a cyclotomic field ties the scalar to the trace of one step, which a 2 x 2 transfer matrix of order 3 gives (board, Entry 6, sections 10 to 12; Section 9 of the paper: Lemma 17, Theorems 9 and 10, Remark 4). This proof is complete, the ring at odd L included (through the trace of two steps). From the report the paper takes the second form of the statement, with the Jacobi symbol; it is derived from the first by quadratic reciprocity in the proof, and checked at every N from 2 to 128 (facts3w W3g). The 54 phases that the agent computed up to N = 64 by its own method agree with the theorem (facts3x X5) and are named in Section 10 as a second implementation. The proof sketch of the agent is not used. |
| A2 | One general formula for the residue R of a Clifford unitary. | NOT ADOPTED as a separate statement. | The formula was rederived here and is right (five lines from Lemmas 7 and 9). The proof of Theorem 2(ii) is this argument in the case of a fixed space of dimension one, and the proof of the new Theorem 8 appeals to it in that form. A general lemma would shorten Sections 6 to 8 only if they were rewritten around it; they have been audited three times as they stand. Left for a later version; said to the author. |
| A3 | All Clifford values of the boundary fields on the open chain; in particular the chain with a uniform field and no boundary fields, with the matrix order L(2N) and the period doubled when 3 \| N. | ADOPTED WITH CHANGE. | The chain without boundary fields is the new Theorem 8, with a full proof written here: the chain is the sector of the ring of 2N sites that is invariant under a reflection without fixed sites; the invariant vectors are (1+u) F[s], on which the ring matrix acts freely, so the order is L(2N); the fixed space, the sum over a period and the sign follow the lemmas of the paper. Gate: facts3x X7 (order for N = 2 to 65; period with the signs for N = 2 to 64; the pieces of the proof). The other classes (one boundary field; even g with other ends) are not in the paper; the scope paragraph says that the chain with a boundary field at one end only is not treated. The agent's own evidence covers N <= 16 and was not used as evidence here. |
| A4 | Other graphs: a general statement, vertex-transitive graphs, the complete graph, hypercubes. | NOT ADOPTED. | Outside the title and the scope of the paper, and each statement would need its own proof and gate. Not recomputed here. Said to the author as a possible sequel. |
| A5 | Growth: (i) T_rec >= 2(N+1); (ii) an upper bound of order 2^(N/2); (iii) a divisibility for prime N + 1. | (i) ADOPTED; (ii), (iii) NOT ADOPTED. | (i) is one line from Remark 2 and the degree of pi_n; it is added to open question 1, with "equality at N = 4 and at no other N <= 128" (facts3x X4b). The uniqueness of N = 4 for all N rests on a report that the agent did not see; the paper claims it only for N <= 128. (ii) and (iii) were not recomputed; no time today. |
| A6 | For g = 0 the (N+1)-th power is the mirror; this is Eq. (3) of Raussendorf (2005) and must be cited. | ADOPTED. | Read at the source (audit/QUOTED_web_sources.md). Shown here: for g = 0 the Floquet operator is omega^(-(N+1)) (H on every site)(CZ on every bond), which is Raussendorf's transition function up to that phase and a conjugation by Hadamard gates (facts3x X2, X3). The paper now says that Theorem 7(a) at g = 0 is contained in his result, gives the phase that follows, (-i)^((N+1)^2), and says that g = pi/2 is not covered (signs at odd N). New paragraph in Section 3; one sentence in Section 2.3; new reference. |

## Part B: improvements

| No. | Suggestion | Outcome | What was done |
| --- | --- | --- | --- |
| B1a | Martin, Odlyzko and Wolfram (1984) list the cycle lengths that are L(3) to L(30); the credit to Stephen et al. for listing the period is 35 years late. | ADOPTED. | Read at two sources (the OEIS entry A085596 and a copy of the paper; record in audit/QUOTED_web_sources.md). The 28 numbers are the stored L(3) to L(30) (facts3x X1). The abstract, the introduction (two places) and Section 3 (two places) now give the credit; new reference. What the paper adds for the ring is unchanged: the formula with a proof, the signs, the shift recurrence, the circuit of von Keyserlingk et al. The statement of the report on the rule with x + 1/x could not be read at the source and is not used. |
| B1b | Raussendorf (2005) for Theorem 7(a). | ADOPTED: see A6. | |
| B1c | Anand, Davis and Ghose (kicked top), if A4 is used. | NOT ADOPTED: A4 is not used. | |
| B1d | Bojic (arXiv:2611.33216): a referee may ask. | NOT ADOPTED. | The paper was read on 1 December (board, Entry 5): it treats the first-order rule 150 and does not bear on the second-order recurrence. The author may add a sentence. |
| B2 | Remark 1 and open question 1 undersell Theorem 3.1 of Sutner. | ADOPTED WITH CHANGE. | Theorem 3.1 was read on the page image: the depth of an irreducible polynomial of degree k divides 2^k - 1 or 2^k + 1, and k is the suborder of 2. This is a statement on single roots. Remark 1 is a statement on the least common multiple o(d), and it is sharp as it stands: o(17) = 255 divides neither 15 nor 17. The paper already had the common suborder of partners from Zaidenberg; that sentence now says "2^r - 1 or 2^r + 1" in place of "2^(2r) - 1" and names Theorem 3.1. Open question 1 gets the bound of A5(i). |
| B3 | Length: cut to about 10 000 words (Section 5 to statements, Section 3 halved, protocol detail to the supplement, proofs shortened through A2, abstract under 200 words). | PARTLY. | The abstract is rewritten and has 285 words in the text layer; the publisher's limit, read today, is 300. The list of checks had gone to the supplement in draft 6. The other cuts are not made: they reorder audited sections. Draft 7 has about 16 900 words, more than draft 6, because of Sections 8 (end) and 9. Put to the author as his decision. |
| B4 | Figures: T_rec against N on a log scale; a space-time picture. | NOT ADOPTED today. | No time; a figure needs its own script in the archive. Put to the author. |
| B5 | Physical context: the self-dual point; the boundary fields make the diagonal layer uniform; a consequence for benchmarks. | ADOPTED. | The self-dual point was already in draft 7 (quoted from Ref. [1]). New Eq. (4): U_F = omega^(-(2N+1)) (HS on every site)(CZ on every bond), derived by hand and checked on dense matrices (facts3x X3a); one sentence with three periods: 192 at N = 63, 384 at N = 127, 2251799813685250 at N = 100 (facts3x X4a). No sentence on benchmarks beyond the numbers: the paper establishes nothing on hardware. |
| B6 | "Clifford points" in the title is wider than what is treated. | ADOPTED WITH CHANGE. | The title stays. The scope paragraph names what is treated and, now, what is not (one boundary field); Theorem 8 widens what is treated. |
| B7 | Reorder the paper (matrix; orders cited; signs through A2; chain, ring, boundary table; phase; growth; earlier work last). | NOT ADOPTED. | A reordering after three audits and during the fourth would undo them. Put to the author. |
| B8 | Audit the unaudited drafts; the AI disclosure and the reference list. | ADOPTED. | The fourth audit covers drafts 3 to 7. The marks of the AI disclosure statement are cleared; the reference list is gated entry by entry (facts3u). |

## Part C: things that look wrong or doubtful

| Item | Outcome |
| --- | --- |
| No numerical error found; Tables 1 and 2 reproduced by the agent's own tableau and dense code (N <= 41, C <= 49). | Noted as an independent confirmation; its scripts are in audit/suggest_agent_files/. |
| Credit to Stephen et al. overlooks Martin, Odlyzko and Wolfram. | ADOPTED (B1a). |
| Open question 1 against Theorem 3.1 of Sutner. | ADOPTED WITH CHANGE (B2). |
| Theorem 7(a) presented as new on the unitary. | ADOPTED (A6): for g = 0 it is credited to Raussendorf. |
| The reading of Section 6 of Sutner (periods at powers of two). | The agent agrees with the paper from the text layer; the paper's reading was made on the page images (gate facts3r). The values of 1984 at 4, 8, 16 sites (6, 12, 24) agree with the paper and are now quoted. |

## What the agent did that is used as evidence

Only this: its 54 phases (file s04_out.txt), compared with Theorem 9 by facts3x X5. Its scripts are kept in the archive so that the comparison can be repeated. Nothing else of its computations is quoted in the paper.

## Counts

Suggestions A1 to A6: 1 already done (with the form adopted), 2 adopted (one in part), 1 adopted with change, 2 not adopted. Improvements B1a to B8 (11 rows): 4 adopted, 2 adopted with change, 1 partly, 4 not adopted. Part C: 5 items, no error of the paper; 3 led to changes of credit.

## Addendum of 2 December 2026, after the fourth audit

Two statements of this file describe draft 7 and are changed in draft 8 (audit/AUDIT4_T3_paper_outcomes.md, findings U1 and U2).

- Row A6 and the row "Theorem 7(a) presented as new on the unitary": the paper no longer says that Theorem 7(a) at g = 0 is contained in the result of Raussendorf. His Eq. (3) gives the recurrence after 2(N+1) steps with its phase; that no smaller number of steps gives one follows from the order of the matrix in the proof of Theorem 7(a) (gate facts3y Y2).
- "What the agent did that is used as evidence": the AI disclosure statement of draft 8 also says what the agent proposed: the statement of Theorem 8 (item A3, proved here afterwards) and the rule of Theorem 9 in the form with the Jacobi symbol (item A1, found by the agent on its own while the same rule was found and proved in the session; board, Entry 6, sections 10 to 15).
