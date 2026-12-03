# Third audit (draft 2 of the T3 paper, the corrections): the outcome of each finding

1 December 2026. Audited file: paper/T3_paper_d2.tex, md5 729a95f548f9ecbae6e1a6234cc43b8e (draft 2, 16 pages). Subject of the audit, as the author asked: the 43 replacements of draft 1; with them the 7 replacements of draft 2, made the same afternoon from two newly read sources, so that no sentence went out unaudited. Auditor: a fresh agent without context, Opus-class, with its own scripts written and run before it opened the suite; brief: audit/AUDIT3_brief.md (section 2.5 of the method); duration 8 minutes. Report: audit/AUDIT3_T3_paper_report.md; the auditor's scripts and outputs: audit/auditor3_files/.

By rule 3 of the method each finding was recomputed or re-read here before the text was changed. The changes are made by paper/patch_T3_paper_d3.py (10 replacements of the text, each matched exactly once) and listed in paper/changes_d2_to_d3.txt. Result: draft 3, paper/T3_paper_d3.tex, md5 ed2473feaf1b63ef6e92d43be417699d, 16 pages; in the class of the journal md5 d75ff75be4ba75be525ab2af053b473f, 17 pages.

## 1. What the auditor found right (as reported)

No mathematical error in the 50 replacements. Applying the two lists of changes to draft 0 and to draft 1 gives draft 1 and draft 2 exactly; nothing else was changed. By its own computation: the one-site gate of the circuit of Ref. [8], the images of X_s and Z_s (with the sign minus for X_s), and the matrix; the polynomials G_5 and G_7 with roots of the orders 5 and 9; the orders modulo Phi and Phi^2 for N = 2 to 59; L(C) for C = 3 to 130 by exact orders independent of Theorem 3, with 94 sizes above 12 C, the first at 15 with 510, and the largest 108086391056891901 at C = 121. Against the PDFs: every statement on Ref. [9] and on both versions of Ref. [8]; the five quoted words of Ref. [8] are exact; the statements on Refs. [1] and [4] changed in draft 1. The renamed notation is complete, with nothing left of the old one. The suite has 395 check lines in 17 outputs and no failure. Of the outcomes of the second audit it confirms 15 as done and disagrees with three (below).

## 2. Findings and outcomes

| Finding | Content | Recomputed or re-read here | Outcome |
|---|---|---|---|
| E1 | Abstract: "checked on smaller ranges" is false for Corollary 4, which was checked on one circuit over the full range, and loose for Theorem 2, which was checked on random samples. (The auditor's disagreement with the outcome of U3 of the second audit.) | Compared with the outputs of facts3m and facts3n: right. The wording was the session's own, chosen against the one the second auditor proposed. | ADOPTED WITH CHANGE of wording, shorter than proposed: general unitaries "checked on samples", a field reversed at an arbitrary site "on chains of up to 40 qubits". The detail stays in Section 9. |
| U1 | Section 9 credits the second implementation with figures it did not recompute: it covered N to 41 and C to 49, while 3C/2 at 64 and 128, the 94 sizes and the largest order came from stored results. (Its disagreement with the outcome of U4.) | Read facts3o: right. | ADOPTED WITH CHANGE: instead of a narrower sentence, the second implementation was extended. facts3o S2c now verifies the stored order at every C from 2 to 130 (129 sizes). The sentence names the ranges: P(N) for N to 41, L(C) for C to 130. |
| I1 | The two image vectors are called "the columns" of the matrix in the order Z, X; they are its second and its first column. | facts3o S2i: b M_C b^-1 has the first column (u + 1/u, 1 + u + 1/u) and the second column (1, 1), C = 3 to 12. | ADOPTED, with the wording proposed. |
| I2 (a) | The new sentence on Ref. [9] uses phi, d and K, which carry other meanings a few lines on or in Lemma 10. | Read: right. | ADOPTED WITH CHANGE: the sentence now uses words and the two letters D and m ("a unitary of dimension D whose entries lie in a number field of degree m over the rationals ... the totient of n divides D! m"). |
| I2 (b) | Theorem 7(c): the exponent became alpha but its partner b stayed, in a proof whose statement sets b_1 = b_N = 0. | Read: right. | ADOPTED WITH CHANGE: no second letter at all ("With 2^alpha the largest power of two that divides N"). |
| G1 | The reason why R commutes with the translation is written nowhere: Corollary 4 points to the proof of Theorem 4, which says "hence". (Its disagreement with the outcome of G1.) | By hand: T R T^-1 = gamma^-1 T U^L T^-1 = R. | ADOPTED: the line is now in the proof of Theorem 4, with the translation written as a calligraphic T. Corollary 4 keeps its reference to that proof. |
| L1 | The formula of the introduction keeps clauses that begin with a symbol, which the first patch removed from Theorem 1; the two statements of one formula differ in wording. | Read: right. | ADOPTED: the wording of Theorem 1. |

Not checked by the auditor, as it says: the version in the class of the journal (it is identical to the audited file from the abstract on, which the patch scripts assert); the volume and article number of Ref. [9], which are not in the PDF and stay under the open point on bibliographic data; the parts of the text that no replacement touches.

## 3. The same errors elsewhere (section 3 of the method)

- E1 and U1 are errors of one kind: a sentence about the checks that says more than was done. Both were written by the session in the first patch, after the second audit had named the point. Section 9 was read again line by line against the seventeen outputs for this kind of error; no further case was found. The README of the archive is corrected.
- I1: the order of the columns is stated in one place only.
- Found during that reading, and of another kind: the working folder of the session still held outputs of five earlier scripts from runs with reduced ranges (for instance C = 3 to 24 for the ring with signs), older than the clean rerun. The archives and the three audits used the outputs of the clean rerun, with the full ranges, and Section 9 agrees with those. The working folder was brought in line with the clean folder.

## 4. Changes of draft 3 that do not come from the audit (marked O in the list of changes)

1. An open point in Section 3: Appendix F of Ref. [8] rests on three papers (Schlingemann, Vogts and Werner; Guetschow; Guetschow, Uphoff, Werner and Zimboras; its Refs. [59] to [61], read off the journal PDF by facts3q S2h, S2i). They are not read. They have to be read and cited, and it has to be checked that they give no period at general sizes, since the claim of Theorem 3 to be new depends on it.
2. Section 9 and the statement on AI use name three audits.
3. The headers of the two files and the draft number.

## 5. Not audited

The 10 replacements of this patch: three changes of wording about the checks and the columns, two changes of letters, one added line of proof, one line of the introduction, one new open point, and two sentences that count the audits.

## 6. Incident

None. Every file of the working folder that changed during the audit was changed by the session itself.
