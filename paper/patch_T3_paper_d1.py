#!/usr/bin/env python3
# patch_T3_paper_d1.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 1 of the paper from draft 0 by replacements, each of which must match exactly the
# stated number of times.  Draft 0 exists in two forms that are identical from the abstract on:
#   T3_paper_d0.tex                    (article class)     md5 d26d1ed34b72feb59c94f98b5cbbaf7c
#   quantum/T3_paper_quantum_d0.tex    (class of Quantum)  md5 7170d5b505f63c6ad9b45baaed85b8f7
# Output: T3_paper_d1.tex, quantum/T3_paper_quantum_d1.tex, changes_d0_to_d1.txt.
# Each replacement names the finding of the second audit that it answers (E, U, I, G, L), or is
# marked O for a change of the session's own.  Usage: python3 patch_T3_paper_d1.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'

COMMON = [
    # ---------------------------------------------------------------- preamble
    ('I1 (macro for the vector of a Pauli string)',
     r'\DeclareMathOperator{\val}{val}' + NL,
     r'\DeclareMathOperator{\val}{val}' + NL + r'\DeclareMathOperator{\vect}{vec}' + NL, 1),
    # ---------------------------------------------------------------- abstract
    ('L2 (a clause of the abstract that is false on its own)',
     r'The period is the order $P(N)$ of a $2N\times2N$ matrix over the field of two elements, which we obtain from the factorisation of $N+1$ and from the multiplicative orders of the roots of explicit quadratic equations over finite fields; the signs of the Pauli strings double it exactly when $3$ divides $N+1$.',
     r'The period is the order $P(N)$ of a $2N\times2N$ matrix over the field of two elements, doubled by the signs of the Pauli strings exactly when $3$ divides $N+1$. The order $P(N)$ is obtained from the factorisation of $N+1$ and from the multiplicative orders of the roots of explicit quadratic equations over finite fields.', 1),
    ('U3 (the range of the checks in the abstract)',
     r'The theorems were checked by exact computation on chains of up to $128$ qubits and rings of up to $130$ sites.',
     r'For the models of the paper the statements were checked by exact computation on chains of up to $128$ qubits and rings of up to $130$ sites; the statements for general Clifford unitaries, and for a field reversed at an arbitrary site of the chain, were checked on smaller ranges.', 1),
    # ---------------------------------------------------------------- introduction
    ('E2 (the order of a linear map; the signs)',
     r'A linear map on a finite space has a finite order, so some power of $U_F$ is a multiple of the identity. The least such power is the recurrence period $\Trec$.',
     r'The matrix of this map is invertible and so has a finite order $P$; then $U_F^{P}$ is a phase times a Pauli string, and $U_F^{2P}$ is a multiple of the identity (Lemma~\ref{lem:residue}). The least power of $U_F$ that is a multiple of the identity is the recurrence period $\Trec$.', 1),
    ('O (an earlier paper of the same group, found on 1 December and not yet read)',
     r'They are not monotonic in $N$, and Ref.~\cite{AVG} gives no formula for them.',
     r'They are not monotonic in $N$, and Ref.~\cite{AVG} gives no formula for them.' + NL +
     r'\tocheck{The earlier paper of the same group on exact recurrences, Quantum 10, 2074 (2026), arXiv:2508.09933, is to be read and cited here.}', 1),
    ('U1 (the words closed form)',
     r'This paper gives the periods in closed form, with the signs, and proves them.',
     r'This paper gives a formula for the periods at every size, with the signs, and proves it. The formula reduces each period to the factorisation of the size and to the numbers $o(d)$ defined below.', 1),
    ('I1 (the letter v: the vector of a string in the paragraph on the method)',
     r'The product of a Pauli string with its images over a full period has the vector $(1+M+\dots+M^{P-1})\,v$, and this sum',
     r'The product of a Pauli string $p$ with its images over a full period has the vector $(1+M+\dots+M^{P-1})\,\vect(p)$, where $\vect(p)$ is the vector of $p$, and this sum', 1),
    # ---------------------------------------------------------------- setting and statements
    ('I1 (the letter v: definition of the vector of a string)',
     r'with $v(UpU^{-1})=M_U\,v(p)$, where $v(p)$ is the vector of $p$; it preserves',
     r'with $\vect(UpU^{-1})=M_U\,\vect(p)$, where $\vect(p)$ is the vector of $p$; it preserves', 1),
    ('L1 (clauses that begin with a symbol: Theorem 1)',
     r'where $e=v+2$ if $3\mid q$; $e=v+1$ if $q>1$ and $3\nmid q$; and $e=v$ if $q=1$. The least common multiple of an empty set is $1$.',
     r'where the exponent is $e=v+2$ if $3\mid q$, is $e=v+1$ if $q>1$ and $3\nmid q$, and is $e=v$ if $q=1$. The least common multiple of an empty set is $1$.', 1),
    ('U2 (the family of the source paper: the sentence taken over from the note)',
     r'The family of Ref.~\cite{AVG} (its Eqs.~(32), (33)) is $J=h=b_1=b_N=\pi/4$ with $g$ a multiple of $\pi/4$; since',
     r'The Clifford members of the family of Ref.~\cite{AVG} (its Eqs.~(32), (33)) are $J=h=b_1=b_N=\pi/4$ with $g$ a multiple of $\pi/4$; since', 1),
    ('U2 (the same sentence: its end, now in the plural)',
     r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover it.',
     r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover them.', 1),
    ('U4 (what the second implementation recomputes)',
     r'and the entries were recomputed by a second implementation.',
     r'and the orders $P(N)$ and $L(C)$ were recomputed by a second implementation.', 1),
    # ---------------------------------------------------------------- relation to earlier work
    ('U2 (the word introduces; the family of the source paper)',
     r'Reference~\cite{AVG} introduces the family \eqref{eq:model} with $g$ a multiple of $\pi/4$, defines the recurrence period, and reports the nine values for $N=2$ to $10$ in a figure.',
     r'For the Clifford regime Ref.~\cite{AVG} restricts the chain \eqref{eq:model}, which it calls a well known model, to the family $J=h=b_1=b_N=\pi/4$ with $g$ a rational multiple of $\pi$ (its Eq.~(32)), whose Clifford members are those with $g$ a multiple of $\pi/4$ (its Eq.~(33)). It defines the recurrence period and reports the nine values for $N=2$ to $10$ in a figure.', 1),
    ('O (a line too wide in the class of the journal)',
     r'In Ref.~\cite{SNBER} the automaton $T_f$ is defined by $X_i\mapsto X_{i-1}Y_iX_{i+1}$, $Z_i\mapsto X_i$ on a ring, and the signs of Pauli strings are left out throughout.',
     r'In Ref.~\cite{SNBER} the automaton $T_f$ acts on a ring by $X_i\mapsto X_{i-1}Y_iX_{i+1}$ and $Z_i\mapsto X_i$, and the signs of Pauli strings are left out throughout.', 1),
    ('I6 (the open point on Ref. [8] names every place)',
     r'\tocheck{This paragraph rests on version 1 of the arXiv paper. The journal version is to be read before submission.}',
     r'\tocheck{All statements about Ref.~\cite{VK}, here, in the abstract, in the introduction and after Corollary~\ref{cor:general}, rest on version 1 of the arXiv paper. The journal version is to be read before submission.}', 1),
    ('E1, I4 (what Ref. [4] takes from Refs. [5] and [6])',
     r'The characteristic polynomial of the path over $\F$ with its factorisation, and the rule that gives the order of a matrix over $\F$ from its Jordan blocks, are in Ref.~\cite{VT}, which credits them to Refs.~\cite{Sutner} and \cite{GuanHe}.',
     r'The characteristic polynomial of the path over $\F$ and its factorisation are in Ref.~\cite{VT} (Theorems~3.1 to 3.6 there), which takes its Theorems~3.1 and 3.2 from Ref.~\cite{Sutner}. The rule that gives the order of a matrix over $\F$ from its Jordan blocks is Theorem~2.3 of Ref.~\cite{VT}, which attributes the relation to Ref.~\cite{GuanHe}.', 1),
    # ---------------------------------------------------------------- proofs
    ('O (a formula too wide for a line in the class of the journal: displayed)',
     r'By \eqref{eq:pifactor}, $l^N\pi_{N+1}(\tau)=(l\tau)^{2^v-1}\bigl(l^{(q-1)/2}g_q(\tau)\bigr)^{2^{v+1}}$, since $N=(2^v-1)+2^{v+1}(q-1)/2$.',
     r'By \eqref{eq:pifactor},' + NL + r'\[' + NL +
     r'l^N\pi_{N+1}(\tau)=(l\tau)^{2^v-1}\bigl(l^{(q-1)/2}g_q(\tau)\bigr)^{2^{v+1}},' + NL + r'\]' + NL +
     r'since $N=(2^v-1)+2^{v+1}(q-1)/2$.', 1),
    ('G3 (the values o(5) and o(7) shown)',
     r'found by computation in the fields with $2^4$ and $2^6$ elements.',
     r'because $G_5(l)=l^4+l^3+l^2+l+1$ and $G_7(l)=l^6+l^3+1=(l^9+1)/(l^3+1)$, whose roots have the orders $5$ and $9$.', 1),
    ('I1 (the letter v: Lemma 9)',
     r'has the vector $(1+M_U+\dots+M_U^{n-1})\,v(p)$.',
     r'has the vector $(1+M_U+\dots+M_U^{n-1})\,\vect(p)$.', 1),
    ('I1 (the letter v: proof of Theorem 2)',
     r"with $v(p')=\langle v(p),\mathsf q\rangle\mathsf q=\mathsf q$;",
     r"with $\vect(p')=\langle \vect(p),\mathsf q\rangle\mathsf q=\mathsf q$;", 1),
    ('L3 (a sentence that begins with a label)',
     r'(iii) is Lemma~\ref{lem:sign}.',
     r'Part (iii) is Lemma~\ref{lem:sign}.', 1),
    ('G2 (the matrix of the circuit of Ref. [8] derived)',
     r'and has the same order. It is the matrix of the circuit of Ref.~\cite{VK}, Eq.~(33).',
     r'and has the same order. It is the matrix of the circuit of Ref.~\cite{VK}, Eq.~(33), which on the ring is' + NL +
     r'\begin{equation}' + NL +
     r'U_f=\exp\Bigl(\frac{i\pi}{3\sqrt3}\sum_s(-X_s+Y_s-Z_s)\Bigr)\,\exp\Bigl(\frac{i\pi}{4}\sum_sZ_sZ_{s+1}\Bigr).' + NL +
     r'\label{eq:vk}' + NL + r'\end{equation}' + NL +
     r'Indeed, the one-site factor equals $\frac12\bigl(1+i(-X+Y-Z)\bigr)$, because $(-X+Y-Z)^2=3$, and conjugation by it sends $X$ to $Z$ and $Z$ to $-Y$.' + NL +
     r'The other factor fixes $Z_s$ and sends $X_s$ to a sign times $Z_{s-1}X_sZ_{s+1}$. So $U_fZ_sU_f^{-1}=-Y_s$ and $U_fX_sU_f^{-1}=\pm Y_{s-1}Z_sY_{s+1}$.' + NL +
     r'The vectors of these images, $(1\,|\,1)$ and $(u+u^{-1}\,|\,1+u+u^{-1})$, are the columns of $M_{\mathrm{SDKI}}$, and $U_f$ commutes with the translation.', 1),
    ('L1 (clauses that begin with a symbol: Lemma 14)',
     r'The order of $M_C$ over $R_f$ is: $3\cdot2^{\max(w-1,0)}$ if $d=1$; $2^{w+1}$ if $d=3$; and $2^w$ times the order of a root of $\lambda^2+(1+\zeta+\zeta^{-1})\lambda+1$ if $d>3$.',
     r'The order of $M_C$ over $R_f$ is $3\cdot2^{\max(w-1,0)}$ if $d=1$, it is $2^{w+1}$ if $d=3$, and it is $2^w$ times the order of a root of $\lambda^2+(1+\zeta+\zeta^{-1})\lambda+1$ if $d>3$.', 1),
    ('L1 (clauses that begin with a symbol: proof of Theorem 4)',
     r'is invariant under translation: $x$ and $z$ are $0$ or the all-ones vector $\Omega$.',
     r'is invariant under translation, so that $x$ and $z$ are $0$ or the all-ones vector $\Omega$.', 1),
    ('G1 (the reason for the invariance in Corollary 4)',
     r'The vector $\mathsf r$ of the string $R$ of Lemma~\ref{lem:residue} is invariant under translation, so both its components are $0$ or $\Omega$;',
     r'Since $U$ commutes with the translation, so does the string $R$ of Lemma~\ref{lem:residue}, as in the proof of Theorem~\ref{thm:D}. Its vector $\mathsf r$ is therefore invariant under translation, so both its components are $0$ or $\Omega$;', 1),
    ('I3 (the letter k in the proof of Lemma 15)',
     r'$k\mapsto L-k$ permutes the exponents',
     r'$j\mapsto L-j$ permutes the exponents', 1),
    ('I1 (the letter v: proof of Theorem 5, first place)',
     r'is a phase times a Pauli string with vector $S\,v(X_s)$.',
     r'is a phase times a Pauli string with vector $S\,\vect(X_s)$.', 1),
    ('I1 (the letter v: proof of Theorem 5, second place)',
     r'so $S\,v(X_s)\ne0$ by',
     r'so $S\,\vect(X_s)\ne0$ by', 1),
    ('G4 (a line in the proof of Theorem 7(a))',
     r'The order of $l$ modulo $\Phi$ is $N+1$ for $N\ge2$, and $l^{N+1}+1=(l+1)\Phi$ is not divisible by $\Phi^2$, while its square is; so the order of $M_0$ is $2(N+1)$.',
     r'The order of $l$ modulo $\Phi$ is $N+1$ for $N\ge2$, and the order modulo $\Phi^2$ is a multiple of it. Now $l^{N+1}+1=(l+1)\Phi$ is not divisible by $\Phi^2$, while its square is; so the order of $M_0$ is $2(N+1)$.', 1),
    ('I2 (the letter a in one sentence of the proof of Theorem 7(c))',
     r'With $N=2^ab$, $b$ odd, the factor $l+1$ has multiplicity $2^{a+1}$, the power of two in $2N$.',
     r'With $N=2^{\alpha}b$, $b$ odd, the factor $l+1$ has multiplicity $2^{\alpha+1}$, the power of two in $2N$.', 1),
    ('I1 (the letter v: proof of Theorem 7(d), first place)',
     r'$S\,v(X_j)=(\sigma u^j|\sigma u^j)$',
     r'$S\,\vect(X_j)=(\sigma u^j|\sigma u^j)$', 1),
    ('I1 (the letter v: proof of Theorem 7(d), second place)',
     r'the string with vector $S\,v(X_j)$;',
     r'the string with vector $S\,\vect(X_j)$;', 1),
    # ---------------------------------------------------------------- checks
    ('L1 (clauses that begin with a symbol: the list of checks)',
     r'(\texttt{facts3n} S3); $s=1,2,3$ for $N=2$ to $128$,',
     r'(\texttt{facts3n} S3); the sites $s=1,2,3$ for $N=2$ to $128$,', 1),
    ('G3 (the check of the two polynomials named)',
     r'Corollary~\ref{cor:families}: sizes up to $128$ (\texttt{facts3e}, \texttt{facts3n} S6).',
     r'Corollary~\ref{cor:families}: sizes up to $128$ (\texttt{facts3e}, \texttt{facts3n} S6); the polynomials $G_5$ and $G_7$ (\texttt{facts3p} S4).', 1),
    ('G2 (the check of the derivation named)',
     r'Corollary~\ref{cor:general}: the circuit of Ref.~\cite{VK} for $C=3$ to $130$ (\texttt{facts3m}).',
     r'Corollary~\ref{cor:general}: the circuit of Ref.~\cite{VK} for $C=3$ to $130$ (\texttt{facts3m}); its one-site gate and the images of $X_s$ and $Z_s$, dense for $C=3,4,5$ (\texttt{facts3p} S3).', 1),
    ('U4 (what the second implementation recomputes: the list of checks; the audits)',
     r'written from the stored results and recomputed by a second implementation (\texttt{facts3o}).',
     r'written from the stored results, with the orders $P(N)$ and $L(C)$ recomputed by a second implementation (\texttt{facts3o}).' + NL +
     r'\item The findings of the two audits were recomputed before the text was changed; the scripts are \texttt{facts3n} and \texttt{facts3p}.', 1),
    ('E1, U2 (the new quotation checks named)',
     r'(\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}); for Ref.~\cite{VK}',
     r'(\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}); for Ref.~\cite{VK}', 1),
    # ---------------------------------------------------------------- statements
    ('O (the statement on AI use: the auditor is a separate agent)',
     r'and that the proofs are audited by a separate instance of the model that has not seen the work.',
     r'and that the proofs are audited by a separate AI agent that has not seen the work.', 1),
    ('O (the statement on AI use: two audits)',
     r'One such audit was made, of the first version of the proofs; its findings and their outcomes are in the archive. \tocheck{The changes made after that audit, among them Corollary~\ref{cor:general}, and the new text of this draft have not been audited.}',
     r'Two such audits were made, of the first version of the proofs and of the first draft of this paper; the findings and the outcome of each are in the archive. \tocheck{The corrections made after the second audit have not been audited.}', 1),
    # ---------------------------------------------------------------- symbols (last: they act on the whole text)
    ('I5 (first audit F3: the polynomial g_q beside the field g)', r'g_q', r'\theta_q', 15),
    ('I5 (first audit F3: the matrix M_g of the ring without field)', r'M_g', r'M_{\mathrm{gl}}', 8),
    ('I5 (first audit F3: its order L_g)', r'L_g', r'L_{\mathrm{gl}}', 2),
    ('I5 (first audit F3: the string Pi beside the polynomials pi_n)', r'\Pi', r'\mathcal{Y}', 8),
]

ARTICLE_ONLY = [
    ('O (header of the file)',
     r'% T3_paper.tex   draft 0, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Assembled by build_T3_paper.py from T3_proofs.tex (version 2) and the fragments paper_*.tex.' + NL +
     r'% Not to be edited by hand: change a fragment or the build script and rebuild.',
     r'% T3_paper.tex   draft 1, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d1.py from draft 0 (T3_paper_d0.tex, assembled by build_T3_paper.py).' + NL +
     r'% Not to be edited by hand: later changes go into a new patch script.', 1),
    ('O (the draft number on the title page)',
     r'\date{Draft 0, 1 December 2026}', r'\date{Draft 1, 1 December 2026}', 1),
]

QUANTUM_ONLY = [
    ('O (header of the file)',
     r'% T3_paper_quantum.tex   the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Assembled by build_T3_paper.py. Not to be edited by hand.',
     r'% T3_paper_quantum.tex   draft 1: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d1.py from draft 0. Not to be edited by hand.', 1),
]


def rd(*parts):
    with open(os.path.join(HERE, *parts), encoding='utf-8') as fh:
        return fh.read()


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def apply(text, repl, name):
    for label, old, new, n in repl:
        got = text.count(old)
        assert got == n, ('wrong number of matches', name, label, got, n)
        text = text.replace(old, new)
    return text


art0 = rd('T3_paper_d0.tex')
qua0 = rd('quantum', 'T3_paper_quantum_d0.tex')
assert md5(art0) == 'd26d1ed34b72feb59c94f98b5cbbaf7c', md5(art0)
assert md5(qua0) == '7170d5b505f63c6ad9b45baaed85b8f7', md5(qua0)

art1 = apply(apply(art0, ARTICLE_ONLY, 'article'), COMMON, 'article')
qua1 = apply(apply(qua0, QUANTUM_ONLY, 'quantum'), COMMON, 'quantum')

for name, t in (('article', art1), ('quantum', qua1)):
    for gone in ('v(', 'g_q', 'M_g', 'L_g', r'\Pi', 'closed form'):
        assert t.count(gone) == 0, (name, gone, t.count(gone))
    # eleven places of draft 0 carried the old notation; the paragraph on the method names the
    # vector once more.  (The number was first typed as 11 here and the script stopped on it.)
    assert t.count(r'\vect(') == 12, (name, t.count(r'\vect('))
    assert t.count(r'\theta_q') == 15 and t.count(r'\mathcal{Y}') == 8, name
    assert t.count(r'\tocheck{') == 10, (name, t.count(r'\tocheck{'))
ia, iq = art1.index(r'\begin{abstract}'), qua1.index(r'\begin{abstract}')
assert art1[ia:] == qua1[iq:], 'the two versions differ after the title block'

with open(os.path.join(HERE, 'T3_paper_d1.tex'), 'w', encoding='utf-8') as fh:
    fh.write(art1)
with open(os.path.join(HERE, 'quantum', 'T3_paper_quantum_d1.tex'), 'w', encoding='utf-8') as fh:
    fh.write(qua1)

out = ['changes_d0_to_d1.txt   written by patch_T3_paper_d1.py', '',
       'From draft 0 (md5 %s) to draft 1 (md5 %s) of T3_paper.tex.' % (md5(art0), md5(art1)),
       'The same changes are made in the version for the class of the journal (md5 %s to %s).' % (md5(qua0), md5(qua1)),
       'E, U, I, G, L: findings of the second audit (AUDIT2_T3_paper_report.md). O: changes of the session.',
       '%d changes of the text, %d of the two headers and the date.' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)), '']
for k, (label, old, new, n) in enumerate(COMMON, 1):
    out += ['%d. %s   [%d place%s]' % (k, label, n, '' if n == 1 else 's'), '   old: ' + old.replace(NL, r' \n '),
            '   new: ' + new.replace(NL, r' \n '), '']
with open(os.path.join(HERE, 'changes_d0_to_d1.txt'), 'w', encoding='utf-8') as fh:
    fh.write(NL.join(out) + NL)
print('%d + %d replacements, each with the stated number of matches' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)))
print('T3_paper_d1.tex md5 %s   %d bytes' % (md5(art1), len(art1.encode('utf-8'))))
print('quantum/T3_paper_quantum_d1.tex md5 %s   %d bytes' % (md5(qua1), len(qua1.encode('utf-8'))))
sys.exit(0)
