#!/usr/bin/env python3
# patch_T3_paper_d4.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 4 of the paper from draft 3 by replacements, each of which must match exactly once.
#   T3_paper_d3.tex                    md5 ed2473feaf1b63ef6e92d43be417699d
#   quantum/T3_paper_quantum_d3.tex    md5 d75ff75be4ba75be525ab2af053b473f
# Output: T3_paper_d4.tex, quantum/T3_paper_quantum_d4.tex, changes_d3_to_d4.txt, and copies of the
# two new files under the names T3_paper.tex and quantum/T3_paper_quantum.tex (the current draft).
#
# Reason for this draft.  K. Sutner, Theor. Comput. Sci. 230, 49 (2000), read in full on 1 December
# 2026, contains the order of the matrix of the chain (his Theorem 5.2 and Corollary 5.3) and states
# a formula for the cycle (his Section 6).  Drafts 0 to 3 presented Theorems 1 and 3 as new.
# The gate is facts3r_sutner_gate.py.  Labels: S = the credit to Sutner and what follows from it;
# C = the three papers on Clifford cellular automata, now read; O = other changes of the session.
# Usage: python3 patch_T3_paper_d4.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'

COMMON = [
    ('S (abstract: the chain)',
     r'We prove a formula for every number of qubits $N$. The period is the order $P(N)$ of a $2N\times2N$ matrix over the field of two elements, doubled by the signs of the Pauli strings exactly when $3$ divides $N+1$. The order $P(N)$ is obtained from the factorisation of $N+1$ and from the multiplicative orders of the roots of explicit quadratic equations over finite fields.',
     r'We show that, up to the signs of the Pauli strings, one step of this chain is the second-order recurrence over the field of two elements that Sutner studied for the $\sigma^+$-automaton on a path, and whose periods he determined in 2000; and we determine the signs.' + NL +
     r'The recurrence period of the chain of $N$ qubits is the order $P(N)$ of a $2N\times2N$ matrix over the field of two elements, which Sutner' "'" r's theorem gives for every $N$, doubled by the signs exactly when $3$ divides $N+1$. At every $N$ it is twice the weak period of the automaton. The order $P(N)$ is obtained from the factorisation of $N+1$ and from the multiplicative orders of the roots of explicit quadratic equations over finite fields.'),
    ('S (abstract: the ring)',
     r'We give the period at every circumference, prove that the signs do not double it, and prove that it coincides with the recurrence time of Sommers, Huse and Gullans for this automaton.',
     r'The order of its matrix is the period of the $\sigma^+$-automaton on a cycle, for which Sutner stated a formula without proof.' + NL +
     r'We prove a formula for every circumference, which differs from the stated one when the circumference is a power of two; we prove that the signs do not double the period, and that it coincides with the recurrence time of Sommers, Huse and Gullans for this automaton.'),
    ('C (introduction: the open point narrowed to the kicked Ising model)',
     r'\tocheck{General references on the model and on Clifford cellular automata are to be added here, each one checked at its source.}',
     r'\tocheck{General references on the kicked Ising model are to be added here, each one checked at its source.}'),
    ('C (introduction: the Clifford cellular automata named, at the end of the first paragraph)',
     r'The least power of $U_F$ that is a multiple of the identity is the recurrence period $\Trec$.',
     r'The least power of $U_F$ that is a multiple of the identity is the recurrence period $\Trec$.' + NL +
     r'Translation-invariant Clifford evolutions of a chain are the Clifford quantum cellular automata of Refs.~\cite{SVW,GUWZ,G}, which are described by $2\times2$ matrices of Laurent polynomials over $\F$.'),
    ('S (introduction: a paragraph on the linear problem, before the history on rings)',
     r'The question has a history on rings. With the ends of the chain joined',
     r'The linear part of the problem is older than the quantum question. In a $\sigma^+$-automaton on a graph every cell is replaced by the sum modulo two of itself and its neighbours.' + NL +
     r'Sutner~\cite{Sutner} studied a second-order recurrence over $\F$ attached to this rule, and its periods. For the path of $N$ cells, with adjacency matrix $A$, the recurrence is the map $(x\,|\,z)\mapsto((1+A)x+z\,|\,x)$ of Eq.~\eqref{eq:M} below, and its period is the order of our matrix.' + NL +
     r'His Theorem~5.2 and Corollary~5.3 give this period for every path, and his Section~6 states the corresponding formula for a cycle.' + NL +
     r'That work contains nothing on signs or on a unitary, and none of the papers on the quantum side that are cited here refers to it.' + NL + NL +
     r'The quantum question has a history on rings. With the ends of the chain joined'),
    ('S (introduction: what the paper does)',
     r'This paper gives a formula for the periods at every size, with the signs, and proves it. The formula reduces each period to the factorisation of the size and to the numbers $o(d)$ defined below.',
     r'This paper joins the two lines. It identifies the Clifford kicked Ising chain and ring, up to the signs, with the $\sigma^+$-automata on a path and on a cycle, and it determines the signs, which the linear theory does not contain. This gives the recurrence period of the unitary at every size.' + NL +
     r'The orders of the matrices are stated with proofs in one notation: for the path the statement is Sutner' "'" r's theorem, and for the cycle it is his formula with a proof and with a different value at powers of two (Sec.~\ref{sec:related}). Each period is reduced to the factorisation of the size and to the numbers $o(d)$ defined below.'),
    ('S (introduction, results: the order is that of Sutner; the weak period)',
     r'Here $P(N)$ is the order of the matrix \eqref{eq:M} that describes one step on Pauli strings, and the factor two comes from the signs: when $3$ divides $N+1$, the power $U_F^{P(N)}$ is a phase times the product of $Y_j$ over the sites $j$ not divisible by $3$.',
     r'Here $P(N)$ is the order of the matrix \eqref{eq:M} that describes one step on Pauli strings; Theorem~\ref{thm:A} is Theorem~5.2 of Ref.~\cite{Sutner} in the notation of this paper. The factor two comes from the signs and is the content of Theorem~\ref{thm:B}: when $3$ divides $N+1$, the power $U_F^{P(N)}$ is a phase times the product of $Y_j$ over the sites $j$ not divisible by $3$.' + NL +
     r'In the terms of Ref.~\cite{Sutner} the recurrence period is twice the weak period of the automaton on the path, at every $N$ (Remark~\ref{rem:weak}).'),
    ('S (introduction, results: the ring)',
     r'(Theorem~\ref{thm:C}), which reproduces the $24$ values of Ref.~\cite{SNBER} (Table~\ref{tab:ring}).',
     r'(Theorem~\ref{thm:C}), which reproduces the $24$ values of Ref.~\cite{SNBER} (Table~\ref{tab:ring}). This order is the period of the $\sigma^+$-automaton on the cycle; the formula stated for it in Ref.~\cite{Sutner} agrees with $L(C)$ unless $C$ is a power of two (Sec.~\ref{sec:related}).'),
    ('S (introduction, method)',
     r'The characteristic polynomial of $A$ over $\F$ and its factorisation are known~\cite{VT}; a substitution turns it into the minimal polynomial of the step matrix, and the order of a matrix over $\F$ follows from the orders of the roots and the largest multiplicity.',
     r'The characteristic polynomial of $A$ over $\F$ and its factorisation are known~\cite{Sutner,VT}; a substitution turns it into the minimal polynomial of the step matrix, and the order of a matrix over $\F$ follows from the orders of the roots and the largest multiplicity. Reference~\cite{Sutner} obtains the same order from divisibility properties of the polynomials $\pi_n$ of Sec.~\ref{sec:order}.'),
    ('S (introduction, scope: the numbers o(d) are depths)',
     r'The formulas reduce every period to the numbers $o(d)$, for which we prove the divisibility of Remark~\ref{rem:o} and no closed expression.',
     r'The formulas reduce every period to the numbers $o(d)$, for which we prove the divisibility of Remark~\ref{rem:o} and no closed expression; they correspond to the depths of Ref.~\cite{Sutner}, where their computation other than by brute force is posed as an open problem.'),
    ('S (Theorem 1: the name in its head)',
     r'\begin{thm}[the order of the matrix]\label{thm:A}',
     r'\begin{thm}[the order of the matrix; Sutner~\cite{Sutner}]\label{thm:A}'),
    ('S (Theorem 3: the reference in its head)',
     r'\begin{thm}[the ring without signs]\label{thm:C}',
     r'\begin{thm}[the ring without signs; compare Ref.~\cite{Sutner}, Sec.~6]\label{thm:C}'),
    ('S (after the statements: which of them are the results of the paper)',
     r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover them.',
     r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover them.' + NL + NL +
     r'Theorem~\ref{thm:A} is due to Sutner~\cite{Sutner}, and Theorem~\ref{thm:C} is in substance stated in the same reference; Sec.~\ref{sec:related} gives the comparison.' + NL +
     r'The results of this paper are the statements on the unitary, that is Theorems~\ref{thm:B}, \ref{thm:D} and \ref{thm:E}, Corollaries~\ref{cor:rev} and \ref{cor:general} and the parts of Theorem~\ref{thm:G} that concern the signs, together with Theorem~\ref{thm:F} on shifts.'),
    ('S (relation to earlier work: a paragraph on the sigma+ automata)',
     r'\paragraph{The automaton on a ring.}',
     r'\paragraph{The $\sigma^+$-automata.}' + NL +
     r'For a graph $H$ let $S^+$ be the identity plus the adjacency matrix of $H$ over $\F$, and let $\pi_n$ be the polynomials with $\pi_0=0$, $\pi_1=1$, $\pi_{n+1}=x\pi_n+\pi_{n-1}$.' + NL +
     r'Reference~\cite{Sutner} defines the period $\mathrm{per}^+(H)$ as the least $n>0$ with $\pi_i(S^+)=\pi_{i+n}(S^+)$ for all $i\ge0$, and the weak period $\mathrm{wper}^+(H)$ as the least $n>0$ with $\pi_n(S^+)=0$; by its Proposition~5.2 the period is the weak period or twice the weak period.' + NL +
     r'For the path $P_N$ on $N$ vertices $S^+=1+A$, and by induction' + NL +
     r'\begin{equation}' + NL +
     r'M^n=\begin{pmatrix}\pi_{n+1}(S^+) & \pi_n(S^+)\\ \pi_n(S^+) & \pi_{n-1}(S^+)\end{pmatrix}\qquad(n\ge1),' + NL +
     r'\label{eq:Mpi}' + NL +
     r'\end{equation}' + NL +
     r'so that $\mathrm{per}^+(P_N)$ is the order $P(N)$ of the matrix $M$. In the same way $\mathrm{per}^+(C_m)=L(m)$ for the cycle $C_m$ on $m\ge3$ vertices.' + NL + NL +
     r'Write $[\varphi]$ for the number $1$ if the condition $\varphi$ holds and $0$ otherwise. For $m+1=2^kp$ with $p$ odd and $p>1$, Theorem~5.2 of Ref.~\cite{Sutner} states that' + NL +
     r'\begin{equation}' + NL +
     r'\mathrm{wper}^+(P_m)=2^{\,k+2[3\mid m+1]}\,\lcm\bigl(D,\,3^{[2\mid m+1]}\bigr),' + NL +
     r'\label{eq:sutner6}' + NL +
     r'\end{equation}' + NL +
     r'where $D$ is the least common multiple of the depths of the irreducible factors of $\pi_{m+1}$ other than $x$ and $1+x$, the depth of a factor being defined there through the divisibility of the polynomials $\pi_n(1+x)$ by it. The theorem adds that $\mathrm{per}^+(P_m)$ equals $\mathrm{wper}^+(P_m)$ if $3$ divides $m+1$ and is twice it otherwise.' + NL +
     r'Corollary~5.3 of the same reference gives $\mathrm{per}^+(P_m)=3\cdot2^k$ for $m+1=2^k$. For the weak period at these sizes it cites a conjecture of its author from 1988 and a first proof by Barua and Ramakrishnan in 1996.' + NL +
     r'Together these statements are Theorem~\ref{thm:A}. The three cases of the exponent $e$ are the cases $p=1$, then $p>1$ with $3\nmid p$, then $3\mid p$; and the comparison at $k=0$ shows that $D$ is the least common multiple of the numbers $o(d)$ over the divisors $d>3$ of $p$.' + NL +
     r'Theorem~\ref{thm:A} is therefore not new. Its proof in Sec.~\ref{sec:order} goes through the minimal polynomial of $M$ and is kept because the later sections use its lemmas.' + NL +
     r'For $p=1$ the formula (6) of Ref.~\cite{Sutner} reads $2^k\cdot3$ as printed, whereas the introduction of that paper and the computation give the weak period $3\cdot2^{k-1}$; the period stated in its Corollary~5.3 is the one found here.' + NL + NL +
     r'For the cycle $C_m$ with $m=2^kp$, $p$ odd, Section~6 of Ref.~\cite{Sutner} states, without proof, that' + NL +
     r'\begin{equation}' + NL +
     r'\mathrm{wper}^+(C_m)=\begin{cases}2^{[3\mid m]}\,\lcm(3,D) & \text{if } k=0,\\ 2^{\,k-1+2[3\mid m]}\,\lcm(3,D) & \text{otherwise,}\end{cases}' + NL +
     r'\label{eq:sutner7}' + NL +
     r'\end{equation}' + NL +
     r'with $D$ formed as before, which we read as formed from the odd part $p$ of $m$, and that $\mathrm{per}^+(C_m)$ is twice $\mathrm{wper}^+(C_m)$ exactly when $m$ is congruent to $2$ or $4$ modulo $6$.' + NL +
     r'With $D$ the least common multiple of the $o(d)$, these two statements give $L(m)$ of Theorem~\ref{thm:C} whenever $m$ is not a power of two.' + NL +
     r'For $m=2^k$ with $k\ge2$ they give the period $3\cdot2^{k}$, whereas $L(2^k)=3\cdot2^{k-1}$, the value proved in Ref.~\cite{SNBER}; the weak period at these sizes is $3\cdot2^{k-2}$.' + NL +
     r'Theorem~\ref{thm:C}, with its proof in Sec.~\ref{sec:ring}, thus supplies a proof of the formula of Ref.~\cite{Sutner} at the sizes that are not powers of two, and the value at those that are.' + NL +
     r'For the rule $\sigma$, in which a cell is replaced by the sum of its neighbours alone, Ref.~\cite{Sutner} gives the period $2m+2$ on the path $P_m$, and on the cycle $C_m$ the period $m$ for even $m$ and $2m$ for odd $m$. These are the orders of the matrices in Theorem~\ref{thm:G}(a) and (d).' + NL + NL +
     r'Reference~\cite{Sutner} works over $\F$ throughout and contains no statement on signs or on a unitary.' + NL +
     r'The present paper adds the identification of the Clifford kicked Ising model with these automata (Lemmas~\ref{lem:step} and \ref{lem:ringstep}), the signs (Theorems~\ref{thm:B}, \ref{thm:D} and \ref{thm:E}, Corollaries~\ref{cor:rev} and \ref{cor:general}, and the parts of Theorem~\ref{thm:G} on signs), and Theorem~\ref{thm:F} on shifts.' + NL +
     r'Two points of contact with the proofs of Ref.~\cite{Sutner} may be noted. The kernel of $S^+$ on the path, which the proof of its Theorem~5.2 uses when $3$ divides $m+1$, is spanned by the pattern on the sites not divisible by $3$; this is the support of the string $Q$ of Theorem~\ref{thm:B}.' + NL +
     r'With the relation between the period and the weak period, Theorem~\ref{thm:B} reads $\Trec(N)=2\,\mathrm{wper}^+(P_N)$ for every $N\ge2$ (Remark~\ref{rem:weak}).' + NL +
     r'\tocheck{The literature on $\sigma$-automata after Ref.~\cite{Sutner} has not been read for this draft. Found by title only, in a search of 1 December 2026: M.~Hunziker, A.~Machiavelo and J.~Park, Chebyshev polynomials over finite fields and reversibility of $\sigma$-automata on square grids, Theor. Comput. Sci. 320, 465 (2004); the survey arXiv:0706.2228 on periodic harmonic functions on lattices in positive characteristic; and, for Clifford automata on rings of size $2^k$, H.~Poulsen Nautrup and H.~J.~Briegel, arXiv:2312.13185. They are to be examined for statements on the periods before submission.}' + NL + NL +
     r'\paragraph{The automaton on a ring.}'),
    ('S, C (the automaton on a ring: relation to Sutner; the three papers on Clifford cellular automata)',
     r'Theorem~\ref{thm:C} gives the period at every circumference and reproduces the $24$ listed values. Theorem~\ref{thm:D} adds the signs, which Ref.~\cite{SNBER} does not consider.',
     r'Theorem~\ref{thm:C} gives the period at every circumference and reproduces the $24$ listed values; its relation to the formula of Ref.~\cite{Sutner} is described above. Theorem~\ref{thm:D} adds the signs, which Ref.~\cite{SNBER} does not consider.' + NL +
     r'The matrix $M_C$ is that of the automaton called fractal in Refs.~\cite{GUWZ,G} (Eq.~(17) and Eq.~(9) there, respectively), which treat the infinite chain; Ref.~\cite{SVW} defines Clifford cellular automata on rings and tori. None of these three papers gives a period on a ring of general size.' + NL +
     r'For finite open chains Ref.~\cite{G} remarks that there is no general theory of how an automaton is to be adapted at the ends, and calls boundaries that are not periodic an open question.' + NL +
     r'Up to the signs, the chain \eqref{eq:model} with its boundary fields is the fractal automaton with the images cut at the two ends (Lemma~\ref{lem:step}), and Theorems~\ref{thm:A} and \ref{thm:B} give its period.'),
    ('C (the unitary itself: the open point on the three papers closed)',
     r'\tocheck{Appendix~F of Ref.~\cite{VK} takes its formalism and the periodicity at sizes $2^n$ from G\"utschow and from G\"utschow, Uphoff, Werner and Zimbor\'as (its Refs.~[60] and [61]), and Ref.~\cite{VK} also cites Schlingemann, Vogts and Werner (its Ref.~[59]). These three papers are to be read and cited, and it is to be checked that they give no period at general sizes.}',
     r'Appendix~F of Ref.~\cite{VK} rests on two facts that it quotes: the description of the automata by $2\times2$ matrices of Laurent polynomials, and the periodicity of an automaton whose trace is constant. They are Theorem~II.5 and Proposition~II.13 of Ref.~\cite{GUWZ}, which concern the infinite chain.'),
    ('S (tools: what is in Sutner)',
     r'The characteristic polynomial of the path over $\F$ and its factorisation are in Ref.~\cite{VT} (Theorems~3.1 to 3.6 there), which takes its Theorems~3.1 and 3.2 from Ref.~\cite{Sutner}.',
     r'That $\pi_{N+1}$ is the minimal polynomial of the path over $\F$, and the rule $\pi_{2n}=x\pi_n^2$, are in Ref.~\cite{Sutner} (its introduction and its Proposition~2.1). The characteristic polynomial of the path and its factorisation are also in Ref.~\cite{VT} (Theorems~3.1 to 3.6 there), which takes its Theorems~3.1 and 3.2 from Ref.~\cite{Sutner}.'),
    ('S (the open point on Sutner closed; Guan and He remains)',
     r'\tocheck{Refs.~\cite{Sutner} and \cite{GuanHe} are known here through Ref.~\cite{VT} only. They are to be read, or cited as quoted in Ref.~\cite{VT}.}',
     r'\tocheck{Ref.~\cite{GuanHe} was not available in full text and is known here through Ref.~\cite{VT} only. It is to be read, or cited as quoted in Ref.~\cite{VT}.}'),
    ('O (a label for the section on the order)',
     r'\section{The order of the matrix}',
     r'\section{The order of the matrix}\label{sec:order}'),
    ('S (the lemmas on the path)',
     r'This lemma and the factorisation (d) of the next one are in Ref.~\cite{VT} in an equivalent form, credited there in part to Ref.~\cite{Sutner}; the proofs are short and are given for completeness.',
     r'This lemma and parts (a) and (d) of the next one are in Ref.~\cite{Sutner} (its introduction and its Proposition~2.1) and, in an equivalent form, in Ref.~\cite{VT}; the proofs are short and are given for completeness.'),
    ('S (after the proof of Theorem 1)',
     r'and the least power of two not below $2^v-1$ is $2^v$.' + NL + r'\end{proof}',
     r'and the least power of two not below $2^v-1$ is $2^v$.' + NL + r'\end{proof}' + NL +
     r'As said in Sec.~\ref{sec:related}, the statement is Theorem~5.2 of Ref.~\cite{Sutner} with its Corollary~5.3. The proof there uses the divisibility of the polynomials $\pi_n$ in place of the minimal polynomial of $M$.'),
    ('S (a remark: the recurrence period is twice the weak period)',
     r'\begin{cor}[one reversed field on the chain]\label{cor:rev}',
     r'\begin{rem}[the weak period]\label{rem:weak}' + NL +
     r'Let $B=1+A$, and let $W$ be the least $n\ge1$ with $\pi_n(B)=0$; this is the weak period of the $\sigma^+$-automaton on the path in Ref.~\cite{Sutner}. Then $\Trec(N)=2W$ for every $N\ge2$.' + NL +
     r'Indeed, with $\hat B$ as in the proof of Lemma~\ref{lem:cyclic}, the relation $M^2=\hat BM+1$ gives $M^n=\pi_n(\hat B)M+\pi_{n-1}(\hat B)$ for $n\ge1$ by induction. The same holds for $M^{-1}=M+\hat B$ in place of $M$, hence $M^{-n}=M^n+\pi_n(\hat B)\hat B$.' + NL +
     r'By the proof of Lemma~\ref{lem:cyclic} a matrix $p(\hat B)+r(\hat B)M$ determines $p(B)$ and $r(B)$. So $\pi_n(B)=0$ exactly when $M^n$ is a polynomial in $\hat B$, and then $M^{-n}=M^n$.' + NL +
     r'The integers $n$ for which $M^n$ is a polynomial in $\hat B$ are therefore closed under sums and differences, and they are the multiples of $W$.' + NL +
     r'Among them is $P=P(N)$, and $M^{-W}=M^{W}$ gives $P\mid 2W$; so $W$ is $P$ or $P/2$.' + NL +
     r'If $3\nmid N+1$, then $P$ is even by Theorem~\ref{thm:A}, and $M^{P/2}=M^{-P/2}$ gives $\pi_{P/2}(B)\,B=0$. A vector $x$ with $Bx=0$ gives the fixed vector $(x\,|\,x)$ of $M$, so $B$ is invertible by Lemma~\ref{lem:fix}, and $W=P/2$.' + NL +
     r'If $3\mid N+1$, then $P/2=2^{v+1}t$ with $t$ odd, and by Lemma~\ref{lem:sub} $\pi_{P/2}=x^{2^{v+1}-1}\pi_t^{\,2^{v+1}}$ with $\pi_t(0)=1$, whereas the minimal polynomial $\pi_{N+1}(x+1)$ of $B$ is divisible by $x^{2^{v+1}}$. So $\pi_{P/2}(B)\neq0$ and $W=P$.' + NL +
     r'In both cases Theorem~\ref{thm:B} gives $\Trec=2W$. The relation between $W$ and $P$ is part of Theorem~5.2 of Ref.~\cite{Sutner}.' + NL +
     r'\end{rem}' + NL + NL +
     r'\begin{cor}[one reversed field on the chain]\label{cor:rev}'),
    ('S (the list of checks: the comparison with Sutner)',
     r'\item The findings of the three audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p} and \texttt{facts3o}.',
     r'\item The comparison with Ref.~\cite{Sutner}: Eq.~\eqref{eq:Mpi} and the relation $M^{-n}=M^n+\pi_n(\hat B)\hat B$ of Remark~\ref{rem:weak} on explicit matrices for $N=2$ to $12$; the periods and the weak periods of the $\sigma^+$-automaton, from their definitions, on paths for $N=2$ to $128$ and on cycles for $m=3$ to $130$, against $P(N)$, $L(m)$, $\Trec(N)$ and Eqs.~\eqref{eq:sutner6} and \eqref{eq:sutner7}; the number $D$ for odd $p$ up to $129$; the orders for the rule $\sigma$ (\texttt{facts3r} N0 to N5).' + NL +
     r'\item The findings of the three audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p} and \texttt{facts3o}.'),
    ('S, C (the sentence on the quoted statements)',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,RCB,VK,AVDG} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}); for Ref.~\cite{VK} the arXiv version~1 and the journal version were read. Reference~\cite{Sutner} is known here through Ref.~\cite{VT} only, and Ref.~\cite{GuanHe} likewise.',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,Sutner,RCB,VK,AVDG,SVW,GUWZ,G} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}, \texttt{facts3r}); for Ref.~\cite{VK} the arXiv version~1 and the journal version were read, and for Refs.~\cite{SVW,GUWZ,G} the arXiv versions.' + NL +
     r'The text layer of the PDF of Ref.~\cite{Sutner} lacks some of its symbols, so its formulas (6) and (7) were also read on the page images. Reference~\cite{GuanHe} is known here through Ref.~\cite{VT} only.'),
    ('S (open questions: the depth)',
     r'We know no closed expression for $o(d)$, and no bound from below that would decide how fast the largest periods grow with the size.',
     r'We know no closed expression for $o(d)$, and no bound from below that would decide how fast the largest periods grow with the size.' + NL +
     r'To compute these orders, the depths of Ref.~\cite{Sutner}, other than by brute force is the open problem~7.2 of that reference.'),
    ('O (the statement on AI use: what is not audited)',
     r'\tocheck{The corrections made after the third audit have not been audited.}',
     r'\tocheck{The corrections made after the third audit, and the revision that followed the reading of Ref.~\cite{Sutner} (draft~4), have not been audited.}'),
    ('C (the bibliography: three entries)',
     r'\bibitem{AVDG} A.~Anand, D.~Valluri, J.~Davis, and S.~Ghose, Quantum recurrences and the arithmetic of Floquet dynamics, Quantum \textbf{10}, 2074 (2026); arXiv:2508.09933v3.',
     r'\bibitem{AVDG} A.~Anand, D.~Valluri, J.~Davis, and S.~Ghose, Quantum recurrences and the arithmetic of Floquet dynamics, Quantum \textbf{10}, 2074 (2026); arXiv:2508.09933v3.' + NL +
     r'\bibitem{SVW} D.-M.~Schlingemann, H.~Vogts, and R.~F.~Werner, On the structure of Clifford quantum cellular automata, J. Math. Phys. \textbf{49}, 112104 (2008); arXiv:0804.4447v1.' + NL +
     r'\bibitem{GUWZ} J.~G\"utschow, S.~Uphoff, R.~F.~Werner, and Z.~Zimbor\'as, Time asymptotics and entanglement generation of Clifford quantum cellular automata, J. Math. Phys. \textbf{51}, 015203 (2010); arXiv:0906.3195v2.' + NL +
     r'\bibitem{G} J.~G\"utschow, Entanglement generation of Clifford quantum cellular automata, Appl. Phys. B \textbf{98}, 623 (2010); arXiv:1001.1062v1.'),
    ('O (the width of the labels in the bibliography)',
     r'\begin{thebibliography}{9}', r'\begin{thebibliography}{99}'),
]

ARTICLE_ONLY = [
    ('O (header of the file)',
     r'% T3_paper.tex   draft 3, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d3.py from draft 2; the chain is build_T3_paper.py (draft 0), then the patches d1, d2, d3.',
     r'% T3_paper.tex   draft 4, 1 December 2026' + NL +
     r'% Made by patch_T3_paper_d4.py from draft 3; the chain is build_T3_paper.py (draft 0), then the patches d1, d2, d3, d4.'),
    ('O (the draft number on the title page)',
     r'\date{Draft 3, 1 December 2026}', r'\date{Draft 4, 1 December 2026}'),
]

QUANTUM_ONLY = [
    ('O (header of the file)',
     r'% T3_paper_quantum.tex   draft 3: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d3.py from draft 2. Not to be edited by hand.',
     r'% T3_paper_quantum.tex   draft 4: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d4.py from draft 3. Not to be edited by hand.'),
]


def rd(*parts):
    with open(os.path.join(HERE, *parts), encoding='utf-8') as fh:
        return fh.read()


def wr(text, *parts):
    with open(os.path.join(HERE, *parts), 'w', encoding='utf-8') as fh:
        fh.write(text)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def apply(text, repl, name):
    for label, old, new in repl:
        got = text.count(old)
        assert got == 1, ('not exactly one match', name, label, got)
        text = text.replace(old, new)
    return text


art3 = rd('T3_paper_d3.tex')
qua3 = rd('quantum', 'T3_paper_quantum_d3.tex')
assert md5(art3) == 'ed2473feaf1b63ef6e92d43be417699d', md5(art3)
assert md5(qua3) == 'd75ff75be4ba75be525ab2af053b473f', md5(qua3)

art4 = apply(apply(art3, ARTICLE_ONLY, 'article'), COMMON, 'article')
qua4 = apply(apply(qua3, QUANTUM_ONLY, 'quantum'), COMMON, 'quantum')
for name, t in (('article', art4), ('quantum', qua4)):
    assert t.count(r'\tocheck{') == 9, (name, t.count(r'\tocheck{'))
    assert t.count(r'\cite{Sutner}') + t.count(r'\cite{Sutner,VT}') >= 20, name
    for lab in (r'\label{eq:Mpi}', r'\label{eq:sutner6}', r'\label{eq:sutner7}', r'\label{rem:weak}',
                r'\label{sec:order}', r'\bibitem{SVW}', r'\bibitem{GUWZ}', r'\bibitem{G}'):
        assert t.count(lab) == 1, (name, lab, t.count(lab))
    assert 'We prove a formula for every number of qubits' not in t, name
    assert 'known here through Ref.~\\cite{VT} only, and' not in t, name
    assert "\\'s" not in t and "Sutner's theorem" in t, name
ia, iq = art4.index(r'\begin{abstract}'), qua4.index(r'\begin{abstract}')
assert art4[ia:] == qua4[iq:], 'the two versions differ after the title block'

wr(art4, 'T3_paper_d4.tex')
wr(qua4, 'quantum', 'T3_paper_quantum_d4.tex')
wr(art4, 'T3_paper.tex')
wr(qua4, 'quantum', 'T3_paper_quantum.tex')

out = ['changes_d3_to_d4.txt   written by patch_T3_paper_d4.py', '',
       'From draft 3 (md5 %s) to draft 4 (md5 %s) of the paper, article class.' % (md5(art3), md5(art4)),
       'The same changes are made in the version for the class of the journal (md5 %s to %s).' % (md5(qua3), md5(qua4)),
       'S: the credit to Sutner (Theor. Comput. Sci. 230, 49) and what follows from it. C: the three papers on',
       'Clifford cellular automata, now read. O: other changes of the session.',
       '%d changes of the text, %d of the two headers and the date.' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)), '']
for k, (label, old, new) in enumerate(COMMON, 1):
    out += ['%d. %s' % (k, label), '   old: ' + old.replace(NL, r' \n '), '   new: ' + new.replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d3_to_d4.txt')
print('%d + %d replacements, each matched exactly once' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)))
print('T3_paper_d4.tex md5 %s   %d bytes' % (md5(art4), len(art4.encode('utf-8'))))
print('quantum/T3_paper_quantum_d4.tex md5 %s   %d bytes' % (md5(qua4), len(qua4.encode('utf-8'))))
sys.exit(0)
