# Second audit (draft 0 of the T3 paper): the outcome of each finding

1 December 2026. Audited file: paper/T3_paper_d0.tex, md5 d26d1ed34b72feb59c94f98b5cbbaf7c (draft 0, 15 pages). Auditor: a fresh agent without context, Opus-class, with its own implementation written before it opened the suite; brief: audit/AUDIT2_brief.md (section 2.5 of the method); duration 15.5 minutes. Report: audit/AUDIT2_T3_paper_report.md; the auditor's scripts and outputs: audit/auditor2_files/.

By rule 3 of the method each finding was recomputed or re-read here before the text was changed. New gate: facts3p_audit2_gates.py (18 checks, no failure). The changes are made by paper/patch_T3_paper_d1.py (43 replacements of the text, each matched the stated number of times) and listed in paper/changes_d0_to_d1.txt. Result: draft 1, paper/T3_paper.tex, md5 fab4a12d4e54bb93b29cd0f158eebef3, 16 pages; in the class of the journal 17 pages.

## 1. What the auditor found right (as reported; not repeated here)

No mathematical error in Theorems 1 to 7, the lemmas and the corollaries, by its own tableaux with signs on N = 2 to 128 and C = 3 to 130. All 88 entries of the two tables and all numbers quoted in the text. The circuit of von Keyserlingk et al.: period L(C) at every C = 3 to 130; above 12 C at 94 of the 128 sizes, first at C = 15 with 510. The outcomes of the first audit are done in the text item by item, F3 excepted. The list of checks of Section 9 describes the 358 checks of the suite, with the exception of finding U4.

## 2. Findings and outcomes

| Finding | Content | Recomputed or re-read here | Outcome |
|---|---|---|---|
| E1 | The new paragraph Tools says that Vadali and Turner credit the factorisation and the order rule to Sutner and to Guan and He. They credit to Sutner only their Theorems 3.1 and 3.2, prove the factorisation themselves, and tie the order rule to Guan and He. | facts3p S1 (six checks on the PDF): the credit "proven in" the reference [17] occurs in exactly two places, before Theorem 3.1 and for the recursions of Theorem 3.2; the rule is "established by Guan and He [7]". | ADOPTED. The paragraph now says what is taken from where. |
| E2 | Introduction: "A linear map on a finite space has a finite order" is false without invertibility, and the step to a multiple of the identity leaves out the signs. | Read: right on both counts; Lemma 7 is what gives the step. | ADOPTED WITH CHANGE of wording: the matrix is invertible and has a finite order P; the power P is a phase times a Pauli string and the power 2P a multiple of the identity (Lemma 7). |
| U1 | "in closed form" is not established: every period runs through the numbers o(d), for which the text itself says no closed expression is known. | Read: right. | ADOPTED WITH CHANGE: "a formula for the periods at every size ... The formula reduces each period to the factorisation of the size and to the numbers o(d)". The words closed form no longer occur. |
| U2 | Section 3: the source paper does not "introduce" the family; it calls the chain a well known model, and its family (Eq. (32)) has g a rational multiple of pi, the Clifford members being given by its Eq. (33). | facts3p S2 (three checks on the PDF). | ADOPTED. The same looseness stood in one sentence taken over from the note (Section 2: "The family of Ref. [1] ... is ... g a multiple of pi/4"); it is corrected too ("The Clifford members of the family ... are", "cover them"). |
| U3 | Abstract: "The theorems were checked ... up to 128 qubits and ... 130 sites" covers more than was checked (Theorem 2 for general U to N = 40 on samples; Corollary 4 on one circuit; Corollary 2 at every site to N = 40). | Compared with the outputs of facts3n and facts3m: right. | ADOPTED WITH CHANGE of wording: the range is claimed for the models of the paper; general unitaries and a field reversed at an arbitrary site are said to be checked on smaller ranges. |
| U4 | "the entries were recomputed by a second implementation": facts3o recomputes the orders P(N) and L(C), not the periods with their signs. | Read facts3o: right. | ADOPTED in the text and in the list of checks: "the orders P(N) and L(C) were recomputed". The periods with signs rest on the first implementation and, since this audit, on the auditor's tableaux. No sign computation was added to facts3o. |
| I1 | The letter v is the exponent in N + 1 = 2^v q and also the vector v(p) of a Pauli string, in the same proofs. Minor cases: e, tau, H, c, s. | Counted: eleven places with the vector meaning. | ADOPTED for v: the vector of a string is now vec(p) in all places. NOT ADOPTED for e, tau, H, c, s: in each pair the two meanings carry different indices or stand in different proofs and never meet in one argument. |
| I2 | Theorem 7(c): the letter a is an exponent and a vector in one sentence. | Read: right. | ADOPTED: the exponent is now alpha. |
| I3 | Proof of Lemma 15: the letter k is the residue field and a summation index. | Read: right. | ADOPTED: the index is now j. |
| I4 | Two passages give different accounts of the credits of Vadali and Turner. | Follows from E1. | ADOPTED with E1. |
| I5 | Finding F3 of the first audit was left open and is not marked: g beside g_q, the matrix M_g at g = 0, Pi beside pi_n. | Counted: g_q 15 places, M_g 8, L_g 2, Pi 8. | ADOPTED by change, not by a mark: g_q is now theta_q, M_g and L_g are M_gl and L_gl, Pi is a calligraphic Y. The clash of G_q with Theorem G went with the numbering of the theorems. Still as before: k in Remark 1 and k the residue field, in different sections. |
| I6 | The open point on von Keyserlingk et al. marks one paragraph; the same statements stand in the abstract, the introduction and after Corollary 4. | Read: right. | ADOPTED WITH CHANGE: one mark that names all the places. |
| G1 | Corollary 4: the invariance of the vector of R under translation is stated without its reason. | Read: the reason is the one of the proof of Theorem 4. | ADOPTED. |
| G2 | The claim that the circuit of von Keyserlingk et al. has the matrix M_SDKI is asserted, not derived, and the use of Corollary 4 rests on it. | facts3p S3 (four checks): the one-site gate is (1 + i(-X+Y-Z))/2 exactly; it sends X to Z and Z to -Y; dense at C = 3, 4, 5 the images of X_s and Z_s are +-Y Z Y and -Y. Also by hand: the bonds send X_s to -Z X Z. | ADOPTED: the circuit is written out as a numbered equation and the derivation is given in four sentences. The remark of the auditor on the other convention (the inverse matrix is conjugate to M_C by the swap) was not added; the period of a unitary and of its inverse are the same. |
| G3 | Corollary 1: the values o(5) = 5 and o(7) = 9 rest on a computation that is not shown. | facts3p S4 (four checks): G_5 = l^4 + l^3 + l^2 + l + 1 and G_7 = l^6 + l^3 + 1 = (l^9 + 1)/(l^3 + 1), with no root of smaller order. Also by hand. | ADOPTED: the two polynomials are in the proof. |
| G4 | Theorem 7(a): one line is missing between the order modulo Phi and the order of M_0. | facts3p S5 (N = 2 to 40). | ADOPTED: "the order modulo Phi^2 is a multiple of it". |
| L1 | Four clauses begin with a symbol after a colon or a semicolon. | Read. | ADOPTED in the four places. |
| L2 | Abstract: the clause "The period is the order P(N) ..." is false on its own when 3 divides N + 1. | Read: right. | ADOPTED: "..., doubled by the signs of the Pauli strings exactly when 3 divides N + 1. The order P(N) is obtained from ...". |
| L3 | A sentence begins with the label (iii). | Read. | ADOPTED: "Part (iii) is Lemma 11." |

Remarks of the auditor that are not findings:
- Fairness to von Keyserlingk et al.: their main text states a recurrence time linear in the size without restriction, and only the appendix restricts to powers of two. NOT CHANGED now: the draft quotes both statements, and the comparison waits for the journal version of that paper.
- "By three paths" for Theorem 1 holds at every N with the two paths of facts3_t3_pred and the polynomial path of facts3d; the brute force covers 77 sizes. NOT CHANGED: the text agrees with this.

## 3. The same errors elsewhere (section 3 of the method)

- U2: the loose sentence on the family stands in the note T3_proofs.tex version 2 and in entry 1 of BOARD_T3_recurrence.md. The note is not patched; the paper replaces it. The boards are dated records and are not edited; the correction is recorded in BOARD_T3_paper.md.
- U1: [A sentence on a working document of the author, which is not part of the public copy, is left out here.]
- U4: the README of the archive 01c said that the table script "recomputes the printed ranges". The README of the next archive says what is recomputed.
- E1: the note and the boards give the credits correctly; the error was in the new paragraph only.

## 4. Changes of draft 1 that do not come from the audit (marked O in the list of changes)

1. A mark in the introduction: the earlier paper of the group of the source paper (Quantum 10, 2074 (2026), arXiv:2508.09933), found on 1 December, is not read and has to be read and cited.
2. Two lines that were too wide in the class of the journal: a formula of the proof of Lemma 5 is displayed; one sentence of Section 3 is reworded.
3. The statement on AI use: the auditor is called a separate AI agent; two audits are named; one mark says that the corrections after the second audit are not audited.
4. The headers of the two files and the draft number.

## 5. Not audited

The 43 replacements of this patch. They are corrections of wording, notation and attribution, four added lines of proof and one derivation (G2), each gated as listed above. By rule 6 of the method a further audit follows a major correction; whether this patch counts as one is for the author to say.

## 6. Incident

None. Every file of the working folder that changed during the audit was changed by the session itself (checked by modification times against the launch at 10:16).
