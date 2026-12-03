# Predictions for the gate of the fifth audit of the T3 paper: extract of the dated record

Quantum-emergence session, topic T3. Made by make_predictions_extract_e8.py on 3 December 2026, after the runs.
Each block below is the text of one section of the dated record of the paper stage, copied verbatim. The
line in bold above a block is the heading of the section; it carries the time at which the section was
written, by the clock of the session, which was before the script or the part of the script that it names
existed. Nothing in a block was written or changed afterwards.

The outcome of each prediction is in facts4a_audit5_gates_out.txt (the lines A1 to A10) and in
audit/AUDIT5_T3_paper_outcomes.md. All of them were met.

## A. Predictions

#### Block 1. Entry 8

**5. Predictions for the gate facts4a_audit5_gates.py, parts A1 to A9 (written at 09:16 by the clock of the script, before the script exists)**

The gate recomputes the findings of the fifth audit. Standard library only; dense matrices by state vectors (floating point where the definition of U_F is used, exact integers for the circuit of Hadamard and controlled-Z gates). Coordinates of the paper: (x|z), x part first; a Clifford unitary U has the matrix that sends the vector of p to that of U p U^(-1).

- PA1 (E1, I3). For N = 2 to 6, dense: the operator U_F with g = 0, built from the definition (b_1 = b_N = pi/4), acts on (x|z) by M_0 = [[A,1],[1,0]]; the transition function T = (CZ on every bond)(H on every site) acts on (x|z) by [[0,1],[1,A]] and therefore on (z|x) by [[A,1],[1,0]], the matrix C of Eq. (9) of Ref. [13]. Over F_2 for N = 2 to 64: the exchange of the halves turns M_0 into its inverse, which differs from M_0. So the auditor is right, and the sentence of line 736 is wrong as a statement on matrices.
- PA2 (U1, I1, G2). (a) For N = 2 to 7, U_F with g = 0 from the definition equals omega^(-(N+1)) (H on every site)(CZ on every bond) within 1e-9. (b) In exact integers, with H' = [[1,1],[1,-1]]: ((CZ on every bond)(H' on every site))^(N+1) = + 2^(N(N+1)/2) R for N = 2 to 8, R the reflection; the sign is + at every size. (c) For N = 9 to 16 the same power sends the vector |0...0> to + 2^(N(N+1)/2) |0...0>. (d) For N = 2 to 7 the least n with U_F^n a multiple of the identity (g = 0, from the definition) is 2(N+1), and the multiple is (-i)^((N+1)^2): -i for even N and 1 for odd N. (e) R is not the identity for N >= 2. The reason for the phase that the paper can give: the matrices of T and of R are real, so T^(N+1) = c R forces c = +-1 and T^(2(N+1)) = 1.
- PA3 (E2). For N = 2 to 7: the operator with g = 3 pi/4 equals (-i)^N (prod X) U_F and (-i)^N U_F (prod Z) within 1e-9, and it is not a multiple of U_F (prod X) at any of these sizes. Over F_2 for N = 2 to 64: M does not fix the vector of prod X.
- PA4 (G1). For N = 2 to 64, on the ring of 2(N+1) sites: for each of the N vectors e_j + e_(-j), j = 1 to N, the product with 1 + u + 1/u is invariant under the reflection, vanishes at the sites 0 and N+1, and has at the sites 1 to N the entries of (1 + A) e_j.
- PA5 (G2). The appendix of the file of Ref. [13] has the words "What needs to be shown is" once (the statement on the action on X and Z that it proves). WARN if the file is not given.
- PA6 (G3). The greatest cycle length over all states equals the order of the matrix: for the ring rule (order L(C) of the stored output) and the rule with u + 1/u (order C for even C, 2C for odd C) at C = 3 to 9, and for the chain (order P(N) from the stored table) at N = 2 to 9.
- PA7 (U3). For N = 2 to 128 with the stored periods: the form of section 12 of Entry 6, (-1)^[6 | N] omega^((3N+1) T), equals the form with the Jacobi symbol, 1 if 4 | T and (3 | N+1)(-i)^(T/2) otherwise. In the board: section 12 of Entry 6 has the first form, written at 21:09; section 15 has the report of the agent at 21:31 with the Jacobi form; section 18 has "now with the Jacobi form that the agent proposed". WARN for the three needles if the board is not given.
- PA8 (U4). The extract predictions_T3_paper_stage.md has a part "B. Checks that were added and run without a dated prediction".
- PA9 (part 7 of the report). Applying the entries S1 to S5 of changes_d7_to_d8.txt to T3_supplement_d7.tex, and replacing the reference list by that of T3_paper_d8.tex, gives T3_supplement_d8.tex byte for byte (md5 9e80aa3b4cbe37ec0a465f5f688a1e68); the same with S1 to S4 of changes_d8_to_d9.txt gives T3_supplement_d9.tex (md5 adc1cb9b389f483bd7cf6a1c4726a168).
- Expected summary: no FAIL; WARN only where a file is not given.
- A part A10 on the text of draft 10 will be added after the patch, with its own predictions.

#### Block 2. Entry 8

**7. Predictions for part A10 of the gate, the text of draft 10 (written at 09:19, before the patch patch_T3_paper_d10.py and part A10 exist)**

- PA10a. Draft 10 has each of these once: "Entry for entry it is the matrix of Eq.~(9)"; "is, up to a phase, the product $\bigl(\prod_jX_j\bigr)U_F$"; "so this phase is $1$ or $-1$ and $T^{2(N+1)}$ is the identity"; "is not a multiple of the identity for $N\ge2$"; "Indeed, the multiplication commutes with the reflection"; "the maximal cycle length is the order of the map"; "The Jacobi symbol $\bigl(\tfrac{3}{N+1}\bigr)$ is $1$ if"; "with a list of the checks that were made without one"; "Five such audits were made"; "the form of Theorem~\ref{thm:phase} with the Jacobi symbol is the one that agent gave"; "and for $g=0$ (Sec.~\ref{sec:related})"; the address of the repository.
- PA10b. Draft 10 has none of: "with the two halves of the coordinates exchanged it is the matrix"; "that for $g=\pi/4$ times the Pauli string"; "\eqref{eq:g0} adds the phase"; "Four such audits"; "the four audits"; "and not for the other fields of"; "2 December 2026"; "\tocheck".
- PA10c. The supplement of draft 10 has once each: "draft 10, 3 December 2026"; "changed by the patches d7 to d10"; "The five auditors"; "audit/auditor5\_files"; "\texttt{facts4a}" at least twice; the address of the repository; and none of "2 December 2026", "The four auditors", "the four audits".
- PA10d. The labels, the numbers of theorems, lemmas, corollaries and remarks (10, 17, 4, 4) and the reference list of draft 10 are those of draft 9; 19 entries.
- PA10e. The patch makes 17 replacements in the paper and 7 in the supplement, each old text found once.

## B. Checks that were added and run without a dated prediction

None. The check A1c of the gate (the exchanged assignments of the two matrices fail) is the negative of
prediction PA1 and was not written down as a prediction of its own.
