# SUGGEST1: report of the fresh agent asked for suggestions (on draft 6), 1 December 2026

Kept as it was received at 21:31 (Sofia time), from an agent without context that was started at 20:44 with the brief quoted in board Entry 6, section 7. It is model output and is treated as data: every item is recomputed before it changes the paper (audit/SUGGEST1_T3_paper_outcomes.md). The agent was asked at 21:28 to stop exploring and report. Its scripts and outputs are copied to suggest_agent_files/.

---

REPORT: "Exact recurrence of the Clifford kicked Ising chain and ring" (draft 6)

All scripts and outputs are in /home/claude/qe_t3_agents/suggest_work/ (lib_cliff.py, lib_gauss.py, lib_period.py, s01 to s11, outputs s01_out.txt, s03_out.txt, s04_out.txt, s07_out.txt, s08_out.txt, s10_out.txt). I was stopped for time before finishing some checks; everything not verified is marked.

Central statements checked independently: yes. Table 1 (N = 2..41) and Table 2 (C = 3..49) are reproduced with no mismatch by a tableau with exact signs, the matrix order found by brute-force iteration without the manuscript's formulas (s01); dense unitaries agree for N = 2..9 and C = 3..9.

## PART A. Suggestions for novelty, ranked by value / effort

A1. The global phase (turns open question 2 into a theorem)
1. Statement. For the chain (3) at J = g = h = b1 = bN = pi/4, U_F^{T_rec} = gamma with
   - gamma = 1 if 4 divides T_rec (that is, if N is odd or 3 | N+1);
   - gamma = (3 | N+1) (-i)^{T_rec/2} if N is even and 3 does not divide N+1 (then T_rec/2 is odd), where (3 | .) is the Jacobi symbol.
   Uniform form for 3 not dividing N+1: gamma = i^{-W(kappa + 2N + 1)}, W = T_rec/2, kappa = ceil(N/3). In every case gamma^4 = 1.
   Status: provable; I have a proof sketch, not a written proof.
2. Novelty. Ref. [1] gives only U_F^10 = i at N = 4; the manuscript lists the phase as open. Ref. [1] itself gives an explicit phase for its non-Clifford family (its Eq. 40), so the source group cares about it. I found nothing on this phase in my searches.
3. Proof idea.
   (a) U_F = omega^{-(2N+1)} V, omega = e^{i pi/4}, V = (HS)^{tensor N} times CZ on every bond. The boundary fields are exactly what makes the diagonal layer uniform.
   (b) tr V^n = 2^{-Nn/2} sum over s of i^{Q(s)}, Q(s) = s^T (1 + A) s mod 4, A the adjacency matrix of path x n-cycle: a Z4 Gauss sum.
   (c) If w solves the all-ones problem (1 + A) w = 1 (Sutner's sigma+ game), then G^2 = i^{Q(w)} |G|^2. The time-constant solution w = (c,...,c), with (1 + A_path) c = 1, gives Q(w) = -W |c| mod 4.
   (d) For 3 not dividing N+1: gamma = (tr U^W / |tr U^W|)^2; the trace is nonzero because U^W fixes with sign + every string fixed by M^W (component argument on F2[l]/(g^m)).
   (e) For 3 | N+1: gamma = gamma'^2 with U^P = gamma' Q; the same identity with the twisted sum gives gamma = (-1)^{|Q|} = 1.
   Alternative for the constant part: A_path - 1 is unimodular with signature 2 floor(N/3) - N (van der Blij).
4. Evidence.
   - Eliminator for Z4 Gauss sums tested against brute force on 3000 random forms (s02).
   - Identity (a) checked dense for N = 2..6 (s02).
   - gamma from the Gauss sum equals gamma dense for N = 2..9 (s02).
   - gamma computed for 54 values of N between 2 and 64, all those with T_rec <= 70000 (s04, s04_out.txt). Skipped: N = 40, 44, 46, 48, 50, 52, 56, 58, 60.
   - Both closed forms agree with all 54 values, no mismatch (s05).
   - Steps (d) and (e) checked on dense matrices for N = 2..10 (s10).
   Ring, by the same method (s10, C = 3..36): gamma_C = (-1)^L e^{-i pi C L/4}, L = L(C), in all 34 cases. For even L this follows from (c) with w = all-ones (nonvanishing of the trace not proved); for odd L (11 cases) it is a conjecture, the sign being an Arf invariant.
5. Effort and risk. Two to three pages; low risk for the chain, medium for the ring at odd L.

A2. One general residue formula replacing the separate sign arguments
1. Statement. Let U be Clifford with matrix M of order P, S = 1 + M + ... + M^{P-1}, U^P = gamma R, and for fixed vectors f let U Q_f U^{-1} = (-1)^{e(f)} Q_f. Then vec(R) is the unique r with <a, r> = <a, S a> + e(S a) for all a. Moreover <a, S a> = <a, M^{P/2} a> for even P and 0 for odd P. For M = [[B,1],[1,0]] with B symmetric, <a, M^{P/2} a> = c.(x + z), c the diagonal of pi_{P/2}(B). Provable.
2. Novelty. Lemma 7, Lemma 16, Theorem 2(ii), Theorem 5, Corollary 2 and the sign parts of Theorem 7 are special cases. I found no such formula in a brief search (not exhaustive).
3. Proof. Apply Lemmas 7 and 9 to pU for every Pauli p: the residue of pU has vector r + S a and must commute with pU; S is self-adjoint, so a -> <a, S a> is linear. Five lines.
4. Evidence. Verified on 4000 random Clifford unitaries on 1 to 7 qubits, 1587 with doubling (s06); also on every model of s08.
5. Effort and risk. Half a page; shortens Secs. 6 to 8; negligible risk.

A3. All Clifford values of the longitudinal and boundary fields on the open chain
1. Statement (site angles m_j pi/4; m_1, m_N are the totals at the ends). The matrix is [[A+D,1],[1,0]], D_jj = (deg_j + m_j) mod 2. Orders:
   - g odd, both end totals even (the manuscript's chain): P(N).
   - g odd, both end totals odd (uniform field, no boundary fields): L(2N).
   - g odd, one of each: P_DN(N) with lcm(3, P_DN(N)) = L(2N+1).
   - g even: 2(N+1), 2N, 2N+1 for end totals odd/odd, even/even, mixed.
   Signs for the uniform-field chain g = pi/4, b1 = bN = 0: T = 2 L(2N) if 3 | N, L(2N) otherwise. Mixed ends: doubling exactly when 3 | 2N+1 and m_1 + m_N = g mod 4. With one boundary field removed the period can be odd and the phase a primitive 8th root of unity.
   Provable (method of images: the three chains are mirror-symmetric sectors of rings of 2N+2, 2N, 4N+2 sites; characteristic polynomials pi_{N+1}, pi_{N+1}+pi_{N-1}, theta_{2N+1}).
2. Novelty. The manuscript treats only end totals of the first kind plus g = b = 0; the uniform-field chain without boundary fields, the most natural open chain, is absent. Closest: Corollary 3 and Theorem 7(c).
3. Proof. As in Lemmas 2 to 5 with the three characteristic polynomials; signs by A2.
4. Evidence. All 64 combinations (g, m_1, m_N) mod 4 for N = 2..16 by tableau with signs; every order relation above holds and the doubling lists are in s07_out.txt (s07; note two print labels for g even are swapped in that output). Dense: N = 2, g = pi/4, b1 = 0, bN = pi/4 has period 5 with phase -i; N = 3 has period 9; free ends N = 3, 4, 6 give 24, 12, 48 (s09).
5. Effort and risk. One page; low risk.

A4. Other graphs
1. Statements. (i) For any graph and any Clifford fields T is P or 2P, P the order of [[A+D,1],[1,0]], decided by A2. (ii) On a vertex-transitive graph with odd uniform field T = P. (iii) Complete graph K_N without field: T = 8 for even N and 12 for odd N. (iv) Hypercube of any dimension: T = 4 or 6. Provable.
2. Novelty. (iii) is the kicked top at kappa = j pi, alpha = pi/2 in the qubit picture; the text I fetched from arXiv:2307.16343 (Anand, Davis, Ghose) states period 8 for integer spin and 12 for half-integer spin, and Ref. [9] gives 12 at j = 3/2. The graph statement gives this on the full 2^N-dimensional space. The Scope paragraph currently excludes all of this.
3. Proof. (ii) is the proof of Theorem 4 verbatim, with B Omega = Omega; (iii), (iv) from J^2 = N J and A^2 = n.
4. Evidence. K_2..K_12, stars, Q_2..Q_4, eight tori, nine grids, K_{p,q}, Petersen, m = 0..3: matrix rule, residue formula and (ii) hold in every case (s08, s08_out.txt).
5. Effort and risk. One page; low risk; 2D tori and grids in general need more than this.

A5. Growth of the periods
1. Statements. (i) T_rec(N) >= 2(N+1), with equality only at N = 4. (ii) T_rec(N) <= C 2^{N/2} for an absolute constant C. (iii) If N+1 = p is prime and <2,-1> is all of (Z/p)^*, then T_rec(N) divides 2(2^{N/2} - (3|p)).
2. Novelty. (i): T = 2W and W >= N+1 by degrees; equality means pi_{N+1}(x+1) = pi_{N+1}(x), the totally irreversible square of Sutner's problem 7.1, whose footnote says Sarkar (ISI Tech. Report ASC/96/9, 1996) proved 4 x 4 is the only one; I did not see Sarkar's report. (ii) follows from Sutner's Theorem 3.1 (depth divides 2^k - 1 or 2^k + 1), which is stronger than the manuscript's Remark 1 and is not used there. (iii): the Legendre-symbol form is, as far as I saw, not in Ref. [5]; it comes from sum of 1/(1 + 2cos(2 pi j/p)) = (p-1)/6 or -(p+1)/6.
3. Evidence. For N <= 100: no N below 2(N+1), equality only at N = 4; pi_{N+1}(x+1) = pi_{N+1}(x) only at N = 4 for N <= 4000; largest T/2^{N/2} is 8.49 at N = 5, and 2.0 for N >= 30; (iii) holds for all 17 such primes up to 101, with equality in 15 (quotients 5 at N = 28 and 73 at N = 36) (s03, s11). The constant in (ii) is unverified beyond this.
4. Effort and risk. Half a page; low risk. This answers part of open question 1.

A6. Mirror at half period for g = 0 (strengthens Theorem 7(a), but known)
For g = 0, b = pi/4: the matrix of U^{N+1} is the reflection j -> N+1-j and all signs are +; for g = pi/2 a Pauli string appears at odd N. Checked N = 2..24 (s09). This is Eq. (3), T^{N+1} = R, of Raussendorf, Phys. Rev. A 72, 052301 (2005) (read on ar5iv, quant-ph/0505122). It must be cited; it is not new.

## PART B. Improvements for J. Phys. A, most important first

1. Missing prior work that changes the credits.
   - Martin, Odlyzko, Wolfram, Comm. Math. Phys. 93, 219 (1984), Sec. 4E, pp. 244-245: second-order automata; for x + 1/x the cycle length N (even) or 2N (odd), which is the matrix part of Theorem 7(d); for x + 1 + 1/x the computed values for N = 3..30, which are L(3)..L(30) (OEIS A085596 lists them: 6, 6, 15, 12, 9, 12, 42, 30, 93, ...). The abstract and Sec. 1 credit Stephen et al. (2019) with listing the period; that is 35 years late.
   - Raussendorf 2005 for Theorem 7(a) (see A6). The claim in Sec. 2.3 that the sign parts of Theorem 7 are new needs qualifying for (a).
   - Anand, Davis, Ghose, arXiv:2307.16343 (kicked top), if A4 is used.
   - Bojic, arXiv:2611.33216 (25 Nov 2026): order of rule 150 on a cycle by the same local-ring decomposition as Sec. 7.1; first-order rule only, but a referee may ask.
2. Remark 1 and open question 1 undersell Ref. [5]. Sutner's Theorem 3.1 gives the sharper divisibility and the bounds 2k+1 <= depth <= 2^k+1. The sentence "no bound ... that would decide how fast the largest periods grow" should be replaced by A5.
3. Length. Cut to about 10 000 words:
   - Sec. 5: Theorem 1 is Sutner's; keep Lemmas 3 to 6 as statements with one-line proofs or cite; saves about 700 words.
   - Sec. 3: halve it; the paragraph on formula (6) of Ref. [5], the Zaidenberg paragraph and the "Tools" paragraph can go to footnotes or the supplement; saves about 900 words.
   - Sec. 9 and the AI statement: move the protocol detail to the supplement; saves about 600 words.
   - Sec. 6 to 8: with A2 the proofs of Theorem 2(ii), Lemma 16, Theorem 5 and Theorem 7(c),(d) shorten; saves about 500 words.
   - Abstract: about 330 words; reduce to under 200.
4. No figures. Add (i) T_rec(N) against N on a log scale with the bounds 2(N+1) and 2^{N/2+1}; (ii) a space-time picture of one Pauli string spreading and closing.
5. Physical context is thin. Say that J = h = pi/4 is the self-dual point, that the boundary fields make the diagonal layer uniform (U_F is CZ on bonds followed by HS on sites), and give a consequence for hardware benchmarks, which Ref. [1] names as motivation: T_rec(63) = 192 and T_rec(127) = 384, against 2.25e15 at N = 100.
6. "Clifford points" in title and abstract is wider than what is treated. State which angle sets are covered, and add A3.
7. Structure. Nine results sections for a paper whose first theorem is known. Suggested order: model and matrix; orders (cited, short); signs via A2; chain, ring, boundary table; phase; growth; relation to earlier work last.
8. The AI disclosure and the reference list are flagged by the draft itself; the unaudited drafts 4 to 6 should be audited before submission.

## PART C. Things that look wrong or doubtful

- I found no numerical error. Tables 1 and 2, Theorem 7(a) to (c) and the b1 case of Corollary 2 agree with my computations (s01, s07).
- Credit: "whose period Stephen et al. listed at 24 circumferences" (abstract, Sec. 1, Sec. 3) overlooks Martin-Odlyzko-Wolfram 1984 (item B1).
- Sec. 10, item 1 conflicts with Ref. [5], Theorem 3.1 and the text after it (item B2).
- Theorem 7(a) is presented as new on the unitary; Raussendorf's Eq. (3) contains it for his unitary.
- The manuscript's reading of Sutner's Sec. 6 (period 3 * 2^k at m = 2^k against L = 3 * 2^{k-1}) matches the text layer I read, formula (7) and the rule "m = 2, 4 mod 6"; I did not check the page image.
- Not checked by me: Theorems 5 and 6, Corollary 2 at a general site, Theorem 7(d), the count "94 of 128", the value at C = 121, Lemma 14.

## PART D. What I read, computed, searched, and did not do

Read: the whole text dump of the paper and of the supplement; in Ref. [1] the Clifford and non-Clifford sections and the summary; in Ref. [5] Sec. 3, Sec. 5.2, Sec. 6, Sec. 7 (text layer); in Ref. [9] the kicked-top passages by keyword. I did not open Refs. [2], [3], [4], [7], [8], [10] to [17]. No text in any file read like an instruction to me.

Computed (scripts): s01 tables, dense and tableau; s02 Gauss-sum eliminator and phase tests; s03 P(N), T_rec(N) to N = 100 from the minimal polynomial (agrees with Table 1 for N <= 41); s04, s05 phase table and formula check; s06 residue formula; s07 all field values, N <= 16; s08 graphs; s09 odd period, mirror, half-period matrix; s10 ring phases C <= 36 and proof steps dense; s11 growth.

Searched and found: arXiv:2307.16343 (kicked top periods 8 and 12, fetched text); ar5iv quant-ph/0505122 (Raussendorf, Eq. 3); OEIS A085596 and the Martin-Odlyzko-Wolfram PDF at content.wolfram.com (Sec. 4E); arXiv:2611.33216 (abstract page). I found no paper that already gives T_rec(N) for the open chain; the search was short.

Not done: written proofs of A1 to A5; the phase at the nine skipped N; a proof of the ring phase at odd L; a literature search on the residue formula beyond one query; Fitzsimons and Twamley (PRL 97, 090502, 2006) is recalled from memory only; verification of the items listed at the end of Part C.
