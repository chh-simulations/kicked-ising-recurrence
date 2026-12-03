#!/usr/bin/env python3
r"""
patch_T3_proofs_v2.py   (quantum-emergence session, topic T3, 1 December 2026)

Version 2 of paper/T3_proofs.tex from version 1 (the audited file, md5
a3dfcbdc5ca78e22af0ed08e28f72618) by replacements that must each match the stated number of times
(once unless a count is given).  Every change carries the label of the audit finding it answers
(E, G, S, F as in AUDIT_T3_proofs_outcomes.md) or the label NEW for the corollary added after the
audit.  The list of changes is written to changes_v1_to_v2.txt.

Usage:  python3 patch_T3_proofs_v2.py        (reads T3_proofs_v1.tex, writes T3_proofs.tex)
"""
import hashlib
import sys

SRC, DST, LOG = "T3_proofs_v1.tex", "T3_proofs.tex", "changes_v1_to_v2.txt"
V1_MD5 = "a3dfcbdc5ca78e22af0ed08e28f72618"

P = []          # (label, old, new, count)


def ch(label, old, new, count=1):
    P.append((label, old, new, count))


# ---------------------------------------------------------------- header, abstract
ch("header", r"""% T3_proofs.tex   (quantum-emergence session, topic T3, 1 December 2026)
% Proofs of statements A to G of the T3 board.""",
   r"""% T3_proofs.tex   (quantum-emergence session, topic T3, 1 December 2026), version 2
% Made from version 1 by patch_T3_proofs_v2.py after the independent audit of 1 December 2026.
% Proofs of statements A to G of the T3 board.""")
ch("S3.1 S3.4 abstract", r"""\newcommand{\abstracttext}{Working note. It gives proofs of statements A to G of the T3 board: the""",
   r"""\newcommand{\abstracttext}{Working note, version 2. It gives proofs of Theorems A to G (statements A to G of the project record): the""")
ch("S3.1 abstract", r"""Each statement has been checked by exact computation on the range given in Sec.~\ref{sec:checks}.
The note has had no independent audit.}""",
   r"""Each theorem and corollary has been checked by exact computation on the ranges given in Sec.~\ref{sec:checks}.
An independent audit of version 1 found no mathematical error; its findings on notation, ranges and gaps are incorporated here.
Corollary~\ref{cor:general} was added after the audit and has not been audited.}""")

# ---------------------------------------------------------------- Section 1
ch("F Omega defined early", r"""Throughout, $A$ is the adjacency matrix of the path on $N$ vertices over $\F$, the identity matrix is written $1$,
and""",
   r"""Throughout, $A$ is the adjacency matrix of the path on $N$ vertices over $\F$, the identity matrix is written $1$, the all-ones vector is written $\Omega$,
and""")
ch("G2 empty lcm", r"""where $e=v+2$ if $3\mid q$; $e=v+1$ if $q>1$ and $3\nmid q$; and $e=v$ if $q=1$.""",
   r"""where $e=v+2$ if $3\mid q$; $e=v+1$ if $q>1$ and $3\nmid q$; and $e=v$ if $q=1$. The least common multiple of an empty set is $1$.""")
ch("E1 phase", r"""Then $U^{P}=cR$ with $c$ a phase and $R$ a Pauli string
that commutes with $U$;""", r"""Then $U^{P}=\gamma R$ with $\gamma$ a phase and $R$ a Pauli string
that commutes with $U$;""")
ch("G10 Theorem B(iii)", r"""\item[(iii)] for $U=U_F$ one has $\varepsilon=+1$.""",
   r"""\item[(iii)] if $3$ divides $N+1$ and $U=U_F$, then $\varepsilon=+1$.""")
ch("E4 range C = 2", r"""and let $L(C)$ be its order.""",
   r"""and let $L(C)$ be its order. For $C=2$ the matrix $M_C$ is defined by Eq.~\eqref{eq:MC} alone, and no ring model is attached to it.""")
ch("E1 shift exponent, Theorem F", r"""For $C\ge 2$ and $0<n<L(C)$ the matrix $M_C^{\,n}$ is not of the form $u^d\,1$. Hence the least $n$ with $M_C^{\,n}=u^d\,1$ for some $d$,""",
   r"""For $C\ge 2$ and $0<n<L(C)$ the matrix $M_C^{\,n}$ is not of the form $u^r\,1$. Hence the least $n$ with $M_C^{\,n}=u^r\,1$ for some $r$,""")

# ---------------------------------------------------------------- Section 3
ch("S3.3 attribution to Sutner", r"""This lemma and the identities of the next one are known~\cite{Sutner,VT}; the proofs are short and are given for completeness.""",
   r"""This lemma and the factorisation (d) of the next one are in Ref.~\cite{VT} in an equivalent form, credited there in part to Ref.~\cite{Sutner}; the proofs are short and are given for completeness.""")
ch("F Lemma 3 items", r"""Consequently: (a) $\pi_{2n}=x\,\pi_n^2$; (b) for odd $q$, $\pi_q=g_q^2$ with $g_q$ squarefree of degree $(q-1)/2$, $g_q(0)=1$,
whose roots are the elements $\eta+\eta^{-1}$ with $\eta^q=1$, $\eta\neq 1$; (c) $g_q(1)=0$ exactly when $3$ divides $q$; (d) for $N+1=2^vq$,""",
   r"""Consequently: (a) the identity $\pi_{2n}=x\,\pi_n^2$ holds; (b) for odd $q$, $\pi_q=g_q^2$ with $g_q$ squarefree of degree $(q-1)/2$, $g_q(0)=1$,
whose roots are the elements $\eta+\eta^{-1}$ with $\eta^q=1$, $\eta\neq 1$; (c) the value $g_q(1)$ is $0$ exactly when $3$ divides $q$; (d) for $N+1=2^vq$,""")
ch("E1 Lemma 6 letter", r"""The least $n\ge1$ with $f\mid l^n-1$ is $2^t e$, where $e$ is the least common multiple of the multiplicative orders of the roots of $f$ and $t$ is the least integer with $2^t\ge\max_i b_i$.""",
   r"""The least $n\ge1$ with $f\mid l^n-1$ is $2^t\rho$, where $\rho$ is the least common multiple of the multiplicative orders of the roots of $f$ and $t$ is the least integer with $2^t\ge\max_i b_i$.""")
ch("E2 G1 Corollary 1", r"""For a fixed odd $q$ the ratio $P(N)/(N+1)$ is the same for all $N+1=2^vq$ with $v\ge1$. With Theorem~\ref{thm:B}:
$\Trec=3(N+1)$ for $N+1=2^v$, $v\ge2$; $\Trec=8(N+1)$ for $N+1=3\cdot2^v$; $\Trec=6(N+1)$ for $N+1=5\cdot2^v$; $\Trec=\tfrac{18}{7}(N+1)$ for $N+1=7\cdot 2^v$; the last three for $v\ge1$.
\end{cor}""",
   r"""For a fixed odd $q$ the ratio $P(N)/(N+1)$ is the same for all $N\ge2$ with $N+1=2^vq$ and $v\ge1$. With Theorem~\ref{thm:B}, the recurrence period is $3(N+1)$ for $N+1=2^v$ with $v\ge2$,
and for $v\ge1$ it is $8(N+1)$ for $N+1=3\cdot2^v$, $6(N+1)$ for $N+1=5\cdot2^v$, and $\tfrac{18}{7}(N+1)$ for $N+1=7\cdot 2^v$.
\end{cor}
\begin{proof}
For $v\ge1$ the exponent $e$ of \eqref{eq:A} is $v$ plus a number that depends on $q$ only, and the least common multiple contains $3$ and depends on $q$ only.
For $q=1$ this gives $P=3\cdot2^v$; for $q=3$, $P=3\cdot2^{v+2}$, and the period is $2P$; for $q=5$ and $q=7$, $P=2^{v+1}\lcm(3,o(q))$ with $o(5)=5$ and $o(7)=9$,
found by computation in the fields with $2^4$ and $2^6$ elements.
\end{proof}""")

# ---------------------------------------------------------------- Section 4
ch("E1 phase, Lemma 7", r"""Then $U^P=cR$ with $c$ a phase and $R$ a Pauli string, $URU^{-1}=R$, and the vector of $R$ is fixed by $M_U$.""",
   r"""Then $U^P=\gamma R$ with $\gamma$ a phase and $R$ a Pauli string, $URU^{-1}=R$, and the vector of $R$ is fixed by $M_U$.""")
ch("E1 phase, Lemma 7 proof", r"""Then $R=c^{-1}U^P$ commutes with $U$. If $U^n$ is a multiple of the identity then $M_U^n=1$, so $P\mid n$; and $U^{2P}=c^2R^2$ is a multiple of the identity.""",
   r"""Then $R=\gamma^{-1}U^P$ commutes with $U$. If $U^n$ is a multiple of the identity then $M_U^n=1$, so $P\mid n$; and $U^{2P}=\gamma^2R^2$ is a multiple of the identity.""")
ch("F vector of Q", r"""If $3\mid N+1$ it is spanned by $w=(\mathsf u\,|\,\mathsf u)$, where $\mathsf u_j=1$ exactly when $3\nmid j$; $w$ is the vector of $Q$.""",
   r"""If $3\mid N+1$ it is spanned by the vector $\mathsf q=(\mathsf u\,|\,\mathsf u)$ of $Q$, where $\mathsf u_j=1$ exactly when $3\nmid j$.""")
ch("F vector of Q", r"""If $3\mid N+1$ then $Sa=\langle a,w\rangle\,w$ for all $a$.""", r"""If $3\mid N+1$ then $Sa=\langle a,\mathsf q\rangle\,\mathsf q$ for all $a$.""")
ch("F vector of Q", r"""So $S$ has rank one with image spanned by $w$, and $Sa=\varphi(a)w$ for a nonzero linear form $\varphi$ with $\varphi\circ M=\varphi$. The form $a\mapsto\langle a,w\rangle$ is nonzero and invariant, because $M$ preserves $\langle\cdot,\cdot\rangle$ and $Mw=w$.""",
   r"""So $S$ has rank one with image spanned by $\mathsf q$, and $Sa=\varphi(a)\mathsf q$ for a nonzero linear form $\varphi$ with $\varphi\circ M=\varphi$. The form $a\mapsto\langle a,\mathsf q\rangle$ is nonzero and invariant, because $M$ preserves $\langle\cdot,\cdot\rangle$ and $M\mathsf q=\mathsf q$.""")
ch("F letters in Lemma 11", r"""Write $H=\frac{\pi}{4}\sum_T Z_T$, the sum running over the $N-1$ bonds, the $N$ sites, and once more over the sites $1$ and $N$; here $Z_T$ is the product of $Z$ over the set $T$.
A factor $e^{-i\frac{\pi}{4}Z_T}$ fixes $Q$ if $Z_T$ commutes with $Q$ and sends $Q$ to $-iZ_TQ$ if it anticommutes. So $e^{-iH}Qe^{iH}=(-i)^{k}\bigl(\prod Z_T\bigr)Q$, the product over the $k$ terms that anticommute with $Q$.""",
   r"""Write $H=\frac{\pi}{4}\sum_I Z_I$, the sum running over the $N-1$ bonds, the $N$ sites, and once more over the sites $1$ and $N$; here $Z_I$ is the product of $Z$ over the set $I$.
A factor $e^{-i\frac{\pi}{4}Z_I}$ fixes $Q$ if $Z_I$ commutes with $Q$ and sends $Q$ to $-iZ_IQ$ if it anticommutes. So $e^{-iH}Qe^{iH}=(-i)^{n_Q}\bigl(\prod Z_I\bigr)Q$, the product over the $n_Q$ terms that anticommute with $Q$.""")
ch("F letters in Lemma 11", r"""Both boundary terms anticommute. So $k=4\kappa$ and $(-i)^k=1$.""", r"""Both boundary terms anticommute. So $n_Q=4\kappa$ and $(-i)^{n_Q}=1$.""")
ch("F letters in Lemma 11", r"""With the two boundary terms and the site terms the product of all $Z_T$ is the identity.""", r"""With the two boundary terms and the site terms the product of all $Z_I$ is the identity.""")
ch("F vector of Q", r"""(ii) Since $Mw=w$, $UQU^{-1}=\varepsilon Q$. The vector of $R$ is $0$ or $w$.""", r"""(ii) Since $M\mathsf q=\mathsf q$, $UQU^{-1}=\varepsilon Q$. The vector of $R$ is $0$ or $\mathsf q$.""")
ch("F vector of Q", r"""$V^P=p'U^P$ with $v(p')=\langle v(p),w\rangle w=w$; so $V^P$ is a phase times $QR$.""", r"""$V^P=p'U^P$ with $v(p')=\langle v(p),\mathsf q\rangle\mathsf q=\mathsf q$; so $V^P$ is a phase times $QR$.""")

# ---------------------------------------------------------------- Section 5
ch("F on-site matrix; NEW circuit of Ref. VK", r"""The matrix $M_{\mathrm{SDKI}}$ of Ref.~\cite{SHG}, Eq.~(59), equals $sM_Cs^{-1}$ with $s=\begin{pmatrix}1&0\\1&1\end{pmatrix}$ and has the same order.""",
   r"""The matrix $M_{\mathrm{SDKI}}$ of Ref.~\cite{SHG}, Eq.~(59), is
\begin{equation}
M_{\mathrm{SDKI}}=\mathsf b\,M_C\,\mathsf b^{-1},\qquad \mathsf b=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\label{eq:sdki}
\end{equation}
and has the same order. It is the matrix of the circuit of Ref.~\cite{VK}, Eq.~(33).""")
ch("F clause", r"""Let $k=\F[u]/(f)$ and let $d$ be the order of the roots of $f$; $d$ divides $c$.""", r"""Let $k=\F[u]/(f)$ and let $d$ be the order of the roots of $f$; the order $d$ divides $c$.""")
ch("F letter in Lemma 13", r"\epsilon", r"\beta", 5)
ch("G4 Lemma 13", r"""Put $\delta=u\zeta^{-1}-1$. Then $\beta=(1+\delta)^c-1=\delta\cdot(\text{unit})$ because $c$ is odd.""",
   r"""Put $\delta=u\zeta^{-1}-1$. Then $\beta=(1+\delta)^c-1=\delta\cdot(\text{unit})$ because $c$ is odd.
The map from $k[X]/(X^{2^w})$ to $R_f$ that sends $X$ to $\delta$ is onto because $u=\zeta(1+\delta)$, and both sides have dimension $2^w\deg f$ over $\F$.""")
ch("G3 Lemma 14, d = 3, w = 0", r"""which vanishes exactly when $2^t\ge2^w$. So $M_C^{2^{w+1}}=1\neq M_C^{2^w}$.""",
   r"""which vanishes exactly when $2^t\ge2^w$. So $M_C^{2^{w+1}}=1$, and $M_C^{2^w}\neq1$: for $w\ge1$ by the same identity with $t=w-1$, and for $w=0$ because $M_C=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ there.""")
ch("G5 Theorem C", r"""their roots run over all roots of unity of order $d$, and the least common multiple of the orders of the corresponding $\lambda_0$ is $o(d)$.""",
   r"""their roots run over all roots of unity of order $d$, and the least common multiple of the orders of the corresponding $\lambda_0$ is $o(d)$:
the Frobenius map and inversion preserve orders, so every root of unity of order $d$ gives the order found for the root chosen in its factor.""")
ch("E1 phase, Theorem D; NEW corollary", r"""The matrix is given by Lemma~\ref{lem:ringstep}. By Lemma~\ref{lem:residue}, $U_C^{L}=cR$ with $L=L(C)$. The operator $U_C$ commutes with the translation by one site, hence so does $R$, and the vector $(x|z)$ of $R$ is invariant under translation: $x$ and $z$ are $0$ or the all-ones vector $\Omega$.
It is fixed by $M_C$, so $z=x$ and $(1+u+u^{-1})x=0$. But $(1+u+u^{-1})\Omega=\Omega$. So $R$ is a multiple of the identity.
\end{proof}""",
   r"""The matrix is given by Lemma~\ref{lem:ringstep}. By Lemma~\ref{lem:residue}, $U_C^{L}=\gamma R$ with $L=L(C)$. The operator $U_C$ commutes with the translation by one site, hence so does $R$, and the vector $(x|z)$ of $R$ is invariant under translation: $x$ and $z$ are $0$ or the all-ones vector $\Omega$.
It is fixed by $M_C$, so $z=x$ and $(1+u+u^{-1})x=0$. But $(1+u+u^{-1})\Omega=\Omega$. So $R$ is a multiple of the identity.
\end{proof}

The proof uses the matrix and the invariance under translation only.
\begin{cor}\label{cor:general}
Let $C\ge3$, and let $U$ be a Clifford unitary on the ring that commutes with the translation by one site and whose matrix is $\mathsf a\,M_C\,\mathsf a^{-1}$ for an invertible $2\times2$ matrix $\mathsf a$ over $R_C$.
Then $U^{L(C)}$ is a multiple of the identity, and the recurrence period of $U$ is $L(C)$.
\end{cor}
\begin{proof}
The matrix of $U$ has the order $L(C)$. The vector $\mathsf r$ of the string $R$ of Lemma~\ref{lem:residue} is invariant under translation, so both its components are $0$ or $\Omega$; then the same holds for $\mathsf a^{-1}\mathsf r$, because the product of an element of $R_C$ and $\Omega$ is $0$ or $\Omega$.
The vector $\mathsf a^{-1}\mathsf r$ is fixed by $M_C$, hence zero as in the proof of Theorem~\ref{thm:D}.
\end{proof}
By \eqref{eq:sdki} this applies to the circuit of Ref.~\cite{VK}, Eq.~(33), on a ring of $C$ sites: its recurrence period is $L(C)$ for every $C\ge3$, for example $3C/2$ when $C$ is a power of two.
Theorem~1 of Ref.~\cite{VK} gives the bound $12C$ for powers of two.""")
ch("E1 G6 Theorem F proof", r"""Suppose $M_C^{\,n}=u^d\,1$ with $0<n<L$. Determinants give $u^{2d}=1$, so $C$ is even and $d=C/2$; then $M_C^{2n}=1$ and $n=L/2$. Consider the factor $R_f$ with $f=u+1$, where $u=1+\delta$ and $u^{C/2}=(1+\delta)^{c2^{w-1}}=1+\delta^{2^{w-1}}\ne1$.""",
   r"""Suppose $M_C^{\,n}=u^r\,1$ with $0<n<L$ and $0\le r<C$. Determinants give $u^{2r}=1$, so $r=0$ or $r=C/2$. The first is excluded because $n<L$. So $C$ is even, $r=C/2$, $M_C^{2n}=1$ and $n=L/2$; in particular $L$ is even.
Consider the factor $R_f$ with $f=u+1$, where $u=1+\delta$ and $u^{C/2}=(1+\delta)^{c2^{w-1}}=1+\delta^{2^{w-1}}\ne1$.""")
ch("G6 Theorem F proof", r"""If $c=1$, then $L=3\cdot2^{w-1}$ and $w\ge2$. In the notation of Lemma~\ref{lem:localorders}, $\nu=\delta^2+\delta^3+(\text{terms of degree}\ge4)$ for both roots by \eqref{eq:nu}, and""",
   r"""If $c=1$, then $L=3\cdot2^{w-1}$, which is even only for $w\ge2$. With $\lambda=\lambda_0(1+\nu)$ as in the proof of Lemma~\ref{lem:localorders}, \eqref{eq:nu} gives $\nu=\delta^2+\delta^3+(\text{terms of degree}\ge4)$;
the other eigenvalue is $\lambda^{-1}=\lambda_0^{-1}(1+\nu')$ with $\nu'=\nu+\nu^2+\cdots$, which has the same terms of degree $2$ and $3$. For both,""")

# ---------------------------------------------------------------- Section 6
ch("G8 rule for the matrix", r"""The computation of Lemma~\ref{lem:step} gives in general the matrix""", r"""For $J=h=\pi/4$ the computation of Lemma~\ref{lem:step} gives the matrix""")
ch("G8 rule for the matrix", r"""and for a site with one neighbour and even $m_j$, and $D_{jj}=0$ otherwise.""",
   r"""and for a site with one neighbour and even $m_j$, and $D_{jj}=0$ otherwise. On a ring every site has two neighbours.""")
ch("E1 phase, Lemma 16", r"""Let $U$ be Clifford with matrix $M_U$ of order $P$ and $U^P=cR$.""", r"""Let $U$ be Clifford with matrix $M_U$ of order $P$ and $U^P=\gamma R$.""")
ch("G7 cyclicity of B_1", r"""The matrix $B_1$ is cyclic, so as in Lemma~\ref{lem:cyclic} $M_1$ is cyclic""", r"""The matrix $B_1$ is cyclic by the argument of Lemma~\ref{lem:path}, so as in Lemma~\ref{lem:cyclic} $M_1$ is cyclic""")
ch("F vector of the parity string", r"""As in Lemma~\ref{lem:S} the sum over a period is $a\mapsto\langle a,w_1\rangle w_1$,
where $w_1=(\Omega|\Omega)$ spans the fixed space ($B_1x=0$ forces $x$ constant); $w_1$ is the vector of $\Pi=Y_1\cdots Y_N$.""",
   r"""As in Lemma~\ref{lem:S} the sum over a period is $a\mapsto\langle a,\mathsf q_1\rangle\mathsf q_1$,
where the vector $\mathsf q_1=(\Omega|\Omega)$ of $\Pi=Y_1\cdots Y_N$ spans the fixed space ($B_1x=0$ forces $x$ constant).""")
ch("G9 coefficients c_k", r"""One has $M_g^k=c_kM_g+c_{k-1}$ with $c_k=\sum_{i=0}^{k-1}u^{k-1-2i}$ and $c_{-1}=1$.""",
   r"""For $k\ge1$ one has $M_g^k=c_kM_g+c_{k-1}$ with $c_0=0$ and $c_k=\sum_{i=0}^{k-1}u^{k-1-2i}$.""")
ch("F sums of even and odd powers", r"""So $\sigma=E$, the sum of the even powers of $u$, if $C\equiv2\pmod4$, and $\sigma=uE$ if $4\mid C$. Since $E(u+u^{-1})=0$,""",
   r"""So $\sigma=\Omega_0$, the sum of the even powers of $u$, if $C\equiv2\pmod4$, and $\sigma=u\Omega_0$ if $4\mid C$. Since $\Omega_0(u+u^{-1})=0$,""")
ch("F string R_V", r"""By Lemma~\ref{lem:twist}, $V^C$ is a phase times $R'$, where $R'$ is the product of $R$ and the string with vector $S\,v(X_j)$; by Lemma~\ref{lem:residue}, $R'$ commutes with $V$.
Suppose $R\propto\Pi$. Then $R'$ is $Y_{(j+1)}$ for $C\equiv2\pmod4$ and $Y_{(j)}$ for $4\mid C$, and $VR'V^{-1}=(-1)^{C/2}X_jR'X_j^{-1}$ is $(-1)^{C/2}R'$ in the first case and $-(-1)^{C/2}R'$ in the second: in both cases $-R'$, a contradiction.""",
   r"""By Lemma~\ref{lem:twist}, $V^C$ is a phase times $R_V$, where $R_V$ is the product of $R$ and the string with vector $S\,v(X_j)$; by Lemma~\ref{lem:residue}, $R_V$ commutes with $V$.
Suppose $R\propto\Pi$. Then $R_V$ is $Y_{(j+1)}$ for $C\equiv2\pmod4$ and $Y_{(j)}$ for $4\mid C$, and $VR_VV^{-1}=(-1)^{C/2}X_jR_VX_j^{-1}$ is $(-1)^{C/2}R_V$ in the first case and $-(-1)^{C/2}R_V$ in the second: in both cases $-R_V$, a contradiction.""")
ch("E3 attribution to Ref. RCB", r"""Part (c) is, after the on-site change of basis $\exp(-i\frac{\pi}{4}Z)$, the open chain of Ref.~\cite{RCB}, which states that $2N$ steps return every Majorana operator with a minus sign; part (d) is its ring.""",
   r"""Part (c) is, after the on-site change of basis $\exp(-i\frac{\pi}{4}Z)$, the open chain of Ref.~\cite{RCB}. That paper states that the monodromy on the open chain is $2N$ up to a global phase and the parity operator, and that $2N$ steps return every Majorana operator with a minus sign.
This agrees with (c), because the parity string anticommutes with every Majorana operator. Part (d) is the same model on a ring, which Ref.~\cite{RCB} also treats.""")

# ---------------------------------------------------------------- Section 7
ch("S3 list of checks", r"""All checks use exact arithmetic over $\F$ and Pauli tableaux with exact phases; dense unitaries serve as reference at small sizes. The scripts and their outputs are in the archive of the T3 board.
\begin{itemize}
\item Lemma~\ref{lem:step}: matrix for $N=2$ to $128$, signs for $N=4$ to $40$, dense for $N=4,5$ (\texttt{facts3g} S3).""",
   r"""All checks use exact arithmetic over $\F$ and Pauli tableaux with exact phases; dense unitaries serve as reference at small sizes. The scripts and their outputs are in the archive that accompanies this note.
The general Lemmas~\ref{lem:order}, \ref{lem:residue}, \ref{lem:twist}, \ref{lem:local} and \ref{lem:vanish} have no check of their own.
\begin{itemize}
\item Lemma~\ref{lem:step}: matrix for $N=2$ to $128$ (\texttt{facts3g} S3); the images with their signs at every site for $N=2$ to $130$ (\texttt{facts3n} S1b); dense for $N=4,5$.
\item Lemma~\ref{lem:ringstep}: matrix for $C=3$ to $130$ (\texttt{facts3h} S1a); the images with their signs for $C=3$ to $130$ (\texttt{facts3n} S1a); dense for $C=3,4,5$.""")
ch("S3 list of checks", r"""\item Theorem~\ref{thm:B}: $N=2$ to $128$ (\texttt{facts3\_t3\_pred} S4, S5); the nine values of Ref.~\cite{AVG}; Corollary~\ref{cor:rev} (\texttt{facts3c} S1, S2); Corollary~\ref{cor:families} (\texttt{facts3e}).""",
   r"""\item Theorem~\ref{thm:B}: for $U_F$, $N=2$ to $128$ (\texttt{facts3\_t3\_pred} S4, S5), with the nine values of Ref.~\cite{AVG}; for $pU_F$ with random Pauli strings $p$, $N=2$ to $40$ (\texttt{facts3n} S5).
\item Corollary~\ref{cor:rev}: every site $s$ for $N=2$ to $40$ (\texttt{facts3n} S3); $s=1,2,3$ for $N=2$ to $128$, and dense at every site for $N=4$ to $8$ (\texttt{facts3c} S1, S2). Corollary~\ref{cor:families}: sizes up to $128$ (\texttt{facts3e}, \texttt{facts3n} S6).""")
ch("S3 list of checks", r"""Lemma~\ref{lem:localorders} for $d\le33$ and small $w$ (\texttt{facts3k}); Corollary~\ref{cor:chainring} for $N\le64$ (\texttt{facts3b}).""",
   r"""Lemma~\ref{lem:localorders} for $d\le33$ and small $w$, over the product of the factors with roots of order $d$ (\texttt{facts3k}) and over each irreducible factor (\texttt{facts3n} S2); Corollary~\ref{cor:chainring} for $N\le64$ (\texttt{facts3b}).""")
ch("S3 list of checks", r"""\item Theorems~\ref{thm:D}, \ref{thm:E} and Lemma~\ref{lem:ringS}: $C=3$ to $130$ (\texttt{facts3h}). Theorem~\ref{thm:F}: $C=2$ to $130$ (\texttt{facts3g} S4).""",
   r"""\item Theorems~\ref{thm:D}, \ref{thm:E} and Lemma~\ref{lem:ringS}: $C=3$ to $130$ (\texttt{facts3h}). Corollary~\ref{cor:general}: the circuit of Ref.~\cite{VK} for $C=3$ to $130$ (\texttt{facts3m}).
\item Theorem~\ref{thm:F}: $C=2$ to $130$, by the reduction of the proof (\texttt{facts3g} S4) and without it, through the powers $M_C^{L/p}$ for the primes $p$ dividing $L$ (\texttt{facts3n} S4).""")
ch("S3.4 prediction sentence", r"""A first prediction for part (d) at $C$ divisible by $4$ was wrong and was corrected after the run; the proof above is the corrected one.""",
   r"""The dated prediction for part (d) was not met at $C$ divisible by $4$; the proof above uses the corrected argument.""")
ch("S3 quotations", r"""The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,RCB} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}).""",
   r"""The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,RCB,VK} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}); for Ref.~\cite{VK} the arXiv version~1 was read.""")

# ---------------------------------------------------------------- bibliography
ch("S3.3 version of Ref. SHG", r"""PRX Quantum \textbf{4}, 030313 (2023), arXiv:2210.10808.""", r"""PRX Quantum \textbf{4}, 030313 (2023), arXiv:2210.10808v3.""")
ch("NEW Ref. VK", r"""\bibitem{RCB} S. V. Romero, X. Chen, and Y. Ban, Kicked-Ising quantum battery, arXiv:2511.17835v2 (2026).""",
   r"""\bibitem{RCB} S. V. Romero, X. Chen, and Y. Ban, Kicked-Ising quantum battery, arXiv:2511.17835v2 (2026).
\bibitem{VK} C. W. von Keyserlingk, T. Rakovszky, F. Pollmann, and S. L. Sondhi, Operator hydrodynamics, OTOCs, and entanglement growth in systems without conservation laws, arXiv:1705.08910v1 (2017); Phys. Rev. X \textbf{8}, 021013 (2018).""")


def main():
    src = open(SRC, encoding="utf-8").read()
    if hashlib.md5(src.encode("utf-8")).hexdigest() != V1_MD5:
        print("version 1 is not the audited file")
        return 1
    log = []
    bad = 0
    for n, (label, old, new, count) in enumerate(P, 1):
        k = src.count(old)
        if k != count:
            print("change %d (%s): found %d times, expected %d: %s" % (n, label, k, count, old[:70].replace("\n", " ")))
            bad += 1
            continue
        src = src.replace(old, new)
        log.append("%2d. [%s]\n    old: %s\n    new: %s\n" % (n, label, old.replace("\n", "\n         "), new.replace("\n", "\n         ")))
    if bad:
        print("%d changes do not apply; nothing written" % bad)
        return 1
    open(DST, "w", encoding="utf-8").write(src)
    open(LOG, "w", encoding="utf-8").write("Changes from T3_proofs_v1.tex (md5 %s) to T3_proofs.tex, version 2\n%d changes\n\n" % (V1_MD5, len(P)) + "\n".join(log))
    print("%d changes applied; version 2 has md5 %s" % (len(P), hashlib.md5(src.encode("utf-8")).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
