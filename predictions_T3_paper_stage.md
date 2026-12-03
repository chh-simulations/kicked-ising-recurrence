# Predictions of the paper stage of T3: extract of the dated record

Quantum-emergence session, topic T3. Made by make_predictions_extract.py on 1 December 2026, after the runs.
Each block below is a run of consecutive lines copied verbatim from the dated record of the paper stage
(the board of that stage). The line in bold above a block is the heading of its section in the record; it
carries the time at which the section was written, which was before the script or the part of the script
that it names existed or was first run. Nothing in a block was written or changed afterwards. The gate
facts3y_audit4_gates.py (part Y4) compares every block with the record.

The outcome of each prediction is in the output of the script that the block names (the lines that carry
the tag of the prediction) and in the record. The predictions of the earlier stage are in the files
predictions_T3_2026-11-30.md and predictions_T3_entry2.md to predictions_T3_entry4.md.

## A. Predictions

#### Block 1. Entry 4

**4. Plan and predictions (written at 19:03, before the gate script facts3r exists)**

Predictions for facts3r, each a statement about all sizes of the stored tables (N = 2 to 128, C = 3 to 130):

- P1. per+(P_N), computed as the least n > 0 with pi_n(S+) = 0 and pi_{n+1}(S+) = 1, equals the stored P(N) at every N.
- P2. wper+(P_N), computed as the least n > 0 with pi_n(S+) = 0, equals formula (6) as printed at every N with N + 1 not a power of two, and is half the printed value at the six sizes N + 1 = 4, 8, 16, 32, 64, 128.
- P3. per+ = wper+ if 3 divides N + 1 and per+ = 2 wper+ otherwise, at every N.
- P4. The stored T_rec(N) equals 2 wper+(P_N) at every N.
- P5. per+(C_m) computed in the same way equals the stored L(m) at every m.
- P6. wper+(C_m) equals formula (7) as printed at every m that is not a power of two, and is half the printed value at the six sizes m = 4, 8, 16, 32, 64, 128.
- P7. per+(C_m) = 2 wper+(C_m) exactly when m is 2 or 4 modulo 6, at every m.
- P8. D of Sutner, computed without factorisation as the least n with rho'(1 + x) dividing pi_n, where rho' is the square root of pi_p freed of the factor 1 + x, equals P(p - 1) / 2^{1 + [3 | p]} for odd p from 5 to 129, that is the least common multiple of the o(d) over the divisors d > 3 of p.
- P9. The order of the matrix [[u + 1/u, 1], [1, 0]] on the ring (rule sigma) is m for m even and 2m for m odd, for m from 3 to 130; the stored statement of Theorem 7(d) is 4C for C odd, which is the period with signs. To be compared, not assumed.

#### Block 2. Entry 5

**5. Predictions for facts3s (written at 19:41, before the script exists)**

- P1. For every odd d from 5 to 129 the least common multiple of the partners of d, computed from the roots of unity, is the order of l modulo the polynomial with the roots lambda, and for odd p the least common multiple of these over the divisors d > 3 of p is the number D(p) of facts3r.
- P2. The suborder of 2 is the same for d and for each of its partners, for odd d up to 257.
- P3. For r = 1 to 8 the set of odd n with suborder r is the vertex set of the level set V_r as the text layer of Figure 1 gives it: {1, 3}, {5}, {7, 9}, {15, 17}, {11, 31, 33}, {13, 21, 63, 65}, {43, 127, 129}, {51, 85, 255, 257}; and the labels of the computed edges, as a multiset, are the labels in the text layer.
- P4. The labels at each vertex n of these level sets add up to phi(n).
- P5. The matrix [[u + 1/u, 1 + u + 1/u], [1, 1]] equals c M_C c^{-1} over the ring at every C from 3 to 130, and its order is the stored L(C).

#### Block 3. Entry 6

**3. Plan and predictions (written at 20:05, before the script facts3t exists)**

- Q1. Each place that the review names as a typo of notation has the right symbol in the source of draft 5, and the text of the PDF of draft 5 as pdftotext gives it has "672" followed by a dagger at N = 35 and does not have "6721".
- Q2. T_rec(35) = 672 and P(35) = 336, by the stored table, by the formula of Theorem 1 with v = 2, q = 9, e = 4, and by iteration of the recurrence.
- Q3. L(2^w c) = 2^w L(c) for every odd c >= 3 and every w with 2^w c <= 130, and L(2^w) = 3 2^{w-1} for w = 1 to 7.
- Q4. On the ring the fixed space of M_C has dimension 2 if 3 divides C and 0 otherwise, for C = 3 to 130.
- Q5. In the PDF of Hunziker, Machiavelo and Park the word "period" does not occur, and the words Clifford, Pauli, quantum do not occur.

#### Block 4. Entry 6

**3a. Further predictions (written at 20:17 by the clock of the script, before part T7 of facts3t and the script scan_T3_d6 exist)**

Reason: draft 6 takes two things from the review that sections 2 and 3 do not yet gate: a sentence on the mechanism of the doubling (fixed strings and translation), and the ratio L(C)/C at the odd part 121.

- Q6. For every C from 3 to 130 the only vector of the form (0 or Omega | 0 or Omega) that M_C fixes is zero. For 3 | C the fixed space of the explicit 2C x 2C matrix consists of zero and the three vectors (x | x), x the indicator of the sites not congruent to a modulo 3 (a = 0, 1, 2); the translation by one site permutes the three cyclically, so none is invariant.
- Q7. L(121) = 3 (2^55 - 1) = 108086391056891901, and L(121)/121 lies between 8.9e14 and 9.0e14.
- Q8. Every numbered lemma, theorem, corollary and remark of draft 6 other than Lemmas 6, 7, 9, 13 and 16 is named in the list of checks of the supplement.

#### Block 5. Entry 6

**8. Predictions for facts3u, the gate of the reference list (written at 20:46 by the clock of the script, before its first run)**

- U-P1. For each of the seventeen files (sixteen entries; Ref. [8] has two files) every surname and the title of the entry are on the first page of the file.
- U-P2. The identifier of each entry is in its own file: the arXiv stamp with the version of the entry, or journal, volume, first page and year for Refs. [5], [8] (journal version), [14], [15], [17].
- U-P3. The journal data of Refs. [2], [3], [9], [10], [11], [12], which their arXiv files may not print, and those of Ref. [6], which has no file, are cited in the same form by at least one other of the files. Where this fails the entry is confirmed on the web, and the board says so.
- U-P4. One entry of the source will fail: Ref. [2] has "H. P. Nautrup" where Ref. [16] has "H. Poulsen Nautrup" for the same author. (Seen while preparing the gate; to be corrected in draft 7.)

#### Block 6. Entry 6

**10. The phase at the recurrence: exploration while the agent runs (written at 21:02 by the clock of the script). INTERIM**

4. CONJECTURE (evidence: item 1; falsifier: any size): on the chain c = -1 if 6 divides N and c = 1 otherwise, that is gamma(N) = (-1)^[6 | N] omega^((3N+1) T_rec(N)). The value at N = 18 was computed before this conjecture was written down here, so it is not a dated prediction; the following are.
5. PREDICTIONS, written before the runs: k(20) = 0 (T = 4680), k(22) = 2 (T = 4094), k(23) = 0 (T = 192), k(24) = 6 (T = 2050). The runs for 22 and 24 take about half an hour and an hour; they may not finish in this session.

#### Block 7. Entry 6

**11. The phase: a derivation, and predictions for its gate facts3w (written at 21:05 by the clock of the script, before facts3w exists)**

Status of this section: INFERENCE until the gate has run. The dense run for N = 18, 19, 21 gave k = 2, 0, 0 (section 10.1 has them).

1. Lemma (argued, to be gated). Let V be a unitary matrix with entries in Q(i) and V^T = c for an integer T >= 1. Then c is a fourth root of unity, V has finite order dividing 4T, and for n prime to 4T the automorphism zeta -> zeta^n of the field of the 4T-th roots of unity sends tr V to tr V^n. With n = T + 1 for even T: c tr V = tr V if 4 | T, and c tr V = conj(tr V) if T = 2 mod 4. So, if tr V is not zero: c = 1 when 4 | T, and c = conj(tr V)/tr V when T = 2 mod 4. For odd T, n = T + 2 gives c tr(V^2) = tr V if T = 3 mod 4 and c tr(V^2) = conj(tr V) if T = 1 mod 4.
2. Chain. V = omega^(-(3N+1)) U_F has entries in Z[i, 1/2]. Its trace is ((1-i)/2)^N times a sum over z in (+1,-1)^N that a 2 x 2 transfer matrix computes; the normalised transfer matrix has trace -1 and determinant 1, so its cube is 1 and tr V depends on N modulo 3.
3. Ring. V = omega^(-3C) U_C; tr V = tr of the C-th power of the same normalised transfer matrix, that is 2 if 3 | C and -1 otherwise.

Predictions:
- PW1. For N = 2 to 128: (tr V)^2 = -1 if N = 0 mod 3; (tr V)^2 = 1 if N = 1 mod 3; |tr V|^2 = 2 if N = 2 mod 3.
- PW2. For N = 2 to 128, by the stored table: 4 | T_rec if N is odd; 8 | T_rec if 3 | N+1; T_rec = 2 mod 4 if N is even and 3 does not divide N+1.
- PW3. Hence, by the lemma, U_F^T_rec = (-1)^[6 | N] omega^((3N+1) T_rec) for N = 2 to 128; it is 1 if N is odd or 3 | N+1, and i or -i otherwise. It agrees with the nineteen dense values of section 10.1, and the four dated predictions of section 10.5 stand.
- PW4. Ring, C = 3 to 130: tr V = 2 if 3 | C and -1 otherwise; for odd C not divisible by 3 (where L(C) is odd) tr(V^2) = -1 if L = 3 mod 4, and tr(V^2) = -1 as well if L = 1 mod 4 (the trace being real); hence c = 1 at every C and U_C^L = omega^(3 C L(C)). It agrees with the fourteen dense values of section 10.2.
- PW5. On dense matrices, N = 2 to 8 and C = 3 to 8: the entries of 2^N V are Gaussian integers; tr V equals the transfer-matrix value; c tr V = tr V^(T+1) for even T.

#### Block 8. Entry 6

**16. The matters of credit read at the sources, and predictions for facts3x, parts X1 to X6 (written at 21:39 by the clock of the script, before its first run)**

Predictions:
- PX1. The 28 numbers are the stored L(3) to L(30).
- PX2. For N = 2 to 64: the matrix of T is that of the chain with g = 0 after the exchange of x and z; T^(N+1) is the mirror with all signs +; no power of T below N + 1 is the mirror or the identity on the bits; the (N+1)-th power of the chain with g = 0 and b = pi/4 is the mirror on the bits, with all signs + (the agent says so); for g = pi/2 signs appear at odd N (the agent says so).
- PX3. U_F = omega^(-(2N+1)) (HS on every site)(CZ on every bond) on dense matrices, N = 2 to 7. (Derived by hand before the run: exp(-i pi/4 ZZ) = omega^(-1) CZ (S x S), exp(-i pi/4 Z) = omega^(-1) S, exp(-i pi/4 Y) = HZ, and every site collects S^3.)
- PX4. T_rec(63) = 192, T_rec(127) = 384, and T_rec(100) has 16 digits, the first three 225.
- PX5. The file of the agent has 54 sizes up to 64; its periods are the stored ones and its phases are those of Theorem 8.
- PX6. The two phrases of Theorem 3.1 are in the text layer.

#### Block 9. Entry 6

**17. Result of facts3x, parts X1 to X6, and predictions for part X7 (written at 21:41 by the clock of the script, before X7 exists)**

Predictions for X7:
- PX7a. The order of M' is L(2N) for N = 2 to 65.
- PX7b. For N = 2 to 40 the N vectors (1+u) s^k, k = 0 to N-1, are invariant under the reflection and linearly independent.
- PX7c. The fixed space of M' has dimension 1 if 3 | N and 0 otherwise, N = 2 to 65, and for 3 | N it is spanned by q'.
- PX7d. With the signs (tableau), N = 2 to 64: the L(2N)-th power is the identity exactly when 3 does not divide N; for 3 | N it is the conjugation by Q', and the period is 2 L(2N). U' Q' U'^(-1) = +Q' for 3 | N.
- PX7e. The sum over a period is zero for 3 not dividing N and a |-> <a,q'> q' for 3 | N (N = 2 to 30).
- PX7f. tr of the step, normalised as in section 11, has modulus squared 2 for 3 | N and 1 otherwise (transfer matrix, N = 2 to 128).

#### Block 10. Entry 6

**21. The report of the fourth audit arrived at 22:03; first reading, plan, and predictions for the gate facts3y (written at 22:08 by the clock of the script, before facts3y exists)**

5. PREDICTIONS for facts3y, written before the script exists.
   - PY1 (E1, G2). On the ring of 2N sites with the reflection j -> 2N+1-j, for N = 2 to 40: no site is fixed; the neighbours of the site 1 are 2 and 2N, and 2N is the image of 1; the neighbours of N are N-1 and N+1, and N+1 is the image of N. For every vector x invariant under the reflection, the entries of (1 + u + 1/u) x at the sites 1 to N are B' applied to the entries of x at these sites, B' = A + diag(0, 1, ..., 1, 0). Multiplication by 1 + u + 1/u commutes with the reflection and multiplication by u does not. The ring matrix maps invariant pairs to invariant pairs and its restriction is M'.
   - PY2 (U1). Let D(N) be the set of the divisors n of 2(N+1) with n < 2(N+1) that do not divide N+1. D(2) = (2). For N = 2 to 64, D(N) is empty exactly when N+1 is a power of two, that is at N = 3, 7, 15, 31, 63. With Raussendorf's T = (CZ on every bond)(H on every site) as a tableau with signs: T^(N+1) sends X_j to X_(N+1-j) and Z_j to Z_(N+1-j) with the sign +, for N = 2 to 64; and for no n in D(N) is T^n a multiple of the identity. So the period 2(N+1) is true, and it follows from his Eq. (3) alone only when N+1 is a power of two.
   - PY3 (U2). In this board the headings of sections 10, 11, 12, 13 and 15 of Entry 6 carry the times 21:02, 21:05, 21:09, 21:13 and 21:31, each heading once. The report of the second agent has, each once, the lines "gamma = (3 | N+1) (-i)^{T_rec/2}" and "T = 2 L(2N) if 3 | N, L(2N) otherwise". Draft 6, which that agent was given, has once the sentence "We have not determined $\gamma$ as a function of $N$" and has neither the label thm:phase nor thm:free.
   - PY4 (U3). Every tag of a prediction that the outputs of facts3t, facts3w and facts3x print (Q2 to Q7, PW1 to PW5, PX7a to PX7f) stands in this board. After the extract is made: every block of predictions_T3_paper_stage.md stands verbatim in this board, and the extract has every one of these tags.
   - PY5 (G3, and a third route to Theorems 9 and 10). In exact integer arithmetic, with W = 2^g V built as the product of the matrices (1 - i) - (1 + i) P of the g gates of one step (Gaussian integers as pairs of Python integers): for the chain, N = 2 to 6, W^T = c 2^(g T) with T = T_rec(N), g = 3N + 1 and c = 1, 1, 1, 1, -1; and tr W = 2^g times (-1 + i, -i, 1, -1 + i, -i). For the ring, C = 3 to 7, W^L = 2^(3 C L) with L = L(C) = 6, 6, 15, 12, 9, that is c = 1, the two odd values of L included; and tr W = 2^(3C) times (2, -1, -1, 2, -1).
   - PY6 (the auditor's numbers against the stored results of this project). The sizes N <= 128 where the formula of Theorem 9 gives -i are the fourteen sizes of the report: 16, 24, 40, 42, 48, 54, 64, 76, 88, 90, 96, 108, 118, 126. The stored T_rec(2..11) are 8, 12, 10, 48, 18, 24, 56, 60, 62, 96. The stored values agree with L(47) = 25165821, L(49) = 2097153, T_rec(39) = 240, T_rec(40) = 2097150. L(C) > 12C at 94 of the sizes 3 to 130, first at C = 15. The auditor's own o(d) for odd d from 5 to 129 (its file od.json) give, by Theorems 1 and 2 and by the formula for L, the stored T_rec(N) for N = 2 to 128 and the stored L(C) for C = 3 to 130.
   - PY7 (the text). In the source of draft 7 the label lem:residue is on the 7th lemma and lem:ringS on the 15th, and "Lemma~\ref{lem:residue} has a fixed vector" stands once. In the source of draft 8 the phrases objected to are absent ("its own mirror image", "has a fixed vector, so", "contained in a result", "therefore contained in that result", "had no knowledge of the proofs", "asked for a critical reading", "Before each group of computations", "V^{T}", "G_P") and no open mark is left.
   A failure of PY2 (a smaller period at some N) or of PY5 would mean an error in the paper; a failure of PY3 would mean that this board does not support what the disclosure is going to say.

#### Block 11. Entry 7

**5. The author's answer of 23:30, the right file of Ref. [13], and the decision on draft 9 (written at 02 December, 23:33 by the clock of the script, before the gate facts3z exists)**

5. PREDICTIONS for facts3z, written before the script exists.
   - PZ1 (the file of 1984). In its text, with white space removed: the heading of Section 4E; "between3and30are:" followed by 28 numbers that are the stored L(3) to L(30); "(Theproofisstraightforwardwhenk=2.)"; "asomewhatinvolvedanalysisnotperformedhere"; the heading of Section 4F and the words "2N+2systemwithperiodicboundaryconditions". Each once.
   - PZ2 (the file of 2005). In its text, with white space removed: the arXiv stamp quant-ph/0505122v2; the title; "LetusfirstobservethatTN+1=R,(3)"; the words on the reflection operator; the sentence on the clock cycle of 2(N+1) steps; "ThisQCAtransitionfunctionhaspreviouslybeendiscussedin[9]"; the words on the adjacency matrix of the line graph; the formula of remark 2 in the form the text layer gives it. Each once.
   - PZ3 (his remark 2, recomputed). With T as a tableau with signs and the chain started in |0...0>: for N = 2 to 64 and t = 0 to 2(N+1), the sum over i of the expectation of Z_i after t steps is N when N+1 divides t and 0 otherwise. So no t that is not a multiple of N+1 gives a multiple of the identity.
   - PZ4 (his Eq. (9)). For N = 2 to 64 the tableau of T acts on the bits by z' = A z + x, x' = z, A the adjacency matrix of the path.
   - PZ5 (the rule with x + 1/x, the statement of 1984 for two values). The order of [[u + 1/u, 1], [1, 0]] over F_2[u]/(u^C - 1), found by iteration, is C for even C and 2C for odd C, for C = 3 to 130.
   - PZ6 (the embedding). On the ring of 2N+2 sites, sites 0 to 2N+1, with the reflection j -> -j: the vectors that are invariant and vanish at the sites 0 and N+1 are mapped to such vectors by 1 + u + 1/u and by u + 1/u, and on the entries at the sites 1 to N these act as 1 + A and as A. So the ring matrix restricted to such pairs is the chain matrix M, and the same for the rule with x + 1/x and M_0; N = 2 to 40. From the stored values, P(N) divides L(2N+2) for N = 2 to 64, and the order 2(N+1) of M_0 is the order of the ring of 2N+2 sites for the rule with x + 1/x.
   - PZ7 (the points of the second review, recomputed in a kept script): L(41)/41 = 25575, L(47)/47 = 535443; 94 of 128 sizes above 12C, the first 15; Corollary 3 for N = 2 to 64; T_rec(100) = 2(2^50 + 1) and 2^50 = -1 modulo 101; the printed formula of Sutner at 8, 16, 32 sites gives 24, 48, 96 where L is 12, 24, 48 and the list of 1984 has 12 and 24; in the source of draft 8 the display with the label eq:intro holds the formula for P(N), and the proof of Theorem 2 cites the label lem:fix.
   - PZ8 (the text of draft 9): the sentences that answer (a) to (e) stand once each; "read on the web" does not occur.
   A failure of PZ3 would mean that the minimality does not follow from his remark and the wording of (a) has to be weaker.

## B. Checks that were added and run without a dated prediction, as the record names them

These lines of the record name checks that were added to a gate after its predictions were written.
The value at N = 18 in block 6 is another case, stated there.

#### Block 12. Entry 6

**12. The phase: result of the gate facts3w (written at 21:09 by the clock of the script). INTERIM, not yet in the paper**

1. facts3w_phase_gate.py: first run 17 PASS, 1 FAIL; the failure was my expectation of a count (the odd C from 3 to 130 that 3 does not divide are 42; I had written 43). Corrected; two checks added (the characteristic polynomial of the 4 x 4 transfer matrix). Now 20 PASS, 0 WARN, 0 FAIL; md5 c806602d0b1d3f1382b0d2e030004c69. Predictions PW1 to PW5: all met.

#### Block 13. Entry 6

**13. State at 21:13 (INTERIM): the phase is in draft 7**

3. facts3w has 22 checks, all passed (md5 174a72e19b955f4f0621ead494306164); two were added for sentences of the new section (the form of the phase for even N; the counts 85, 28, 14 and the first size with -i, N = 16).

#### Block 14. Entry 6

**15. The report of the fresh agent arrived at 21:31 (written at 21:34 by the clock of the script). INTERIM**

4. First comparison with what this session had already done. The phase: section 12 has it with a complete proof by another route (the trace of one step and an automorphism of a cyclotomic field), the ring at odd L included. The Jacobi form of the agent agrees with the formula of section 12 at every N from 2 to 128 (facts3w W3g, added at 21:21 after its script was seen in its folder). Its 54 values of the phase up to N = 64 come from a method of its own and are an independent computation; to be gated.

#### Block 15. Entry 6

**18. Draft 7 complete; the fourth audit launched (written at 21:49 by the clock of the script). INTERIM**

2. Three checks were then added and run without a dated prediction, the statements having been derived by hand in the session before the run: the chain with g = 0 is omega^(-(N+1)) (H on every site)(CZ on every bond), exactly (so it is conjugate, by Hadamard gates and up to that phase, to Raussendorf's T); its 2(N+1)-th power is (-i)^((N+1)^2); T_rec(N) >= 2(N+1) for N = 2 to 128 with equality at N = 4 only. facts3x now has 24 checks, all passed; md5 2bd8817c5e94a760fe34dd9c40cd4438.
