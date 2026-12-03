# Fifth audit of the T3 paper: drafts 8 and 9 (the 49 replacements), 3 December 2026

Subject: input/T3_paper.tex (draft 9, md5 e512a4e6...), its supplement, and the 24 + 5 and 16 + 4 replacements listed in input/changes_d7_to_d8.txt and input/changes_d8_to_d9.txt. Line numbers are those of input/T3_paper.tex.

My own code (work/, written and run before suite/ was opened):
- work/a5_gf2.py (output work/a5_gf2_out.txt): GF(2) matrices. It verifies every entry of Tables 1 and 2 as an exact order (M^n = 1 and M^(n/p) != 1 for each prime p | n), N = 2..41 and C = 2..49. It checks Corollary 3 and P(N) | L(2(N+1)) on these values, and the embedding after Corollary 3 (invariance, vanishing at 0 and N+1, action 1 + A, and M_{2(N+1)} E = E M on the pair embedding) for N = 2..60. It also checks the reflection of Theorem 8 for N = 2..40, the order L(2N) of M' for N = 2..24, and the fixed space of M (Lemma 8) for N = 2..60.
- work/a5_dense.py (output work/a5_dense_out.txt): dense unitaries. It gives U_F, T_rec and the scalar for N = 2..10, the g = 3pi/4 operator, the chain without boundary fields for N = 2..10, the transition function T of Raussendorf (T^(N+1) against the reflection R as operators; powers below 2(N+1); the signal of remark 2), U_F(g=0)^(2(N+1)), and g = pi/2.
- work/a5_more.py (output work/a5_more_out.txt): over F2 for N = 2..64. It checks remark 2 of Raussendorf (whether Z_j is in the stabiliser group of T^t|0>), the order of the matrix of T, and the conventions of his Eq. (9) against M_0.
- work/a5_diff.py: rebuilds drafts 8 and 9 from draft 7 by applying the two change lists.
- work/txt/, work/img/: pdftotext of the two PDFs, and pages 27 and 28 of MOW1984.pdf as images (read).

No text inside any file asked me to do anything. The board (suite/BOARD_T3_paper_entries1-7.md) holds working notes addressed to the session ("To resume: start at item 5 ..."). I read them as data.

---

## 1. Errors

**E1. The proof of Theorem 7(a) misstates the convention of Raussendorf's Eq. (9) (line 736).**
Text: "Let $M_0=\begin{pmatrix}A&1\\1&0\end{pmatrix}$; with the two halves of the coordinates exchanged it is the matrix of Eq.~(9) of Ref.~\cite{Raussendorf}."
- His Eq. (9) is C = [[Gamma, I],[I, 0]] acting on a = (z over x), with z first (pdfs/Raussendorf2005.pdf, p. 2, right column: "a = (z; x) ... C = (Gamma I; I 0)"). So M_0 is entry for entry the matrix C, with no exchange.
- If the halves of M_0 are exchanged, F M_0 F = [[0,1],[1,A]]. That is M_0^(-1), not C.
- The true statement behind the sentence is that T, in the paper's (x|z) coordinates, has the matrix F M_0 F, because U_F(g=0) is H T H up to a phase. In his (z|x) coordinates that matrix becomes C = M_0.
- Evidence: work/a5_more.py, N = 2..64. The matrix of conjugation by T = (prod CZ)(prod H) in (x|z) is [[0,1],[1,A]]. It is the inverse of M_0, and F M_0 F differs from M_0 at every N.
- The gate facts3z Z4, found afterwards in suite/, checks only that T acts on (z over x) by C. That statement is true, but it is not the sentence printed.
- Line 387 ("its action on Pauli strings is the matrix of his Eq. (9)", said of T) is right in his convention.
- Suggested wording: "Let M_0 = ...; this is the matrix C of Eq. (9) of Ref. [13], which acts on vectors written with the z-part first: the Hadamard gates that relate U_F to T exchange the two halves."

**E2. The sentence after Theorem 7 gives the wrong order of the factors (line 234).**
Text: "The operator for $g=3\pi/4$ is, up to a phase, that for $g=\pi/4$ times the Pauli string $\prod_jX_j$".
- Read as U_F prod X_j, this is false. The true statement is (prod X_j) U_F, equivalently U_F prod Z_j, which is what the proof of 7(b) says (line 741).
- Evidence: work/a5_dense.py, N = 2..9. U(3pi/4) is proportional to (prod X)U_F at every N and to U_F(prod X) at none.
- The conclusion is unaffected, because U_F P = P^(-1)(P U_F)P is conjugate to P U_F. The sentence was added in draft 9 in answer to point 1(e) of the second review, and it is less exact than the proof it points to.
- The second half is right: prod X_j commutes with Q when 3 | N+1, because Q has an even number 2(N+1)/3 of Y factors (dense check for N = 2, 5, 8).
- Suggested wording: "The operator for g = 3pi/4 is, up to a phase, the product of the Pauli string prod_j X_j with the operator for g = pi/4, the string standing on the left; ...".

No error was found in the new mathematics: the paragraph after Corollary 3, the proof of Theorem 8, Lemma 17 and Theorems 9 and 10. See part 6.

## 2. Unsupported statements

**U1. The phase at g = 0 (line 390) has no proof in the paper and is not in the source.**
Text: "\eqref{eq:g0} adds the phase: $U_F^{2(N+1)}=(-i)^{(N+1)^2}$".
- Eq. (g0) gives this only if T^(2(N+1)) = 1 exactly, as an operator.
- Raussendorf states T^(N+1) = R, but his appendix proves only the action by conjugation: "What needs to be shown is T^{N+1}(X_p) = X_p and T^{N+1}(Z_p) = Z_p" (p. 6). That fixes T^(N+1) only up to a global phase.
- The statement is true: my dense computation gives T^(N+1) = R exactly and U_F(g=0)^(2(N+1)) = (-i)^((N+1)^2) for N = 2..10. Neither the paper nor the source proves it.
- The record confirms that this check was run without a dated prediction (suite/predictions_T3_paper_stage.md, block 15).
- Suggested wording: "... and with T^(N+1) = R as an identity of operators, which we checked for N <= 64 (the appendix of Ref. [13] proves it up to a phase), Eq. (g0) gives U_F^(2(N+1)) = (-i)^((N+1)^2)". Alternatively, add the one-line proof: R permutes the computational basis and fixes |0...0>, and since the expectation of S_Z is N there, the phase is 1. The phase can be fixed by that matrix element only if the operator identity up to a phase is granted.

**U2. The data availability statement says the archive is "openly available at Zenodo" (line 899), but the record is only reserved.**
- The record of the author's own session says the Zenodo record "is reserved and not published" (board, Entry 6, section 25 C.3). Entry 7, section 7.1 says this item still stands.
- suite/README_qe_t3.txt has "The DOI on the title page is reserved; the data availability statement supposes that this archive ... is in that record".
- The supplement makes the same statement ("scripts of the archive at Zenodo").
- Suggested action: publish the record before submission, or write "will be openly available at ... on publication".

**U3. The AI disclosure omits that the session took the Jacobi form of Theorem 9 from the second agent and read the agent's working folder before its report arrived (line 908).**
- "In the sessions the same rule had been found and proved before the report of that agent arrived" is supported. The rule was conjectured at 21:02 and proved by 21:09; the report arrived at 21:31 (board, Entry 6, sections 10 to 12 and 15; gate facts3y Y3).
- The same record shows two more things. The session read the agent's phase table in its folder at 21:17 and its script at 21:21, before the report (sections 14.3 and 15.4). And the statement of Theorem 9 is "now with the Jacobi form that the agent proposed" (section 18.4).
- The disclosure says only that the agent "gave it in the form with the Jacobi symbol".
- Suggested wording: add "the form of Theorem 9 with the Jacobi symbol is the one that agent gave".

**U4. "For the principal computations the expected outcome was written down and dated before the run" (line 869) rests on self-dated text, and two printed statements had no prediction.**
- The prediction file suite/predictions_T3_paper_stage.md is an extract "made ... after the runs". Its blocks are verbatim from the board, whose times come from the session's own script clock, so the dating cannot be checked from outside. Facts3y Y4 confirms that the blocks are verbatim.
- Its part B names checks run without a prediction. These include the g = 0 phase of U1 and the bound T_rec >= 2(N+1) printed in open question 1.
- The sentence is defensible as worded ("principal"). The paper should not imply more than this.

**U5. The disclosure on what has not been audited (line 907) leaves out the draft-8 changes that came from the session's own reading.**
- The text names "The corrections that answer the fourth audit, and the changes of the ninth draft".
- Draft 8 also has the replacements labelled O in changes_d7_to_d8.txt: items 4 to 8, 17, 18 and part of 16. Among them are the moved sentences on Ref. [1], the extended list of contributions in Sec. 3, and the rule for the Jacobi symbol in Theorem 9. These were not audited either until now.
- This audit now covers them, so the sentence will in any case have to be rewritten.

## 3. Inconsistencies

**I1. The phase for g = 0 is stated in one place and declared not determined in two others.**
- Line 390 gives U_F^(2(N+1)) = (-i)^((N+1)^2) for g = 0.
- Line 125 (scope) has "The phase at the recurrence is determined for the chain (model) and the ring (ring), and not for the other fields of Sec. 8". Line 892 (open question 2) has "For the other fields of Sec. 8 ... it has not been computed".
- g = 0 is one of those fields (Theorem 7(a)). Either remove the phase from line 390 or except g = 0 in lines 125 and 892.

**I2. The header of the supplement was not brought up to date.**
- input/T3_supplement.tex, line 2: "Made by patch_T3_paper_d6.py ..., and changed by patch_T3_paper_d7.py."
- Line 1 says draft 9, and patches d8 and d9 changed the file (changes S1 to S5 and S1 to S4). The paper's header (lines 1 to 2) was updated.

**I3. Line 387 and line 736 describe the same matrix in two incompatible ways.**
- Line 387 says, of T, that "its action on Pauli strings is the matrix of his Eq. (9)". Line 736 says M_0, the matrix of U_F, becomes that matrix "with the two halves of the coordinates exchanged". See E1.

The paper itself is consistent with its change lists. work/a5_diff.py applies the 24 replacements to draft 7 and gets draft 8 byte for byte, then the 16 replacements to draft 8 and gets draft 9 byte for byte. Each "old" text occurs exactly once, and the md5 sums match the lists. The supplements of drafts 7 and 8 are not in input/, so the 5 + 4 replacements of the supplement could not be checked this way.

## 4. Gaps in proofs

**G1. The paragraph after Corollary 3 (line 665) does not show why the conditions are kept.**
- It claims that vectors invariant under j -> -j that vanish at 0 and N+1 are sent to such vectors, but gives no reason. The claim is true (work/a5_gf2.py, N = 2..60).
- Missing line: "The reflection commutes with 1 + u + u^(-1), and at the site 0 the image has the entry x_{-1} + x_0 + x_1 = 2x_1 = 0, at the site N+1 the entry x_N + x_{N+1} + x_{N+2} = 2x_N = 0, since x_{N+2} = x_{-(N+2)} = x_N on the ring of 2(N+1) sites."

**G2. The minimality claimed from Raussendorf's remark (line 389) also needs his Eq. (3).**
- "it follows that no power of T below the 2(N+1)-th is a multiple of the identity" is valid, but only together with Eq. (3) and the fact that R is not a multiple of the identity for N >= 2. The remark alone leaves t = N+1 open.
- Missing words: "...; since T^(N+1) = R is not a multiple of the identity, it follows ...".
- I checked the remark itself. It is true for N = 2..10 with signs (dense), and its "zero otherwise" part holds for N = 2..64 over F2: no Z_j lies in the stabiliser group of T^t|0> for t not a multiple of N+1, and all do for t = N+1.

**G3. Line 331 and the proof of Theorem 7(d) take the "maximal cycle length" of Ref. [8] to be the order of the matrix without saying why.**
- For an invertible linear map over a field the two are equal, because some vector has the minimal polynomial as its annihilator. One clause would close this.
- The values agree in any case: the 28 numbers on page 245 equal L(3) to L(30) of Table 2, and my exact orders verify Table 2.

## 5. Language

**L1. The sentence of the introduction that gives the rule for the phase is too long to read aloud (line 108).**
- It runs about 80 words with two displayed symbols and a case split. Split it after "(Theorem 9)", for example: "... and otherwise it is (3/(N+1))(-i)^(T_rec(N)/2), which is i or -i. The Jacobi symbol (3/(N+1)) is 1 if ... and -1 if ... modulo 12."

**L2. "\eqref{eq:g0} adds the phase" (line 390) makes an equation the subject of an action.**
- Combined with U1: "with Eq. (g0) one obtains the phase ...".

Scan of draft 9 and its supplement: no em-dash, none of the excluded words, and no name of a person in a section or paragraph heading. The heading "The chain with g = 0" carries no name. I found no new sentence beginning with a symbol.

## 6. What was checked and found right

- **Paragraph after Corollary 3.** Every claim is right, for N = 2..60:
  - the invariance and vanishing are kept;
  - the action on the sites 1..N is 1 + A;
  - M_{2(N+1)} restricted to the pairs is M;
  - hence P(N) | L(2(N+1)).
  - Also L(2(N+1)) = lcm(3, P(N)) for N = 2..23 from my verified table orders.
- **Theorem 8, whole proof.** I verified:
  - the mirror images of the sites 1 and N;
  - the commutation with 1 + u + u^(-1);
  - the restriction identity (N = 2..40);
  - the order L(2N) (N = 2..24);
  - the fixed vectors (x_j = 0 exactly when j = 2 mod 3, nonzero solution only when 3 | N);
  - the count of anticommuting terms (2 kappa sites and 2 kappa bonds, product the identity);
  - the "it is not zero" step through the factor d = 3;
  - the printed periods 6, 24, 12, 30, 48, 18, 24, 168, 60 for N = 2..10 (dense).
  - The sentence "the string R is trivial when 3 does not divide N" now follows correctly.
- **Lemma 17 with its proof.** It is consistent with the letter m throughout: m = 4k and m = 2 mod 4, n = m+1 and n = m+2 coprime to 4m, i^n as stated, and the clause on the trace.
  - Theorem 9 applies it with m = T and Theorem 10 with m = L. Both say so, and neither mixes up T and m.
  - Section 9 writes p for a Pauli string everywhere (eq:GP and the lines after it). The other occurrences of P in Section 9 are the order P(N).
- **Theorem 9 and the introduction.** The rule in the introduction is the statement of Theorem 9, including the classes modulo 12 of the Jacobi symbol (3/n). The step through quadratic reciprocity is right.
  - The dense scalar U_F^T_rec for N = 2..10 is 1, 1, i, 1, i, 1, 1, 1, i. This equals the introduction's rule, Eq. (phase) and line 846. The periods equal the published nine values.
- **Lemma 8 and the sentence after Theorem 2.** The fixed space of M has dimension 1 exactly when 3 | N+1 and 0 otherwise, and q is fixed (N = 2..60).
- **Raussendorf (pdfs/Raussendorf2005.pdf, text layer and full reading).**
  - "a full cycle ... takes 2(N+1) steps": p. 4, "Such an elementary 'clock cycle' takes 2(N+1) time steps". Fair.
  - Remark 2 (p. 5, "<S_Z(t)> = N delta(t mod N+1)", no proof): rendered fairly and true (G2).
  - "Eq. (3), proved in his appendix": fair.
  - The appendix folds the recurrence with x + x^(-1) by images at +-i + 2l(N+1) (Eq. (A4), Fig. 3). "By the same folding" is fair.
  - "in substance": fair, since the bound is proved and the minimality rests on an unproved remark that the paper names as such.
  - The paper does not attribute more to him than he has, apart from the phase (U1) and the convention (E1).
  - g = pi/2: U^(N+1) is proportional to R for even N and not for odd N >= 3, and the period is 2(N+1) (dense, N = 2..9).
- **Martin, Odlyzko and Wolfram (page images of pp. 245, 246 read).**
  - Sec. 4E: "Pi_N = kN/2 (k even, N even), = kN (otherwise). (The proof is straightforward when k=2.)" The rendering "N for even N and 2N for odd N; the proof is said there to be simple and is not given" is fair. The source introduces the formula with "It then appears that".
  - The 28 numbers for x + 1 + x^(-1) (N = 3..30) are L(3)..L(30) of Table 2, with no formula.
  - Sec. 4F: the embedding (4.13) of a chain with a_0 = a_{N+1} = 0 in a ring of 2N+2 sites, with Pi^(0,0)_N | Pi_{2N+2}, is in the setting of first-order rules. Line 666 is fair.
  - All statements on Ref. [8] in the abstract, the introduction, Sec. 3 (three places), the proof of 7(d), after Corollary 3 and in Sec. 10 match the file.
- **AI disclosure.**
  - Four audits with the stated subjects: proofs v1, draft 0, draft 2 ("the corrections"), draft 7 (suite/audit/AUDIT*_brief.md).
  - The fourth report has a part "7. Not checked".
  - The second agent was given draft 6 and asked for suggestions, and proposed the statement of Theorem 8 with evidence (facts3y Y3; outcomes U2).
  - References [8] and [13] were pointed out by that agent (board 15.3) and later supplied as files. The first file sent for [13] was another paper; it was replaced (Entry 7, sections 2.5 and 5.1), and the file in pdfs/ is the right one.
  - The auditor folders named in the supplement exist and hold programs.
- **Section 10 and the supplement.** The ranges of the new items match the outputs: Y1 N = 2..40, Y2 N = 2..64, Y5 N = 2..6 and C = 3..7, Z3 and Z4 N = 2..64, Z5 C = 3..130, Z6 N = 2..40, Z7.
- **Internal references.** Every \ref and \cite has a label or bibitem, there is no "??" in either text dump, and the supplement's numbers match the paper. Line 188 has Lemma 8, line 736 Eq. (9), line 666 Corollary 3, and Lemma 17 and Theorems 8 to 10 are numbered as cited.
- **Fourth audit outcomes.** All twelve answers are in draft 8 as the outcomes file says, and I agree with them:
  - E1/L1 and G2 (lines 773 to 774);
  - G1/L2 (line 781);
  - G3, L3, L4 (lines 793 to 815);
  - U2 and U3 (lines 869, 875, 908), with U3 and U4 above;
  - I1 (a script; not re-read).
  - U1 was then superseded in draft 9 by reading the full source, which I find justified (G2).
- **Second review outcomes.** I agree with the outcomes of points 1(a) to 1(j), 12(d) and 13. On 1(a), the literature condition for self-duality is |J| = |h| = pi/4 for any longitudinal field. Ref. [1] itself is not in my files, so its quotation is unchecked.
  - Not answered in the outcomes file: the suggestions 2.3 (foreground the sign mechanism), 2.12 (a) to (c), the request to put spot checks in the text (1(g), "include such a spot-check"), the unification of chain/path and ring/cycle (2.9, second half), and the two "nice-to-have" items. These are minor, but the file claims to give the outcome "point by point".
  - 1(e) was answered with a sentence that has the error E2.

## 7. What was not checked

- The supplements of drafts 7 and 8 against the 5 + 4 changes (not in input/).
- Ref. [1] (Anand et al.) and the self-dual sentence of line 58.
- Schumacher and Werner, quant-ph/0405174, which Raussendorf names as the earlier discussion of his T. It may hold the reflection or the period. It is not cited and not read.
- Table entries beyond N = 41 and C = 49, the counts 85/28/14 for N up to 128, and Theorem 9 beyond N = 10. These are in the suite (facts3y Y6) and were not recomputed by me.
- The model names in line 905 (Fable 5.2, the Opus class of the earlier audits), and whether the prediction times on the board are true.
- The other sections of the paper that the brief does not list (Sections 4 to 7 beyond their use in Theorem 8).
