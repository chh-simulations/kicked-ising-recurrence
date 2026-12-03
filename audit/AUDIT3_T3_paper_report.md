# Third audit of T3_paper.tex (draft 2): the 43 + 7 replacements

Auditor: independent, no prior context. Line numbers refer to `input/T3_paper.tex` (draft 2). "d1-n" means item n of `changes_d0_to_d1.txt`, and "d2-n" means item n of `changes_d1_to_d2.txt`. My scripts are in `work/`. I wrote them, and ran them, before I opened `suite/`:
- `a1_vk_dense.py`: dense circuit of Ref. [8] for C = 3, 4, 5.
- `a2_ring_orders.py`: exact order of M_C over F2[u]/(u^C-1) for C = 3 to 130. It is computed from a multiple 2^(w+3)(2^(2m)-1), with 2^(2m)-1 fully factored, and reduced prime by prime. It does not use the formula of Theorem 3.
- `a3_polys.py`: G_5, G_7, and the orders modulo Φ and Φ² for Theorem 7(a).
- `a4_replay.py`: applies the two change lists to d0 and d1 and compares the results with d1 and d2.

The PDF extracts are in `work/txt/`.

Summary: I found no mathematical error in the replacements. Two statements about the checks say more than was done. There are three minor inconsistencies, one thin step in a proof, and one point of form.

## 1. Errors

**E1. The abstract misdescribes the checks of the general statements (d1-3, line 45).**
> "the statements for general Clifford unitaries, and for a field reversed at an arbitrary site of the chain, were checked on smaller ranges."

This is false for Corollary 4, which is a statement about general Clifford unitaries. It was checked on one unitary, the circuit of Ref. [8], over the full range C = 3 to 130 (Sec. 9, line 656; facts3m). That is not a smaller range. Theorem 2 for general U was checked on three random pU_F per size for N = 2 to 40 (facts3n S5a), which is a sample. Only Corollary 2 (every site, N ≤ 40) fits "smaller ranges". The wording proposed by the second audit ("on samples") was more accurate than the one adopted.

Suggested wording: "...; the statements for general Clifford unitaries were checked on samples (Theorem 2 on random unitaries for N ≤ 40, Corollary 4 on the circuit of Ref. [8]), and those for a field reversed at an arbitrary site on chains of up to 40 qubits."

## 2. Unsupported statements

**U1. Section 9 credits a second implementation with figures it did not recompute (d1-36, line 661).**
> "Tables ... and the figures quoted in Secs. 1, 2 and 3: written from the stored results, with the orders P(N) and L(C) recomputed by a second implementation (facts3o)."

The second implementation recomputes P(N) only for N ≤ 41 (facts3o S1b) and L(C) only for C ≤ 49 (S2c). The figures of Secs. 1 and 3 that lie outside this range are only read from the stored results of facts3b (S2d, S2e, S2h), not recomputed by facts3o. These are:
- L(C) = 3C/2 at C = 64 and 128;
- "94 of the 128 sizes";
- the new number 108086391056891901 at C = 121 (d2-3).

The values are right: my own order computation (`a2_ring_orders.py`) gives 94 of 128, the first at C = 15 with 510, the maximum L(121) = 108086391056891901 = 3(2^55 - 1), and the second largest 27021597764222973. But the sentence claims more than was done. This is the residue of finding U4 of the second audit.

Suggested wording: "..., with the orders P(N) for N ≤ 41 and L(C) for C ≤ 49 recomputed by a second implementation (facts3o); the other figures come from facts3b and facts3m."

## 3. Inconsistencies

**I1. The columns of M_SDKI are named in the wrong order (d1-22, line 496).**
> "The vectors of these images, $(1\,|\,1)$ and $(u+u^{-1}\,|\,1+u+u^{-1})$, are the columns of $M_{\mathrm{SDKI}}$"

The images are listed as Z first, then X (line 495). In the convention of line 128 the first column is the image of X: by Ref. [3], Eq. (59) (SHG PDF, extract lines 1280-1283), $M_{\rm SDKI}=\begin{pmatrix}u+u^{-1}&1\\u^{-1}+1+u&1\end{pmatrix}$. So the two vectors are the second and the first column, in that order. Read in order, the sentence pairs them wrongly.

Suggested wording: "The vectors of these images, $(1\,|\,1)$ for $Z_s$ and $(u+u^{-1}\,|\,1+u+u^{-1})$ for $X_s$, are the second and the first column of $M_{\mathrm{SDKI}}$".

**I2. Letters reused next to the new or renamed symbols.**
- (a) d2-1, line 58: $\varphi$ is the totient. On line 447, $\varphi$ is a linear form. Also on line 58, $d$ is the dimension of the unitary, while eleven lines later (line 69) $d$ is the odd divisor in $o(d)$. And $K$ is a number field here and the nilpotent matrix on line 445. The meanings never meet in one argument, but line 69 follows closely on line 58.
  Suggested wording for line 58: "a unitary of dimension $D$ with entries in a number field $F$ ... only if the totient of $n$ divides $D!\,[F:\mathbb{Q}]$".
- (b) d1-30, line 621: the exponent was renamed to $\alpha$, but its partner letter stayed: "$N=2^{\alpha}b$, $b$ odd". This sits in the proof of Theorem 7(c), whose statement sets $b_1=b_N=0$, and $\mathsf b$ is the matrix of Eq. (eq:sdki). Suggested wording: "$N=2^{\alpha}\beta$, $\beta$ odd".

No other clash was found for the renamed symbols:
- `vec`: 13 occurrences, and no `v(` is left.
- $\theta_q$: 15.
- $M_{\rm gl}$: 8.
- $L_{\rm gl}$: 2.
- $\mathcal Y$: 8, all in Theorem 7(c, d), and visually distinct from $Y_{(j)}$.
- $\alpha$: used nowhere else.
- $j$ in the proof of Lemma 15: no other $j$ in that proof.

## 4. Gaps in proofs

**G1. Corollary 4 (d1-25, line 563) defers the reason to a proof that does not give it.**
> "Since $U$ commutes with the translation, so does the string $R$ of Lemma 7, as in the proof of Theorem 4."

The proof of Theorem 4 (line 553) states the same step with "hence" and no reason. The step is correct but the reason is not written anywhere.

Missing line, for either place: "since $U^{L}=\gamma R$ with $\gamma$ a number, $tRt^{-1}=\gamma^{-1}tU^{L}t^{-1}=R$ for the translation $t$."

## 5. Language

**L1. The introduction keeps the form that d1-9 removed from Theorem 1 (line 78).**
> "with $e=v+2$ if $3\mid q$, $e=v+1$ if $q>1$ and $3\nmid q$, and $e=v$ if $q=1$."

The clauses begin with a symbol. Theorem 1 (line 149) now reads "the exponent is $e=v+2$ if ..., is $e=v+1$ if ..., and is $e=v$ if ...", so the two statements of the same formula now differ in wording. Suggested wording: use the wording of line 149 here too.

I checked the other rules on all the new text and found nothing:
- no em-dash;
- none of the listed words, and no "does not move";
- no person's name in any section or paragraph heading;
- no new sentence that begins with a symbol;
- no self-praise.

## 6. What was checked and found right

**Completeness of the change lists.** Applying the 43 replacements to d0 gives d1 exactly, with every count as stated (15, 8, 2 and 8 places for d1-40 to 43). Applying the 7 replacements to d1 gives d2 exactly. Only the headers and the date differ. Nothing else was changed (`a4_replay.py`).

**Computed myself:**
- **d1-22 (G2).**
  - $(-X+Y-Z)^2=3$.
  - $\exp(\frac{i\pi}{3\sqrt3}(-X+Y-Z))=\frac12(1+i(-X+Y-Z))$.
  - The gate sends X→Z, Z→−Y and Y→−X.
  - Dense, C = 3, 4, 5:
    - the bond factor gives $X_s\mapsto -Z_{s-1}X_sZ_{s+1}$;
    - $U_fZ_sU_f^{-1}=-Y_s$;
    - $U_fX_sU_f^{-1}=-Y_{s-1}Z_sY_{s+1}$, so "±" is right with sign −;
    - the periods are 6, 6, 15 = L(3), L(4), L(5).
  - $\mathsf bM_C\mathsf b^{-1}$ equals Eq. (59) of Ref. [3].
  - Eq. (vk) agrees with Eq. (33) of both versions of Ref. [8]. Their Eq. (34) gives the same images without signs.
- **d1-18 (G3).** $\theta_5=x^2+x+1$ and $\theta_7=x^3+x^2+1$, so $G_5=l^4+l^3+l^2+l+1$ and $G_7=l^6+l^3+1=(l^9+1)/(l^3+1)$. The orders of l modulo them are 5 and 9.
- **d1-29 (G4).** For N = 2 to 59, the order of l modulo Φ is N+1 and modulo Φ² it is 2(N+1). The added line is true and closes the step.
- **d1-25 (G1).** Correct (see G1 above for the thin point).
- **d1-4 (E2).** Correct. The matrix is invertible, $U_F^P$ is a phase times a Pauli string, and $U_F^{2P}=\gamma^2R^2$ is a multiple of the identity. Lemma 7 (lem:residue) is the right reference; the PDF shows "(Lemma 7)".
- **d2-3.**
  - L(C) for C = 3 to 130 by exact orders, independent of Theorem 3. All 48 entries of Table 2 for C ≥ 3 agree.
  - The value exceeds 12C at 94 of 128 sizes, first at C = 15 with 510.
  - 3C/2 at powers of two.
  - The maximum is 108086391056891901 at C = 121.

**Read against the sources:**
- **d2-1 (Ref. [9]).** Supported and fair:
  - authors, including J. Davis (PDF p. 1);
  - "exact, state-independent recurrences" and "arithmetic framework" (abstract);
  - Theorem 2.2, with "finite extension of Q", "periodic with period n" and "ϕ(n) divides d![K:Q]" (p. 6);
  - the kicked top as the example (Sec. 3);
  - "Ising models [49] satisfy the above restrictions. Our method can hence be directly applied" (Sec. 3.2, p. 10).
  - The paper is earlier than Ref. [1], which calls it "our previous work [3]" (AVG p. 2).
- **d2-2 (Ref. [8], journal version).**
  - The main text says "one can prove that translation-invariant Clifford circuits have exact recurrences ... linear in system size trec = O(L) (see Appendix F)" (p. 10).
  - Theorem 1 of Appendix F: "Translation-invariant centered CQCAs U have linear-in-system-size recurrence times (at most trec = 12L), at least for system sizes L = 2^n".
  - The five quoted words "at least for system sizes" are exact in both versions.
  - Eq. (33), Appendix F and Theorem 1 carry the same numbers in both versions.
  - Lines 43, 64, 90-91, 282 and 566-567 agree with this.
- **d1-13, d1-10, d1-11 (Ref. [1]).** "well known model" (AVG extract line 395). Eq. (32) is J = h = b1 = bN = π/4 with g = (r/s)π, in the subsection "Exact recurrence in the Clifford regime". Eq. (33) gives Clifford ⇔ g ∈ (π/4)Z. That g+π gives the same operator up to $(-1)^N$ is correct.
- **d1-16 (Ref. [4]).** Theorem 3.1 is "proven in Ref. [17]" and Theorem 3.2's recursions are "(proven in [17])", where [17] is Sutner. Theorems 3.1 to 3.6 exist. Theorem 2.3 is the relationship "established by Guan and He [7]". Lines 286, 326 and 391 now agree (I4 of the second audit is done).
- **d1-14.** The images agree with line 481 and Ref. [2].

**Correct, and doing what the outcome file says:**
- d1-1 to 21, 23, 24, 26 to 28, and 30 to 43;
- d2-4 to 7.

**Suite (opened last).**
- 17 outputs, 395 check lines, no failure.
- facts3p S3/S4 and facts3q S1 to S3 exist and cover what lines 654, 656 and 664 attribute to them.
- facts3o S2h checks the C = 121 value on stored data only (see U1).

**Outcome file, item by item.**
- Done as stated: E1, E2, U1, U2, I1, I2, I3, I4, I5, G2, G3, G4, L1, L2, L3.
- The reasons for not adopting e, τ, H, c and s (I1) are sound. Each pair lives in different proofs, which I checked for e/e_j, τ/τ(m), H/H_q, c/c_k and s.
- The G2 remark on the other convention is rightly left out: with the convention of line 128 the matrix is $M_{\rm SDKI}$ itself.
- The VK fairness remark is answered by d2-2.
- **Where I disagree:**
  - U3: the adopted wording is less accurate than the one proposed (E1 above).
  - U4: done at line 211 but only partly at line 661 (U1 above).
  - G1: done, but the reason still rests on an unexplained "hence" (G1 above).
  - I6: superseded by d2-3, which removes the mark after the journal version was read. That is correct.

## 7. What was not checked

- The version of the paper in the class of the journal (not in the folder).
- The bibliographic data of Ref. [9]: "Quantum 10, 2074 (2026)". The PDF only says "Accepted in Quantum 2026-04-08", so volume and article number are not supported by the folder. This is covered by the open point at line 693.
- The parts of the text that no replacement touches, and the chain periods with signs. Both were audited in draft 0 and not redone.
- Layout of T3_paper.pdf. I checked only that it has 16 pages, has no "??", and contains the d2 text.
- The dated prediction files and the md5 sums.
