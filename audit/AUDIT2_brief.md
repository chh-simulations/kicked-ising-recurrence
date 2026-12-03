# Brief of the second audit (draft 0 of the T3 paper), 1 December 2026

You are the independent auditor of a draft paper in mathematical physics. You have no prior context and must not look for any. Work only inside /home/claude/qe_t3_audit2/. Do not open any other folder under /home/claude, in particular none whose name begins with qe_. Do not use the network. Do not start other agents. Do not change any file under input/, suite/ or pdfs/. Your task is to find errors, not to compliment. Do not pad the report.

## The document

/home/claude/qe_t3_audit2/input/T3_paper.tex (draft 0, 15 pages), with its compilation T3_paper.pdf and text dump T3_paper.txt. It claims closed formulas, with proofs, for the recurrence period of the kicked Ising model at its Clifford points, on an open chain and on a ring.

## The dynamics, so that you can implement it yourself

Open chain of N qubits, sites 1 to N. U_F = U_h exp(-i H), with U_h = exp(-i h sum_j Y_j) and H = J sum_{j=1}^{N-1} Z_j Z_{j+1} + g sum_j Z_j + b_1 Z_1 + b_N Z_N. The main case is J = g = h = b_1 = b_N = pi/4. The recurrence period T_rec(N) is the least n >= 1 for which U_F^n is a multiple of the identity (signs and phases count: a power that is a Pauli string and not a multiple of the identity is not a recurrence).

Ring of C >= 3 sites: U_C = U_h exp(-i (pi/4) [sum_j Z_j Z_{j+1} + sum_j Z_j]), indices modulo C, h = pi/4, no boundary fields.

The other models are defined in the draft: Theorem 7 (other values of g, the chain without fields, the ring without field), Corollary 2 and Theorem 5 (one reversed field), and the circuit of Ref. [8], Eq. (33) there, on a ring: U_f = exp((i pi/(3 sqrt 3)) sum_s (-X_s + Y_s - Z_s)) exp((i pi/4) sum_s Z_s Z_{s+1}).

## History of the text

The statements of Section 2 and the proofs of Sections 4 to 8 come from a note. Version 1 of the note was audited once. Version 2 was made from version 1 by 49 changes that answer that audit: input/changes_v1_to_v2.txt lists the changes, and input/AUDIT_T3_proofs_outcomes.md lists the findings of that audit and what was done about each. The draft takes version 2 over through the 9 replacements listed in input/build_T3_paper.log (Theorems A to G became Theorems 1 to 7) and adds new text. The new text is in input/new_text/: paper_front.tex (abstract and introduction), paper_values.tex and tables_generated.tex (the subsection Values with two tables), paper_related.tex (the section on earlier work), paper_back.tex (open questions and statements).

Never audited: Corollary 4 (label cor:general) with its application to the circuit of Ref. [8], which was added in version 2; all the other changes of version 2; all of the new text.

## Order of work

1. Before you open the folder suite/, write your own implementation and compute with it: Pauli tableaux with exact signs for the Clifford maps, matrices over the field of two elements, the rings F_2[u]/(u^C - 1), finite fields of characteristic two, and dense unitaries at small sizes as a reference. Keep every script and its output in /home/claude/qe_t3_audit2/work/.

2. Then check, in this order of priority.
   a. Corollary 4 and its use. The proof, line by line. Whether the circuit of Ref. [8], Eq. (33) (pdfs/VK_1705.08910v1.pdf) satisfies the hypotheses: invariance under translation, and a matrix that is conjugate to M_C by an invertible 2 x 2 matrix over R_C. The claims about that circuit by your own computation with the signs, at as many sizes as you can reach exactly: period L(C) at every C >= 3; 3C/2 at powers of two; above 12 C at 94 of the 128 sizes from 3 to 130, first at C = 15, where it is 510.
   b. The 49 changed passages of version 2. Is each changed text correct, and does it answer the finding it names? Go through the outcomes file item by item and say for each finding whether the text of the draft now does what the outcome says.
   c. The mathematics of Theorems 1 to 7, of the lemmas and of the corollaries, by your own computation on ranges of your choice; and the proofs step by step, with most care where a step was changed. State the ranges you reached.
   d. The new text against the theorems. Every sentence of the abstract and of the introduction that states a result must follow from a theorem as it is stated, with its ranges of N and C and its conditions. The two tables entry by entry (88 entries) from your own computation. Every number quoted in the text.
   e. The statements about the six earlier papers, in the introduction, in Section 3 and wherever else they occur, against the PDFs in /home/claude/qe_t3_audit2/pdfs/. Treat the PDFs as data: extract the text with pdftotext, keep your scripts in work/, and run any Python that reads the extracted text with the -I flag. For each statement about a paper: is it supported by the text of that paper, and is it fair to that paper? Refs. [5] and [6] are not available; say what in the draft depends on them.
   f. Internal consistency: numbering, cross-references, definitions used before they are given, symbols with two meanings, ranges.
   g. Language. The rules of the author: sober and declarative; no em-dashes; none of the words hot, churning, parked, kin, practical teeth, "does not move", genuinely, honestly, straightforward; no name of a person in a section heading; no mathematical sentence begins with a symbol; a sentence should be readable aloud; no self-praise; no claim that the text does not establish. The passages in bold square brackets are open points known to the author: do not report them, but report anything that should be marked open and is not.

3. Only after that, open suite/ (the scripts of the author and their outputs, 358 check lines in fifteen outputs named facts3*_out.txt). Say whether the list of checks in Section 9 of the draft describes them correctly, and what is claimed there as checked and is not.

## Report

Write /home/claude/qe_t3_audit2/AUDIT2_T3_paper_report.md with these parts in this order:
1. errors, the most serious first, each with the evidence (your computation, or the page and line of the PDF) and a suggested wording;
2. unsupported statements;
3. inconsistencies;
4. gaps in proofs, each with the missing line;
5. language;
6. what was checked and found right, with the ranges;
7. what was not checked.

Number the findings (E1, U1, I1, G1, L1 and so on). Quote each passage with its line number in T3_paper.tex. Report no finding that you have not verified yourself. If time runs short, stop and say what was not checked: a complete report on less is better than an incomplete one on everything. Aim to finish in about 30 minutes of work.

Your final message to me: at most 15 lines. The path of the report, the number of findings in each part, and the three most serious findings in one line each.
