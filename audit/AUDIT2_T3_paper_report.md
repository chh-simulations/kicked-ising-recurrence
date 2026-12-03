# Second audit of T3_paper.tex (draft 0, 1 December 2026)

Auditor: independent, no prior context. Every computation below comes from my own scripts in `work/`. I wrote them before I opened `suite/`. The scripts are: `lib.py` (Pauli tableaux with exact phases, F2 matrices, the ring F2[u]/(u^C-1), polynomials over F2, integer factorisation), `formulas.py` (o(d) from the cyclotomic polynomials, and P, T_rec and L from the formulas of the draft), `vk.py` (the circuit of Ref. [8] from its Eq. (33)) and `dense_ref.py` (dense unitaries). Outputs: `s1_dense_out.txt` to `s7_o_small_out.txt`. The PDF text extracts are in `work/pdftext/`. Line numbers refer to `input/T3_paper.tex`. PDF pages are physical pages of the PDF files.

Summary: I found no mathematical error in Theorems 1 to 7, in the lemmas, or in the corollaries. Every value in the two tables, and every number quoted in the text, agrees with my own exact computation. The findings below concern statements about other papers, claims that the text does not establish, notation, missing lines in proofs, and form.

---

## 1. Errors

**E1. Attribution to Ref. [4] (Vadali and Turner) and through it to Refs. [5], [6] (line 283).**
> "The characteristic polynomial of the path over $\F$ with its factorisation, and the rule that gives the order of a matrix over $\F$ from its Jordan blocks, are in Ref.~\cite{VT}, which credits them to Refs.~\cite{Sutner} and \cite{GuanHe}."

The factorisation is not credited to Refs. [5], [6] in Ref. [4]. Evidence from VT_2502.10898v2.pdf:
- p. 5: Theorem 3.1 (one Jordan block per eigenvalue) is "proven in Ref. [17]" (Sutner), and the identities of Theorem 3.2 are "proven in [17]".
- p. 5: the identification with Chebyshev polynomials is credited to [3] (Barua and Ramakrishnan).
- pp. 5 and 6: the factorisation itself, Lemma 3.1, Theorems 3.3, 3.4 and 3.6, is proved in Ref. [4] itself.
- p. 2 and p. 5: the cycle-length rule (Theorem 2.3) is tied to Guan and He [7].

Line 323 of the draft already has the accurate version ("credited there in part to Ref. [Sutner]"), so the two passages disagree (see I4).
Suggested wording: "The characteristic polynomial of the path over $\F$ and its factorisation are in Ref. [4] (Theorems 3.1 to 3.6 there), which takes the identities of its Theorem 3.2 and the cyclicity of its Theorem 3.1 from Ref. [5]. The rule that gives the order of a matrix over $\F$ from its Jordan blocks is its Theorem 2.3, which it relates to Ref. [6]."

**E2. False sentence in the introduction (line 52).**
> "A linear map on a finite space has a finite order, so some power of $U_F$ is a multiple of the identity."

A non-invertible linear map has no order. The inference also omits the signs: a finite order of the matrix gives only a Pauli string, not a multiple of the identity (Lemma 7 is needed).
Suggested wording: "The matrix of one step is invertible and so has a finite order $P$; by Lemma 7, $U_F^{2P}$ is then a multiple of the identity. The least power of $U_F$ that is a multiple of the identity is the recurrence period $\Trec$."

## 2. Unsupported statements

**U1. "Closed form" (line 62; the same claim is implied in the abstract, line 38).**
> "This paper gives the periods in closed form, with the signs, and proves them."

The text itself says that no closed expression for o(d) is known (lines 101 and 656), and every period runs through the o(d). The formulas reduce the period to the o(d). They do not give it in closed form.
Suggested wording: "This paper reduces the periods, with the signs, to the numbers o(d) defined below, and proves the reduction."

**U2. "Introduces" (line 260).**
> "Reference~\cite{AVG} introduces the family \eqref{eq:model} with $g$ a multiple of $\pi/4$"

AVG_2610.17137v1.pdf, p. 6: "we will apply our method to well known model, kicked Ising 1D chain [52-54]". Its family, Eq. (32) on p. 7, has $g=(r/s)\pi$, and the Clifford members are those with $g\in(\pi/4)\mathbb Z$ by its Eq. (33).
Suggested wording: "Reference [1] studies the model (1) on the family with $g$ a rational multiple of $\pi$ (its Eq. (32)), whose Clifford members are those with $g$ a multiple of $\pi/4$ (its Eq. (33))".

**U3. Range claimed for the checks (abstract, line 44).**
> "The theorems were checked by exact computation on chains of up to $128$ qubits and rings of up to $130$ sites."

Two parts of the statements are not covered by this range. Theorem 2 is stated for every Clifford U with matrix M, but it was checked for U_F up to N = 128 and for pU_F only up to N = 40, with three random p per size (facts3n S5). Corollary 4 is stated for a class of unitaries, but it was checked for one circuit. Corollary 2 was checked at every site only for N ≤ 40.
Suggested wording: "The statements were checked by exact computation for the models of the paper on chains of up to 128 qubits and rings of up to 130 sites; the forms for general Clifford unitaries were checked on samples (Sec. 9)."

**U4. Recomputation of the tables (line 207).**
> "the entries were recomputed by a second implementation"

The second implementation, facts3o, recomputes P(N) for N ≤ 41 (S1b) and L(C) for C ≤ 49 (S2c). It does not recompute T_rec with signs. S1c only checks that the stored T_rec equals 2P exactly when 3 | N+1. The values themselves are right: my own tableaux with signs give all 40 chain entries and all 48 ring entries.
Suggested wording: "...the orders P(N) and L(C) were recomputed by a second implementation."

## 3. Inconsistencies

**I1. The letter v, and several other letters, with two meanings.**
- v: line 133 uses v as the 2-adic exponent ($N+1=2^vq$). Lines 124, 429, 458, 567 and 618 use $v(p)$ for the vector of a Pauli string. Both meanings occur in the proof of Theorem 2 (line 458) and in Lemma 10 ($P=2^{v+2}t$, line 439) next to Lemma 9 ($v(p)$, line 429).
- Minor cases of the same kind:
  - e is the exponent of Theorem 1 and also the unit vector $e_j$ (lines 310, 321).
  - τ is $l+1+l^{-1}$ (line 370) and also τ(m) (lines 271, 658).
  - H is the Hamiltonian and also $H_q$ (line 366).
  - c is the odd part of C and also $c_k$ (line 610).
  - s is a site, the exponent in $n=2^sn'$ (line 381), and an element of k (line 562).

**I2. The letter a in two meanings within one sentence (line 607).**
> "With $N=2^ab$, $b$ odd, the factor $l+1$ has multiplicity $2^{a+1}$ ... the sum over a period is $a\mapsto\langle a,\mathsf q_1\rangle\mathsf q_1$"

Elsewhere a is also a root of $g_q$ (Lemma 5), a residue modulo 3 (line 568), and $\mathsf a$ is the matrix of Corollary 4. Suggested fix: write $N=2^{a'}b'$, or write the form as $p\mapsto\langle p,\mathsf q_1\rangle\mathsf q_1$.

**I3. The letter k in two meanings within one proof (Lemma 15, lines 559 to 563).**
In this proof k is the residue field ("where $k$ has four elements", "$s\in k$") and also the summation exponent ("$k\mapsto L-k$ permutes the exponents"). Suggested fix: write "$j\mapsto L-j$".

**I4. Two accounts of what Ref. [4] credits.**
Line 283 (see E1) and line 323 give different accounts of what Ref. [4] credits to Refs. [5] and [6].

**I5. Finding F3 of the first audit is still open but not marked.**
The outcome of F3 reads "NOT ADOPTED ... to be reconsidered for the paper". The draft neither changes these symbols nor marks them as open:
- g, the field, beside $g_q$ (lines 331 to 345);
- $M_g$, the glider matrix, defined at $g=0$ (line 610);
- Π beside $\pi_n$ (line 608).

The clash between $G_q$ and Theorem G has gone with the renumbering. A bold open point is needed, or the change.

**I6. The open point on Ref. [8] covers only one paragraph.**
The bold open point "rests on version 1 of the arXiv paper" (line 280) covers only the paragraph of Section 3. The same statements about Ref. [8] stand unmarked in the abstract (line 42), in the introduction (lines 60, 86, 87) and after Corollary 4 (line 553).

## 4. Gaps in proofs

**G1. Corollary 4 (line 549).** The proof states that $\mathsf r$ is invariant under translation without giving the reason. Missing line: "Since $U$ commutes with the translation $t$, so does $U^{L(C)}=\gamma R$; hence $tRt^{-1}=R$ and $\mathsf r$ is invariant under translation."

**G2. The matrix of the circuit of Ref. [8] (lines 482 and 552).**
> "It is the matrix of the circuit of Ref.~\cite{VK}, Eq.~(33)."

The statement is asserted, not derived. It is the hypothesis on which the whole application of Corollary 4 rests.

Missing lines: "The one-site gate of Eq. (33) of Ref. [8] equals $(1+i(-X+Y-Z))/2$ and sends $X\mapsto Z$, $Z\mapsto -Y$. The factor $e^{i\frac{\pi}{4}\sum_s Z_sZ_{s+1}}$ fixes $Z_s$ and sends $X_s$ to $\pm Z_{s-1}X_sZ_{s+1}$. Hence the matrix of $p\mapsto U_fpU_f^{-1}$ is $\begin{pmatrix}u+u^{-1}&1\\1+u+u^{-1}&1\end{pmatrix}=M_{\mathrm{SDKI}}$, and $U_f$ commutes with the translation."

My computation confirms this matrix in the convention of line 123 (`vk.py`, `s1_dense_out.txt`). One more sentence would be useful. The suite says the matrix holds "for one of the two conjugations" (facts3m S1a). With the other convention the matrix is $M_{\mathrm{SDKI}}^{-1}$, which is conjugate to $M_C$ as well: $M_C^{-1}$ is $M_C$ conjugated by the swap matrix. So the corollary holds in either convention.

**G3. Corollary 1 (line 403).** The values $o(5)=5$ and $o(7)=9$ rest on a computation that is not shown. A one-line proof exists: the roots λ for d = 5 are the roots of $l^4+l^3+l^2+l+1$, and for d = 7 they are the roots of $l^6+l^3+1=(l^9+1)/(l^3+1)$. My computation confirms both polynomials (`s7_o_small_out.txt`), as well as $o(9)$, whose polynomial is $(l^7+1)/(l+1)$.

**G4. Theorem 7(a) (line 598).** The step from "the order of l modulo Φ is N+1, and $\Phi^2\nmid l^{N+1}+1$" to "the order of $M_0$ is $2(N+1)$" needs one line: "the order of $\Phi^2$ is a multiple of the order of Φ and divides twice it."

## 5. Language

**L1. Clauses that begin with a symbol after a colon or semicolon.** Finding F1 of the first audit fixed five such places. These remain:
- line 145: "; $e=v+1$ if ...; and $e=v$ ..." (statement of Theorem 1);
- line 507: "is: $3\cdot2^{\max(w-1,0)}$ if $d=1$; $2^{w+1}$ if $d=3$" (Lemma 14);
- line 539: "translation: $x$ and $z$ are $0$ or ...";
- line 640: "; $s=1,2,3$ for $N=2$ to $128$".

**L2. A clause that is false on its own (abstract, line 38).**
> "The period is the order $P(N)$ of a $2N\times2N$ matrix ...; the signs of the Pauli strings double it exactly when $3$ divides $N+1$."

Read aloud, the first clause states something false when 3 | N+1. Suggested wording: "The period is the order $P(N)$ of a $2N\times2N$ matrix over the field of two elements, doubled by the signs of the Pauli strings exactly when $3$ divides $N+1$; $P(N)$ is obtained from ..."

**L3. A sentence that begins with a label (line 460).** "(iii) is Lemma~\ref{lem:sign}." Suggested wording: "Part (iii) is Lemma 11."

I also checked the other rules of the author. The draft has no em-dashes and none of the listed words. No section or paragraph heading names a person. I found no self-praise.

## 6. What was checked and found right

**Computations of my own.** All are exact: tableaux with signs, F2 matrices, and $R_C$. The dense reference was computed with numpy and scipy.

- **Dense versus tableau.** The images of all generators, with their signs, agree in 66 cases. They cover:
  - the chain for N = 2 to 6 at g = π/4, 0, π/2, 3π/4 and with no field, with g reversed at every site, and with $b_1$ reversed;
  - the ring for C = 3 to 6, with and without field, and with one reversed field;
  - the circuit of Ref. [8] for C = 3 to 6.
- **Dense periods.**
  - Chain, N = 2 to 8: 8, 12, 10, 48, 18, 24, 56.
  - g = 0 and g = π/2, N = 2 to 7: 2(N+1).
  - No field, N = 2 to 7: 4N.
  - Ring, C = 3 to 8: 6, 6, 15, 12, 9, 12. The circuit of Ref. [8] gives the same values.
  - Ring without field, C = 3 to 8: 12, 4, 20, 6, 28, 8.
  - N = 4: $U_F^{10}=i$, and the characteristic polynomial equals Eq. (24) of Ref. [1].
- **Theorems 1 and 2, N = 2 to 128.**
  - The formula value P is the exact order of M: $M^P=1$ and $M^{P/p}\ne1$ for every prime p of P.
  - With signs, $U_F^P$ is a phase exactly when 3 ∤ N+1, and a phase times Q exactly when 3 | N+1.
  - T_rec equals the formula at every N. (`s2_chain_out.txt`)
- **Theorems 3 to 6 and Corollary 4, C = 3 to 130.**
  - The formula value L is the exact order of $M_C$.
  - $U_C^L$ is a phase (Theorem 4).
  - With one reversed field the period is 2L exactly when 3 | C (Theorem 5).
  - No $M_C^{L/p}$ is a shift $u^r$, r = 0 included, which proves Theorem 6 without the reduction of its proof.
  - The circuit of Ref. [8]: $U_f^L$ is a phase and $U_f^{L/p}$ is not, so its period is L(C) at every C = 3 to 130. At C = 4, 8, ..., 128 the period is 3C/2.
  - Counted by direct iteration of $M_C$ up to 12C steps, the period exceeds 12C at exactly 94 of the 128 sizes, the first being C = 15 with L = 510. (`s3_ring_out.txt`)
  - C = 2: L(2) = 3 is the exact order (`s4_tables`).
- **Theorem 7.**
  - (a) and (b): N = 2 to 128.
  - (c): N = 2 to 128, including $U^{2N}\propto Y_1\cdots Y_N$.
  - (d): C = 3 to 130. (`s5_other_out.txt`)
- **Corollary 2.** Every site s, and $b_1$ reversed, for N = 2 to 40.
- **Corollary 1.** Every N ≤ 128 of the four families.
- **Corollary 3.** N = 2 to 64.
- **Lemmas, the remark and Theorem 2 for general U.** (`s6_lemmas_out.txt`)
  - Lemmas 8 and 10, N = 2 to 60: S = 0, or $S=\mathsf q\,\mathsf q^{\mathsf T}J$.
  - Lemma 15, C = 3 to 60.
  - Lemma 4 (cyclicity), N = 2 to 40.
  - Remark 1, d = 5 to 129.
  - Theorem 2 for pU_F with random p, N = 2 to 30, where both values of ε occur.
- **o(d).** I computed o(d) independently from $\Phi_d$ over F2, with the symmetric reduction and the order of the resulting polynomial. The values for d = 5, 7, 9 (5, 9, 7) agree with line 65.
- **Tables.** All 88 entries agree, and so do the 14 daggers (`s4_tables_out.txt`).
- **Numbers quoted in the text.** All agree: $T_{\rm rec}(39)=240$, $T_{\rm rec}(40)=2097150$, $L(47)=25165821$, $L(48)=96$, the nine values of Ref. [1], the 24 values of Ref. [2], "one eighth", 94/128/15/510, 3(N+1), 8(N+1), 6(N+1) and 18(N+1)/7.

**Proofs read step by step and found correct.**
- Lemmas 1 to 16, including:
  - the elementary conjugations and the signs in the proof of Lemma 1;
  - the count $n_Q=4\kappa$ and the product of the $Z_I$ in Lemma 11;
  - the Lucas argument in Lemma 10;
  - the self-adjointness in Lemma 15.
- Theorem 6: the cases r = 0, c > 1 and c = 1. I recomputed $\lambda^{L/2}=1+u^{C/4}+u^{-C/4}$ by hand.
- Theorem 7(d): the coefficients $c_k$, the multiplicities in σ (recomputed numerically), and the sign argument.
- Corollary 4, line by line. The hypotheses hold for the circuit of Ref. [8]: it commutes with the translation, and its matrix is $\mathsf bM_C\mathsf b^{-1}$ with $\mathsf b$ constant and invertible. This is confirmed by my tableau, and $M_{\rm SDKI}$ agrees with Eq. (59) of Ref. [3], PDF p. 18.

**Outcomes of the first audit, item by item** (does the draft now do what the outcome says?):

| Finding | Status |
|---|---|
| E1 | done (r, γ, ρ); new letter clashes, see I1 to I3 |
| E2 | done (line 397) |
| E3 | done; supported by RCB p. 11 (S5, S6, "monodromy under OBC (PBC) is 2N (N)", "with a minus sign") |
| E4 | done (line 169) |
| G1 | proof added and correct; the values are not shown (G3) |
| G2 | done |
| G3 | done |
| G4 | done |
| G5 | done |
| G6 | done and correct |
| G7 | done |
| G8 | done; I rederived the rule for D |
| G9 | done |
| G10 | done |
| S1 | done in Sec. 9; see U3 for the new abstract |
| S2 to S7 | done; the outputs say what Sec. 9 says |
| S8 | done (lines 285, 649; SHG v3 in the bibliography) |
| S9 | done |
| S10 | done (line 645) |
| F1 | done in the five places named; four others remain (L1) |
| F2 | done for the listed letters |
| F3 | not adopted and not marked (I5) |
| F4 | done |
| F5 | done |

Change items 1 to 3 concern the header and abstract of the note, which the draft does not carry. Items 4 to 49 are all present in the draft, and their text is correct except as noted above.

**Statements about the six papers that I verified as supported and fair.**
- Ref. [1] (AVG): the model, Eqs. (21) to (23), p. 6; the nine values in the caption of Fig. 2, p. 7; non-monotonicity; no formula; the definition of the recurrence period, Eq. (34); Example 9 with Eq. (24) and $U_F^{10}=iI$.
- Ref. [2] (SNBER): $T_f$, Eq. (20); Table 1, p. 17, all 24 values; Appendix D, p. 17, with "difficult problem" and the result $L=N$ or $3N/2$ according to β; "wildly fluctuating" (p. 11); the glider periods N and 2N (p. 10); phases left out ("up to phase factors").
- Ref. [3] (SHG): the definition of τ(m) with a shift; $M_{\rm SDKI}$ credited to its Ref. [4] = VK (Eq. (59)); $\tau(m)\le3m/2$ citing [70] = SNBER (p. 11); the "curious trend" for the dense class (p. 5).
- Ref. [8] (VK): Eqs. (33) and (34) (p. 11); "trec = O(L)" (p. 10); Theorem 1 of App. F, for centred CQCA, 12L, L = 2^n (pp. 15 to 16).
- Ref. [7] (RCB): $H_1^{zz}$ with b = −π/4 is model 7(c) after $\exp(-i\frac\pi4 Z)$ on each site; the monodromy statements (supplement p. 11).

A remark on fairness, not a finding: Ref. [8] states $t_{rec}=O(L)$ for translation-invariant Clifford circuits in its main text (p. 10) without restricting to powers of two. Corollary 4 shows this fails for its own circuit, for example L(83) = 6597069766653. The draft quotes the sentence (line 277) and is accurate. It could say plainly that only the appendix restricts to powers of two.

**Refs. [5] (Sutner) and [6] (Guan and He).** Neither is available. No proof depends on them: Lemmas 2, 3 and 6 are proved in full. What depends on them is attribution only, at lines 283 to 285 (marked open), 323, 384 and 649. Their bibliographic data agree with the reference list of Ref. [4].

**Suite (opened last).**
- The fifteen outputs contain 358 PASS lines and no failure.
- Every item of the list of checks in Sec. 9 has a matching labelled check with the range stated: Lemma 1 (facts3g S3, facts3n S1b), Lemma 12, Lemmas 2 and 3 (facts3c S4, facts3j S1), Theorem 1 (paths A and B of facts3_t3_pred, and facts3d), Theorem 2 (S4, S5, facts3n S5), Corollaries 1 to 4, Theorems 3 to 7, Remark 1, the rule of Sec. 8 (facts3j S0c), Example 9 (facts3g S1), and the quotations (facts3f, facts3i, facts3l).
- Two points are claimed in Sec. 9 but not fully covered:
  - the chain values in the tables were not recomputed with signs by the second implementation (U4);
  - "three paths" for Theorem 1 holds for every N only with paths A and B plus the polynomial path of facts3d. The brute force covers only 77 sizes. This matches the text, but a reader may expect all three paths at every N.

## 7. What was not checked

- Version 1 of the note and the patch: I did not apply the 49 changes myself. I compared the changed passages of the listing with the draft by reading.
- The dated prediction files: I did not check their dates or md5s.
- The PDF compilation T3_paper.pdf: I checked only its page count (15) and that the text dump has no unresolved references. I did not check the layout.
- Lemma 14 over each irreducible factor separately: I checked it only through the exact global orders for C ≤ 130.
- Theorem 2 for general U beyond pU_F (N ≤ 30), and Corollary 4 for circuits other than that of Ref. [8].
- The journal version of Ref. [8], and the original papers of Refs. [5] and [6].
- Exact symbolic arithmetic for the N = 4 characteristic polynomial: I compared it numerically with numpy only. The suite does it exactly (facts3g S1c).
