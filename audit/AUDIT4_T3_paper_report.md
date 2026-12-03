# Fourth audit of T3_paper.tex (draft 7), 1 December 2026

Auditor without prior context. All computations below are my own (scripts in work/: dense.py, t9.py, t8.py, t8b.py, thm8.py, ring.py, f2.py, orders.py, weak.py, raus2.py, od.py, fact.py); suite/ was opened only after them. Line numbers refer to input/T3_paper.tex.

No text in any file read like an instruction addressed to me. The bold bracketed passage of the AI disclosure (line 900) is excluded as the brief asks.

Summary: I found no error in the new mathematics of Section 9 or in Theorem 8. Every number that I could recompute agrees with the paper. The findings below concern one false clause in the proof of Theorem 8, a broken sentence in that proof, two credit/independence statements and some wording.

## 1. Errors

**E1 (minor, false clause in a proof). Theorem 8, proof, line 766.**
"because the second neighbour of the site $1$ is its own mirror image, and likewise at the site $N$."
The reflection $\rho: j\mapsto 2N+1-j$ fixes no site, as the same sentence says (line 766). The second neighbour of site 1 on the ring is site $2N$ (that is, site 0). It is the mirror image *of site 1*, not of itself. The argument needs $x_{2N}=x_1$, and that holds. Only the clause is wrong.
Suggested wording: "because the second neighbour of the site $1$, the site $2N$, is the mirror image of the site $1$, so that its entry equals $x_1$ and cancels it; likewise the site $N+1$ is the mirror image of the site $N$."

No other errors found. In particular, Lemma 17, Theorem 9 (both forms), Remark 4, Theorem 10, Theorem 8, Eq. (4) and Eq. (g0) all check out on my computations (Part 6).

## 2. Unsupported statements

**U1. "For $g=0$ the statement of Theorem 7(a) is contained in a result of Raussendorf" (line 236), and "For $g=0$ Theorem~7(a) is therefore contained in that result" (line 385).**
Theorem 7(a) claims that the period is exactly $2(N+1)$. Raussendorf's Eq. (3), $T^{N+1}=R$ (as recorded in input/QUOTED_web_sources.md, item 3), gives two things: $U_F^{2(N+1)}$ is a scalar, and $U_F^{N+1}$ is not. It does not give minimality. The least $n$ with $U_F^n$ scalar divides $2(N+1)$ without dividing $N+1$, and that leaves values below $2(N+1)$: for $N+1=3$, $n=2$ is not excluded. Minimality needs the order $2(N+1)$ of the matrix $M_0$, which comes from the proof of Theorem 7(a), not from Raussendorf. I checked $T^{N+1}=R$ exactly (no phase) for $N=2..8$, and $U_F^{2(N+1)}=(-i)^{(N+1)^2}$ with period exactly $2(N+1)$ for $N=2..8$. So the claims are right; only "contained in" overstates the source.
Suggested wording (line 385): "For $g=0$ that result gives $U_F^{2(N+1)}=(-i)^{(N+1)^2}$, and with the order $2(N+1)$ of the matrix (proof of Theorem~7(a)) the period $2(N+1)$." Line 236: "For $g=0$ the statement of Theorem 7(a) follows also from a result of Raussendorf together with the order of the matrix."

**U2. The AI disclosure (line 901) and Section 10 (line 868) do not say where Theorems 8 and 9 came from.**
input/SUGGEST1_T3_paper_report.md, items A1 and A3, is the report of the second agent. It states the phase rule of Theorem 9 in both of its forms (with the Jacobi symbol), the period $2L(2N)$ / $L(2N)$ of Theorem 8, and the free-end values 24, 12, 48. The disclosure credits that agent only with finding Refs. [MOW] and [Raussendorf], "asked for a critical reading of a draft". The brief and the file header both say the agent was asked for *suggestions*.
Section 10 then calls that agent's 54 phases a check by "a second AI agent, which had no knowledge of the proofs". This is literally true. But the same agent's data are the data from which it conjectured the formula (SUGGEST1 A1, item 4: "gamma computed for 54 values ... Both closed forms agree"). The check is therefore not independent of the statement, only of the proof.
Suggested addition to the disclosure: "The statements of Theorems 8 and 9 were first proposed, with numerical evidence, by the second agent; the proofs were written afterwards." Suggested change in Section 10: "...by the program of the second agent that first proposed the formula; its phases were computed by exact sums of Gauss type, independently of the proofs."

**U3. "Before each group of computations the expected outcome was written down and dated; the prediction files are in the same archive" (lines 862-863); the data availability statement says the same (line 892).**
For the checks of Section 9 and Theorem 8 (tags [PW1]-[PW5], [PX7a]-[PX7f] in suite/facts3w_phase_gate_out.txt and facts3x_suggest_gate_out.txt), the scripts say the predictions are in "board, Entry 6, sections 11, 16 and 17" (facts3w_phase_gate.py line 24, facts3x_suggest_gate.py line 24). That board is not among the files in suite/, and none of the four prediction files in suite/ contains these tags. I cannot confirm from the files that these predictions are in the archive. If the board is not deposited, say so, or deposit it.

## 3. Inconsistencies

**I1. Suite labels versus paper numbering.** suite/facts3x_suggest_gate_out.txt, line 26, says "the phases ... against Theorem 8". In draft 7 the phase theorem is Theorem 9, and Theorem 8 is the chain without boundary fields. The supplement uses \ref and is correct; only the stored output carries the old number. This is harmless, but a reader who matches the supplement to the outputs will be misled. Relabel before deposit.

No other numbering problem: the compiled text has no "??". Theorems 1-10, Lemma 17, Remarks 1-4 and Eqs. are cited consistently in the paper and the supplement. The supplement's bibliography is in the same order as the paper's, so the reference numbers agree.

## 4. Gaps in proofs

**G1. Theorem 8, proof, "Signs", line 774.**
"If $3\nmid N$ the string $R$ of Lemma~11 has a fixed vector, so it is a multiple of the identity". As written, this does not follow. Every string $R$ has a fixed vector, its own. The missing line is that $M'$ has no nonzero fixed vector when $3\nmid N$, which the preceding paragraph "Fixed vectors" proves.
Suggested wording: "If $3\nmid N$ the matrix $M'$ has no fixed vector other than zero; the vector of the string $R$ of Lemma~11 is fixed, so $R$ is a multiple of the identity and the period is $L(2N)$."

**G2 (small). Theorem 8, proof, "Order", lines 766-770: the closure of the invariant subspace under $M_{2N}$ is not stated.**
"So $M'$ is the restriction of $M_{2N}$ to the vectors ... with $\rho x=x$, $\rho z=z$." This uses the fact that $M_{2N}$ maps that subspace into itself. The reason is that its entries $1+u+u^{-1}$ lie in $\F[s]$ and commute with $\rho$. The text gives this only later (line 770), for a different purpose. Suggested addition after line 767: "Since $\rho(fx)=f\,\rho(x)$ for $f\in\F[s]$, the matrix $M_{2N}$ maps these vectors to themselves."

**G3 (small). Lemma 17, line 807: the proof does not say where the trace lies.**
"Since $\operatorname{tr}V=a'+b'i$ with rational $a'$ and $b'$". The line needed is: "because the entries of $V$ lie in $\mathbb{Z}[i,\frac12]\subset\mathbb{Q}(i)\subset\mathbb{Q}(\zeta_{4T})$, and $\sigma_n$ restricted to $\mathbb{Q}(i)$ sends $i$ to $i^n$." The statement is right; the clause is only implicit.

## 5. Language

**L1. Line 766:** "the second neighbour of the site 1" is unclear and states the mirror relation wrongly; see E1.

**L2. Line 774:** a broken sentence; see G1.

**L3. Line 800, Lemma 17:** the lemma uses $T$ for the exponent and $V^{T}$. In the same section $T$ is also $\Trec$ (line 831), and in Section 7 it is $1+u+u^{-1}$ (line 624). Within Section 9 the uses agree. Consider $n_0$ or $m$ in Lemma 17 to avoid $V^T$ being read as a transpose.

**L4. Line 788:** "$\exp(-i\frac{\pi}{4}P)=\omega\,G_P$" uses $P$ for a Pauli string, while $P$ is the order of $M$ throughout. A different letter, such as $\Pi$ or $p$, would avoid the clash.

**Author's rules (no finding).** I found no sentence of running text that begins with a symbol in the new Sections 8 (end) and 9. No em-dashes. None of the banned words occur (searched: hot, churning, parked, kin, practical teeth, does not move, genuinely, honestly, straightforward). No section heading carries a person's name.

## 6. Checked and found right

**Theorem 9 (phase on the chain).**
- Dense $U_F$ for $N=2..11$ (my code):
  - $\Trec=8,12,10,48,18,24,56,60,62,96$;
  - $U_F^{\Trec}=1,1,i,1,i,1,1,1,i,1$.
- Eq. (phase) and the Jacobi form agree at every $N$, including $N=6$ ($6\mid N$, $\epsilon=1$).
- The count $3N+1$ of factors is right.
- The trace formula Eq. (trV) equals the dense trace for $N=2..8$.
- $\operatorname{tr}\mathsf t=-1$ and $\det\mathsf t=1$.
- The trace values $-1+i,\,-i,\,1$ are right.
- The residues of $\Trec$ modulo 4 and 8 follow from Theorem 1 as the proof says. I also checked the edge cases:
  - $N=2$: $e=2$, $T=8$;
  - $N=3$: $q=1$, $e=v=2$;
  - $q=1$ in general: $N+1\ge4$.
- The reciprocity step $(\frac{3}{N+1})=(-1)^{N/2}(\frac{N+1}{3})$ is right.
- $\omega^{(3N+1)T}=(-1)^{N/2}i^{T/2}$ for even $N$ and odd $T/2$ is right.
- Lemma 17 is right:
  - $|a|^2=4^k$ in $\mathbb{Z}[i]$ forces $a=$ unit $\cdot(1+i)^{2k}$;
  - $T+1$ (even $T$) and $T+2$ (odd $T$) are prime to $4T$;
  - the four conclusions are right.
- The sentence after the proof is right:
  - the least $n$ with $U_F^n=1$ is $\Trec$ or $4\Trec$;
  - the nine phases are right;
  - the first $-i$ is at $N=16$ (by hand from Table 1: $N=4,6,10,12$ give $i$, $N=16$ gives $-i$);
  - $85 = 63$ (odd $N$) $+ 22$ ($N\equiv2 \bmod 6$);
  - with my own $o(d)$ for all odd $d\le129$ (computed in fields $\mathbb{F}_{2^{2k}}$, work/od.py, work/counts.py) and the formula of Theorem 9, the counts are $85$, $28$ ($i$) and $14$ ($-i$), the first $-i$ at $N=16$, as stated; the sizes with $-i$ are $16,24,40,42,48,54,64,76,88,90,96,108,118,126$.

**Remark 4.**
- $\sum_p pBp^{-1}=2^N\operatorname{tr}B$ gives $|\operatorname{tr}U|^2=\sum_{p\ \mathrm{fixed}}s(p)$; my derivation agrees.
- $|{-1+i}|^2=2$ gives $\varepsilon=+1$.

**Theorem 10 (phase on the ring).**
- Dense $U_C$ for $C=3..10$: $U_C^{L(C)}$ equals $\omega^{3CL(C)}$ at every $C$, including the odd-$L$ cases $C=5,7$.
- $\operatorname{tr}V_C=2$ or $-1$ is right.
- $\operatorname{tr}V_C^2$ equals $2(-1)^C+2\cos(\pi C/3)$ (dense and by $\mathsf t_2^C$).
- The characteristic polynomial of $\mathsf t_2$ is $\lambda^4+\lambda^3+\lambda+1=(\lambda+1)^2(\lambda^2-\lambda+1)$.
- "$L$ odd iff $C$ odd and prime to 3" follows from Eq. (C) for $C\ge3$. It fails at $C=2$ ($L=3$), which the theorem excludes.

**Theorem 8 (chain without boundary fields).**
- The order of $M'$ equals $L(2N)$ for $N=2..20$ (brute force over $\F$). $L(C)$ was computed by brute force for $C=2..40$ and agrees with Table 2.
- Dense periods with signs for $N=2..10$ are $6,24,12,30,48,18,24,168,60$, as stated (line 782).
- Proof steps checked:
  - the basis of $\F[s]$ ($\dim N$, $u^N+u^{-N}=0$);
  - injectivity of $1+u$;
  - the invariant vectors $(1+u)\F[s]$;
  - the fixed vectors $x_j=1$ iff $j\not\equiv2 \pmod 3$, nonzero iff $3\mid N$;
  - the sign count ($2\kappa$ site terms, $2\kappa$ bonds, product is the identity);
  - the nonvanishing of the sum over a period, via the reduction in Lemma 16 with $w\ge1$ since $C=2N$ is even.

**Eq. (4) and Eq. (g0).**
- Eq. (4) (circuit form) holds on dense matrices for $N=2..7$; Eq. (g0) for $N=2..8$.
- Raussendorf's $T=(\mathrm{CZ})(\mathsf H)$: $T^{N+1}$ equals the reflection exactly for $N=2..8$.
- For $g=\pi/2$, $U^{N+1}$ is a scalar times the reflection for even $N$ and not for odd $N\ge3$, as line 386 says.

**Remark 2.** $\Trec=2W$, with $W$ the weak period computed from its definition, for $N=2..29$. The algebra $M^{-1}=M+\hat B$ and $M^{-n}=M^n+\pi_n(\hat B)\hat B$ is right.

**Remark 3.**
- $L(2^wc)=2^wL(c)$ and $L(2^w)=3\cdot2^{w-1}$ hold for all $C\le40$.
- The ratios $3/2, 2, 3, 9/7, 34$ are right.
- $108086391056891901/121\approx8.9\cdot10^{14}$ is consistent with Sec. 3.

**Figures of Secs. 1 to 3 from my own $o(d)$.**
- $L(C)>12C$ at $94$ of the $128$ sizes $3..130$, first at $C=15$ ($510$); the largest is $108086391056891901$ at $C=121$.
- $\Trec(63)=192$, $\Trec(127)=384$, $\Trec(100)=2251799813685250$.
- $L(47)=25165821$, $L(49)=2097153$, $\Trec(39)=240$, $\Trec(40)=2097150$.
- My formula values of $L(C)$ agree with brute force for $C\le40$, and my $P(N)$ with brute force for $N\le29$.

**Method paragraph of the introduction.** The four sentences on fixed strings and translation are right: the fixed strings for $3\mid C$ are not invariant under translation.

**Sutner 2000 (page images p. 66 and p. 69).**
- Formula (6) prints $2^k\cdot3$ for $p=1$. From the definitions, the weak period of $P_{2^k-1}$ is $3\cdot2^{k-1}$ ($N=3$: 6; $N=7$: 12; $N=15$: 24) and the period is $3\cdot2^k$. So the paper's remark (lines 316-317) is right and fair: Sutner's own introduction (p. 52) has $3\cdot2^{k-1}$.
- Formula (7) at $m=2^k$, $k\ge2$: Sutner gives $\mathrm{wper}=3\cdot2^{k-1}$ and, since $2^k\equiv2,4 \pmod 6$, $\mathrm{per}=3\cdot2^k$. By brute force the period is $3\cdot2^{k-1}$ (6, 12, 24, 48 at 4, 8, 16, 32) and the weak period is $3\cdot2^{k-2}$ (3, 6, 12, 24). The paper's statement (lines 327-328) is right.
- At $m=3,5,6,7,9,10,12,14$, formula (7) with $D=\lcm o(d)$ agrees with the brute-force periods.
- Theorem 5.2 ("per = wper iff $3\mid m+1$"), Corollary 5.3 and Prop. 5.2 are quoted correctly.

**Barua-Ramakrishnan, Corollary 4.7 (page image p. 364).** The quotation is correct ("least positive integer $n\ge m$", $\sigma^+$ on $P_{m,n}$), and $n+1=3\cdot2^{k-1}$.

**Martin-Odlyzko-Wolfram.** The 28 numbers of the record equal my brute-force $L(3)$ to $L(30)$. The paper says no more than the record supports.

**Other sources.**
- AVG: the self-dual sentence of the introduction matches AVG p. 7: "The choices $J=h=\pi/4$ place the bulk circuit at the self-dual point". The characteristic polynomial (24) of $U_F$ at $N=4$ and $U_F^{10}=i$ are confirmed densely.
- AVDG: Theorem 2.2 is quoted correctly.
- VK: "$t_{\rm rec}=12L$ at least for system sizes $L=2^n$" is in both versions.
- SNBER: "wildly fluctuating", "difficult" are there.
- SHG: the definition of $\tau(m)$ with a shift is there, and the bound $3m/2$ is attributed to Ref. [70] (= SNBER).
- PNB: Lemma 1 is there.
- The PNB example equals $\mathsf c M_C\mathsf c^{-1}$ and $M_{\rm SDKI}=\mathsf bM_C\mathsf b^{-1}$; both were computed by hand.

**Section 10 and supplement against suite/.**
- Dense phases: $N=2..17$ (facts3v_a), 18, 19, 21 (b), 20 and 23 (c), $C=3..16$ (ring) match "$N\le21$, $N=23$, $C\le16$".
- facts3w W1-W5 cover the stated ranges: traces for $N\le128$, $C\le130$; dense Lemma 17 for $N\le8$, $C\le8$.
- facts3x X7 covers Theorem 8: order to $N=65$, signs to $N=64$, invariant vectors to 40, sum over a period to 30, as the supplement states.
- facts3x X1-X5: MOW, Raussendorf to $N=64$, Eq. (4) for $N=2..7$, 54 phases.
- facts3w W3f gives $(85,28,14,16)$.
- All PASS.

## 7. Not checked

- Theorem 10 densely beyond $C=10$, and Theorem 9 densely beyond $N=11$ (the suite covers more).
- Theorems 5, 6, 7(c,d), Corollaries 2, 4 and Lemma 16 beyond their use in Theorem 8.
- Sources not opened beyond the passages named in Part 6: GUWZ, G, SVW (equation numbers 17, 9), Zaidenberg Figure 1 and Prop. 1.15, HMP, Sutner 2001, VT, RCB, SNBER Table 1 at circumferences 42-48.
- The reference list entries against the first pages of the PDFs.
