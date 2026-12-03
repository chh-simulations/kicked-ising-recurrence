# Audit of T3_proofs.tex ("Exact recurrence of the Clifford kicked Ising chain and ring: proofs")

Auditor's implementation: `audit_lib.py` (exact Pauli tableaux with phases i^r, F2 matrices as bit-columns,
GF(2^m) arithmetic, Pollard-rho factorisation) and `audit_dense.py` (numpy dense unitaries), written from
the brief and Section 1 of the note before the author's archive was opened. Every number below comes from
a script in /home/claude/qe_t3_audit/ and its `*_out.txt`.

Method for exact orders: an order n is verified by "X^n = 1 and X^(n/p) != 1 for every prime p | n"
(`check_exact_order`). This is rigorous and does not depend on the note's lemmas. o(d) is computed from its
definition by finding the roots lambda in GF(2^(2 ord_d 2)) (`audit_od.py`).

Overall: **no mathematical error found in any theorem, corollary or lemma statement on the ranges tested,
and every proof step checked is correct or has only a small, fillable gap.** The items below are minor.

---

## (1) Errors, most serious first

No error in mathematical content. The errors are about range, notation and attribution.

**E1 (minor; notation that makes a proof hard to read). Theorem F proof, and Lemma 6 against Theorem A.**
- Theorem F proof: "Suppose $M_C^n=u^d 1$ ... $d=C/2$" uses *d* for the shift exponent. Two sentences later
  it says "In the notation of Lemma 14", and there *d* is the order of the roots of *f*. The same proof also
  uses *c* for the odd part of *C* ("If $c>1$").
- Theorem D proof: "$U_C^{L}=cR$" uses *c* for a phase, but in Section 5 *c* is the odd part of *C*
  (Eq. (MC)).
- Lemma 6 writes the order as $2^t e$ with *e* the lcm of the root orders. Theorem A writes $2^e\,\mathrm{lcm}\{\dots\}$
  with *e* the exponent of two. The proof of Theorem A uses both lemmas, so *e* has two meanings.
- Suggested wording: in Theorem F write $M_C^n=u^{r}\,1$. In Theorem D write $U_C^L=\gamma R$. In Lemma 6 write
  "$2^t\varepsilon_f$" or "$2^t\,\mathrm{ord}(f)$" instead of *e*.

**E2 (minor; range). Corollary 1, first sentence.** "For a fixed odd $q$ the ratio $P(N)/(N+1)$ is the same for all
$N+1=2^vq$ with $v\ge1$."
- For $q=1$, $v=1$ this gives $N=1$, which is outside Theorem A ($N\ge2$).
- At $N=1$ the matrix $[[1,1],[1,0]]$ has order 3, so the ratio is 3/2. For $v\ge2$ the ratio is 3.
  Evidence: `audit_extra_out.txt`, line 1.
- Suggested wording: "... with $v\ge1$, and $N\ge2$ (so $v\ge2$ when $q=1$)."

**E3 (minor; attribution not supported by the archived quotes). Paragraph after Theorem G.** The note says Ref. [RCB]
"states that $2N$ steps return every Majorana operator with a minus sign".
- The author's own quote check (`facts3i_quotes_check2_out.txt`, lines 77-78) finds only "returns every state
  or operator to itself up to a global phase and parity operator P" and "the monodromy under OBC (PBC) is 2N (N)".
- The Majorana sign is a consequence (conjugation by the parity anticommutes with each Majorana operator). It is
  not a statement of RCB.
- "part (d) is its ring" sits next to RCB's "PBC monodromy N". For odd C, Theorem G(d) gives period 4C, and
  $U^{C}$ is not even a Pauli string there (the matrix has order 2C). So the link to RCB needs more precision.
- I could not read RCB (no network), so this is unchecked by me.
- Suggested wording: "Ref. [RCB] states that the monodromy is $2N$ under open boundary conditions, up to a global
  phase and the parity operator; with Theorem G(c), $U^{2N}$ is a phase times the parity string, which anticommutes
  with every Majorana operator."

**E4 (minor; inconsistent range between sections).**
- The ring is introduced "on $C\ge3$ sites", and Theorem D and Lemma 12 require $C\ge3$.
- Theorems C and F are stated for $C\ge2$, where $M_C$ is only an algebraic object: for $C=2$, $1+u+u^{-1}=1$.
  The results are true at $C=2$: L(2)=3 is checked, and Theorem F holds there (`audit_ring_out.txt`).
- Suggested wording: add "for $C=2$ the matrix $M_C$ is defined by Eq. (MC) and has no ring model attached."

---

## (2) Gaps in proofs (statements correct; proofs incomplete as written)

**G1 Corollary 1 has no proof.** Its four constants need $o(5)$ and $o(7)$, and the note never states them.
- Computed values: $o(5)=5$, $o(7)=9$ (`audit_od_out.txt`, lines 1-2).
- With these, $P=2^{v+1}\cdot15$ for $q=5$ and $P=2^{v+1}\cdot9$ for $q=7$, which gives $6(N+1)$ and $\tfrac{18}{7}(N+1)$.
- The cases $q=1$ ($3(N+1)$) and $q=3$ ($8(N+1)$) follow from Theorems A and B directly.
- Fillable: add one line giving $o(5)=5$ (λ is a root of $x^4+x^3+x^2+x+1$) and $o(7)=9$.

**G2 Theorem A statement, $N=2$.** For $q=3$, $v=0$ the set in the lcm is empty.
- The convention lcm(empty) = 1 is needed to get $P(2)=4$. It is not stated.

**G3 Lemma 14, case $d=3$, $w=0$.** "So $M_C^{2^{w+1}}=1\ne M_C^{2^w}$" uses the identity with $t=w-1$, which does
not exist for $w=0$.
- The missing fact is trivial: $M_C=[[0,1],[1,0]]\ne1$.
- Computed: the order over $\F[u]/(u^2+u+1)$ is 2 (`audit_local_out.txt`).

**G4 Lemma 13.** "Thus $R_f=k[\delta]/(\delta^{2^w})$" omits the dimension count:
- the natural map $k[X]/(X^{2^w})\to R_f$ is onto, because $u=\zeta(1+\delta)$;
- both sides have dimension $2^w\deg f$.
Fillable in one line.

**G5 Proof of Theorem C.** Lemma 14 gives, for each factor $f$, the order for one root $\zeta$ and one $\lambda_0$.
- To identify the lcm with $o(d)$, the proof needs one more sentence: Galois conjugation ($\zeta\mapsto\zeta^{2^i}$,
  $\lambda_0\mapsto\lambda_0^{2^i}$) and inversion preserve orders, so every $\eta$ of order $d$ gives the same order
  as the root chosen in its factor.

**G6 Proof of Theorem F.**
- (a) "Determinants give $u^{2d}=1$, so $C$ is even and $d=C/2$" omits $d=0$, which gives $M_C^n=1$ with $n<L$ and is
  excluded at once. (b) "If $c=1$, then ... $w\ge2$" is not justified. It follows because $n=L/2$ must be an integer,
  and $L(2)=3$ is odd.
- Both are one-line fixes.
- Lemma 14 says nothing about $\lambda^{-1}$. "for both roots" is correct: the two $\nu$ agree up to degree 3, and higher
  degrees drop out after the power $2^{w-2}$. A short remark would close this.

**G7 Theorem G(c).** "The matrix $B_1$ is cyclic" is asserted without proof.
- The fix is the argument of Lemma 2: $B_1^k e_1=e_{k+1}+\dots$.
- Computed: the Krylov minimal polynomial of $e_1$ for $M_1$ has degree $2N$ (`audit_sums_out.txt` checks the sum; the
  author's facts3j S4g checks cyclicity).

**G8 Rule at the head of Section 6.** It is stated "in general", but it holds only for $J=h=\pi/4$. This is implicit,
and the note should say it.
- The ring version (every site has two neighbours, $D=1$ iff $m_j$ odd) is used in G(d) without being stated.
- Both versions computed: chain, 920 random cases with $N=2..24$, 0 failures (`audit_step_out.txt`); ring without
  field, $C=3..60$, 0 failures (`audit_extra_out.txt`).

**G9 Theorem G(d).** "$c_k=\sum_{i=0}^{k-1}u^{k-1-2i}$ and $c_{-1}=1$": the displayed sum gives 0 at $k=-1$.
- $c_{-1}=1$ is a separate convention. It agrees with $c_k=(u^k+u^{-k})/(u+u^{-1})$, not with the sum. Say so.

**G10 Theorem B(iii).** "$\varepsilon=+1$" has meaning only when $3\mid N+1$. Say "if $3\mid N+1$".

---

## (3) Unsupported statements and inconsistencies

1. **Abstract: "Each statement has been checked by exact computation on the range given in Sec. 7".**
   - Sec. 7 lists no check for Lemmas 6, 7, 9, 13, 16. These are general lemmas and cannot be checked on a range;
     the abstract should say "each theorem and corollary".
   - Lemma 12 (ring step with signs) is not listed. The archive checks its matrix for C = 3..130 (facts3h S1a) and its
     signs densely only for C = 3, 4, 5 (facts3h S0a). I checked its signs exactly for C = 3..60
     (`audit_step_out.txt`).
2. **Sec. 7 against the archive.** The ranges stated agree with the `*_out.txt` files, with these exceptions:
   - **Lemma 14:** facts3k S3a checks the order over $\F[u]/(\Phi_d^{2^w})$, which is the product of all factors with
     roots of order d. Lemma 14 is a statement about each irreducible factor $f$. When 2 is not primitive mod d
     (d = 7, 17, 23, 31, ...), $\Phi_d$ is reducible and the per-factor statement is not checked by the archive.
     I checked it per factor: all irreducible f dividing $u^c-1$, odd $c\le33$, $\deg f\cdot2^w\le48$, 229 cases,
     0 failures (`audit_local_out.txt`).
   - **Corollary 2:** Sec. 7 gives no range. The archive checks every site s only densely for N = 4..8
     (facts3c S2a). For N = 2..128 it checks only s = 1, 2, 3 (facts3c S2b). I checked every s for N = 2..50 exactly
     (`audit_chain_out.txt`).
   - **Theorem F:** the archive's check for C up to 130 (facts3g S4b) tests only the candidate $n=L/2$, $d=C/2$. That
     reduction is the determinant step of the proof itself. An independent brute-force test exists only for the
     52 circumferences with $L\le4000$ (S4a). My test (`audit_ring.py`) needs no such reduction: for every prime
     $p\mid L$, $M_C^{L/p}$ is not $u^d1$ for any d, C = 2..130.
   - **Theorem B:** Theorem B is stated for every Clifford U with matrix M. The archive checks it only for $U_F$ and the
     sign-reversed variants. I checked it for $pU_F$ with 3 random Pauli strings p per N, N = 2..50
     (`audit_chain_out.txt`), which covers both values of $\varepsilon$.
   - **Lemma 1:** Sec. 7 says "signs for N = 4 to 40". Signs for N = 2, 3 are covered elsewhere in the archive
     (facts3_t3_pred S0d, facts3c S0a). That is fine, but Sec. 7 understates it.
3. **Statements about references that I could not check (no network):**
   - the nine values and Eqs. (21)-(23), (32), (33) of [AVG];
   - Eq. (20) and the glider statement of [SNBER];
   - Eq. (59) of [SHG], and that Theorem F's quantity "is the recurrence time of Ref. [SHG]";
   - Theorem 2.3 of [VT] credited to [GuanHe].
   The archive has quote checks for these (facts3f, facts3i).
   - [Sutner] is cited as a source for Lemma 2 and Lemma 3, but Sec. 7 says it is "known here through Ref. [VT] only".
     Cite it as "quoted in [VT]".
   - The bibliography gives [SHG] without a version. The archive checks arXiv:2210.10808v3.
4. **Internal jargon:**
   - The abstract says "statements A to G of the T3 board", and Sec. 7 says "the archive of the T3 board". Neither is
     defined for a reader of the note.
   - Sec. 7 has a process narrative: "A first prediction for part (d) at C divisible by 4 was wrong and was corrected
     after the run". It does not belong in a proof note, or it should be one sentence with a pointer to the record.

---

## (4) Language and form

- **Forbidden words:** none of hot, churning, parked, kin, "practical teeth", "does not move", genuinely, honestly,
  straightforward. No em-dashes or en-dashes (`audit_lang.py`; the regex part of that script is noisy, so I checked
  sentence starts by hand).
- **Headings:** no names of people in section headings. No self-praise or hedging words found.
- **Clauses that begin with a symbol** (after a semicolon or colon; none after a full stop):
  - Lemma 8: "; $w$ is the vector of $Q$." (tex line 272)
  - Sec. 5.1: "; $d$ divides $c$." (line 335)
  - Theorem G(c) proof: "; $w_1$ is the vector of $\Pi$" (line 441)
  - Lemma 3: list items "(a) $\pi_{2n}=\dots$", "(c) $g_q(1)=0\dots$" (lines 190-191)
  - Corollary 1: the list after the colon, "$\Trec=3(N+1)$ for ..." (lines 256-257)
- **Symbols with more than one meaning** (besides E1):
  - $g$ is the field and $g_q$ is a polynomial; $G_q$ is a polynomial and also the name of Theorem G.
  - $\varepsilon$ is a sign (Theorem B) and $\epsilon=u^c-1$ (Lemma 13).
  - $w$ is the vector of $Q$ (Lemma 8) and also the 2-adic exponent of $C$.
  - $R$ is a Pauli string, while $R_C$, $R_f$, $R'$ are rings. In Lemma 14 $R'$ is a ring; in G(d) $R'$ is a string.
  - $s$ is a site (Corollary 2, Theorem E) and a matrix (remark after Lemma 12).
  - $E$ is a sum of even powers (G(d)) and $E_{jj}$ is a matrix unit (Sec. 6).
  - $T$ is $1+u+u^{-1}$, $T$ is a set of sites (Lemma 11), and $T_f$ is an automaton.
  - $k$ is the residue field, the Frobenius exponent (Remark 1) and the count in Lemma 11.
  - $M_g$, with "g" for glider, is used in the model where the field $g=0$.
  - $\Pi$ is a string and $\pi_n$ are polynomials.
- **Notation used before definition:** none found that matters. $\Omega$ is defined inside the proof of Theorem D and
  used in Section 6; define it in Sec. 1.
- The PDF text layer shows an inline $2\times2$ matrix ("with s = and has the same order") at the remark after
  Lemma 12. A displayed matrix, or $s=1+E_{21}$, reads better.

---

## (5) What was checked and found right (ranges)

| Item | Check | Range | Script / output |
|---|---|---|---|
| Lemma 1 | images of $X_j$, $Z_j$ with exact signs | N = 2..60 | audit_step |
| Lemma 1 | matrix of $U_F$ = M | N = 2..128 | audit_step |
| Lemma 1 | tableau = dense conjugation | N = 2..6 | audit_step |
| Lemma 12 | images with exact signs | C = 3..60 | audit_step |
| Lemma 12 | matrix = $M_C$ | C = 3..128 | audit_step |
| Lemma 12 | tableau = dense | C = 3..6 | audit_step |
| Sec. 6 rule | random $m_j\in\{0..7\}$, 920 cases | N = 2..24 | audit_step |
| Sec. 6 rule | ring without field: matrix = $[[u+u^{-1},1],[1,0]]$ | C = 3..60 | audit_extra |
| Lemma 2 | minimal polynomial of A via Krylov of $e_1$ = $\pi_{N+1}$ | N = 2..128 | audit_poly |
| Lemma 3 (a)-(d) | | N = 2..128 | audit_poly |
| Lemma 4 | Krylov minimal polynomial of $e_1$ for M = $\chi$, degree 2N (so M is cyclic) | N = 2..128 | audit_poly |
| Lemma 5 | factorisation, coprimality, $G_q$ squarefree, $G_q=(l+1)^2H_q$ with $H_q$ squarefree and $H_q(1)\ne0$ | N = 2..128 | audit_poly |
| Lemma 8 | fixed space dimension and $Mw=w$ | N = 2..128 | audit_poly |
| o(d), Remark 1 | o(d) from its definition, roots in $GF(2^m)$; $o(d)\mid2^{2k}-1$ for all 63 values | odd d = 5..129 | audit_od |
| Theorem A | exact order of M = formula | N = 2..100 | audit_chain |
| Theorem B, Lemma 11 | $U_F^P$ = identity or exactly conjugation by Q; exact $T_{rec}$; $U_FQU_F^{-1}=+Q$ | N = 2..50 | audit_chain |
| Theorem B, general U | $pU_F$ for random Pauli p, both values of $\varepsilon$, 3 per N | N = 2..50 | audit_chain |
| Published values | 8, 12, 10, 48, 18, 24, 56, 60, 62, exact | N = 2..10 | audit_chain |
| Published values | dense | N = 2..9 | audit_dense_periods |
| Corollary 1 | ratios 3, 8, 6, 18/7 | all family members with N ≤ 100 (signed for N ≤ 50) | audit_chain |
| Corollary 2 | every site s and reversed $b_1$, exact | N = 2..50 | audit_chain |
| Corollary 2 | dense | N = 2..9 | audit_dense_periods |
| Lemma 10 | S = 0 or $Sa=\langle a,w\rangle w$ | N = 2..100 | audit_sums |
| Theorem C | exact order of $M_C$ = formula | C = 2..130 | audit_ring |
| Lemma 14 | order of $M_C$ over each $R_f$, all irreducible f, 229 cases | odd c ≤ 33, w ≤ 4 with $\deg f\cdot2^w\le48$ | audit_local |
| Corollary 3 | | N = 2..64 | audit_ring |
| Theorem D | exact signed period L(C) | C = 3..50 | audit_ring |
| Theorem D | dense | C = 3..10 | audit_dense_periods |
| Theorem E | exact, reversed field at site 0 | C = 3..50 | audit_ring |
| Theorem E | exact, every site | C = 3..14 | audit_extra |
| Theorem E | dense | C = 3..10 | audit_dense_periods |
| Lemma 15 | S = 0 if 3 ∤ C; image = fixed space of dimension 2; vectors (x\|x); kernel = orthogonal of the fixed space | C = 3..130 | audit_ring |
| Theorem F | no $M_C^{L/p}$ equals $u^d1$ | C = 2..130 | audit_ring |
| Theorem F | $M_C^{L/2}=(1+u^{C/4}+u^{-C/4})1\ne u^{C/2}1$ | C = 4, 8, ..., 128 | audit_ring |
| Theorem G(a), (b), (c) | exact signed periods; $U^{2N}\propto Y_1\cdots Y_N$ | N = 2..50 | audit_chain |
| Theorem G(a), (b), (c) | dense | N = 2..9 | audit_dense_periods |
| Theorem G sums | (a) S = 0; (c) $Sa=\langle a,w_1\rangle w_1$ | N = 2..100 | audit_sums |
| Theorem G(d) | exact signed periods | C = 3..50 | audit_ring |
| Theorem G(d) | order of $M_g$; multiplicities $C/2$, $C/2-1$ in $\sigma$; $S\,v(X_j)=(\sigma u^j\|\sigma u^j)$; odd-C sum | C = 3..130 | audit_sums |
| Theorem G(d) | dense periods | C = 3..10 | audit_dense_periods |
| Theorem G(d) | dense $U^{2C}\propto\prod Y$ | C = 3, 5, 7 | audit_extra |

**Proofs read line by line and found correct** (apart from the gaps in (2)):
- Lemma 1: the signs at the end sites, with total field $\pi/2$ giving conjugation by Z, are right.
- Lemmas 2-6.
- Lemma 7: the existence of R from the sign character, and that R commutes with U.
- Lemma 8 and Lemma 9.
- Lemma 10: nilpotency index $2^{v+2}$ from cyclicity; Lucas gives $\binom{P}{i}$ even for $0<i<2^{v+2}$ and odd at $2^{v+2}$, because $P/2^{v+2}$ is odd; rank one; the invariant form is unique up to scalar.
- Lemma 11: $2\kappa$ site terms, $2(\kappa-1)$ bonds and 2 boundary terms make $k=4\kappa$; the product of the Z factors is the identity.
- Lemma 13 apart from G4.
- Lemma 14: Hensel step, $\mathrm{val}(\nu)$, the coprime-order product, and the cases d = 1, 3, >3 with all w.
- Lemma 15 and Lemma 16.
- Theorems B, D, E, G(a), (b), (c), (d). In G(d) both even-C cases end correctly in $-R'$.

---

## (6) What was not checked

- Statements about the content of Refs. [AVG], [SNBER], [SHG], [VT], [Sutner], [GuanHe], [RCB] (no network; PDFs not
  available to me). In particular the reading of [RCB] in item E3.
- The signed (tableau) checks stop at N = 50 and C = 50. The F2 checks reach N = 100 (Theorem A, Lemma 10) and
  C = 130. Theorem A for N = 101..128 (which the note claims) is not rerun by me; only the author's outputs cover it.
- Lemma 14 per factor only for odd $c\le33$ with $\deg f\cdot2^w\le48$.
- The LaTeX was not recompiled. The revtex4-2 path was not tested.
- The author's scripts were not rerun (as instructed); only their `*_out.txt` and README were read.
- Incident: one auditor script (`audit_local.py`) was first written by mistake into /home/claude/qe_t3 (the shell's
  start folder) by a backgrounded `cd`. It was moved to /home/claude/qe_t3_audit at once. No other file there was
  changed, but that directory's modification time changed. While moving it I saw the directory listing of
  /home/claude/qe_t3 (file names only; no file there was opened).
