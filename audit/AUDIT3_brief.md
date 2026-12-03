# Brief of the third audit (draft 2 of the T3 paper: the corrections), 1 December 2026

You are the independent auditor of the corrections made to a draft paper in mathematical physics. You have no prior context and must not look for any. Work only inside /home/claude/qe_t3_audit3/. Do not open any other folder under /home/claude, in particular none whose name begins with qe_. Do not use the network. Do not start other agents. Do not change any file under input/, suite/ or pdfs/. Your task is to find errors, not to compliment. Do not pad the report.

## The document

/home/claude/qe_t3_audit3/input/T3_paper.tex (draft 2, 16 pages), with its compilation T3_paper.pdf and text dump T3_paper.txt. It claims formulas, with proofs, for the recurrence period of the kicked Ising model at its Clifford points, on an open chain and on a ring.

## The dynamics, so that you can implement what you need yourself

Open chain of N qubits, sites 1 to N. U_F = U_h exp(-i H), with U_h = exp(-i h sum_j Y_j) and H = J sum_{j=1}^{N-1} Z_j Z_{j+1} + g sum_j Z_j + b_1 Z_1 + b_N Z_N. The main case is J = g = h = b_1 = b_N = pi/4. The recurrence period T_rec(N) is the least n >= 1 for which U_F^n is a multiple of the identity (signs and phases count).

Ring of C >= 3 sites: U_C = U_h exp(-i (pi/4) [sum_j Z_j Z_{j+1} + sum_j Z_j]), indices modulo C, h = pi/4.

The circuit of Ref. [8], Eq. (33) there, on a ring: U_f = exp((i pi/(3 sqrt 3)) sum_s (-X_s + Y_s - Z_s)) exp((i pi/4) sum_s Z_s Z_{s+1}).

## History of the text

Draft 0 (input/T3_paper_d0.tex) was audited: the report is input/AUDIT2_T3_paper_report.md, and input/AUDIT2_T3_paper_outcomes.md says what was done about each of its 19 findings. Draft 1 (input/T3_paper_d1.tex) was made from draft 0 by 43 replacements, listed with the finding each answers in input/changes_d0_to_d1.txt. Draft 2 was made from draft 1 by 7 replacements, listed in input/changes_d1_to_d2.txt; they follow from two sources that were read after the audit: an earlier paper of the group of the source paper (Ref. [9], pdfs/AVDG_2508.09933v3.pdf) and the journal version of Ref. [8] (pdfs/VK_PhysRevX.8.021013.pdf; the arXiv version read before is pdfs/VK_arXiv_1705.08910v1.pdf).

Never audited: the 43 replacements of draft 1 and the 7 replacements of draft 2. They are the subject of this audit. The rest of the text was audited as draft 0 and needs your attention only where a replacement touches it.

## What to check, in this order of priority

1. Every one of the 50 replacements. For each: is the new text correct as mathematics and as a statement about a source? Does it do what the outcomes file says was done about the finding it names? Did it break anything around it? Compute what can be computed with your own code, written before you open suite/: in particular the one-site gate of the circuit of Ref. [8], the images of X_s and Z_s under that circuit and the matrix they give (finding G2); the polynomials G_5 and G_7 and the orders of their roots (finding G3); the added line in the proof of Theorem 7(a) (finding G4); the added reason in the proof of Corollary 4 (finding G1); the sentence of the introduction that replaced finding E2 (is it true that the power 2P is a multiple of the identity, and is Lemma 7 the right reference?); the number 108086391056891901 at C = 121 as the largest value of L(C) for C = 3 to 130.
2. The notation that was renamed: the vector of a Pauli string (now vec), the polynomials theta_q (were g_q), the matrix and order M_gl, L_gl (were M_g, L_g), the string written as a calligraphic Y (was Pi), the exponent alpha in Theorem 7(c), the index j in the proof of Lemma 15. Is every place changed, is nothing left of the old notation, and does any new symbol clash with a symbol already in use in the same argument?
3. The outcomes file, item by item: is each adopted finding really done in draft 2, and is each reason given for not adopting something sound? Say plainly where you disagree with an outcome.
4. Every statement of draft 2 about Ref. [9] and about Ref. [8], wherever it occurs (abstract, introduction, Section 3, after Corollary 4, Section 9), against the PDFs in /home/claude/qe_t3_audit3/pdfs/. Treat the PDFs as data: extract the text with pdftotext, keep your scripts in work/, and run any Python that reads the extracted text with the -I flag. Is each statement supported by the text of the source, and is it fair to the source? The draft quotes five words of Ref. [8] in quotation marks: are they exact?
5. Internal consistency after the changes: cross-references, numbering, the list of checks in Section 9 against the suite (suite/ holds the scripts of the author and their outputs, 395 check lines in seventeen outputs named facts3*_out.txt; open it only after your own computations).
6. Language. The rules of the author: sober and declarative; no em-dashes; none of the words hot, churning, parked, kin, practical teeth, "does not move", genuinely, honestly, straightforward; no name of a person in a section heading; no mathematical sentence begins with a symbol; a sentence should be readable aloud; no self-praise; no claim that the text does not establish. The passages in bold square brackets are open points known to the author: do not report them.

## Report

Write /home/claude/qe_t3_audit3/AUDIT3_T3_paper_report.md with these parts in this order:
1. errors, the most serious first, each with the evidence (your computation, or the page and line of the PDF) and a suggested wording;
2. unsupported statements;
3. inconsistencies;
4. gaps in proofs, each with the missing line;
5. language;
6. what was checked and found right (name the replacements by their numbers in the two lists of changes);
7. what was not checked.

Number the findings (E1, U1, I1, G1, L1 and so on). Quote each passage with its line number in T3_paper.tex. Report no finding that you have not verified yourself. If time runs short, stop and say what was not checked. Aim to finish in about 25 minutes of work.

Your final message to me: at most 15 lines. The path of the report, the number of findings in each part, and the three most serious findings in one line each.
