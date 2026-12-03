#!/usr/bin/env python3
# patch_T3_paper_d5.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 5 of the paper from draft 4 by replacements, each of which must match exactly once.
#   T3_paper_d4.tex    md5 36ef6ee6975063a2a9e77eb567507644
# Output: T3_paper_d5.tex, changes_d4_to_d5.txt, and a copy under the name T3_paper.tex.
#
# Reasons for this draft.  (V) The author chose the venue on 1 December 2026: J. Phys. A.  The
# version in the class of the journal Quantum is no longer kept; this patch works on the article
# class only.  (L) Seven further papers were read; the gate is facts3s_partners_gate.py.  The numbers
# o(d) are the least common multiples of the "partners" of M. Zaidenberg, arXiv:0706.2228v2.
# (A) The abstract is shortened.  (O) Other changes of the session.
# Usage: python3 patch_T3_paper_d5.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'
AP = "'"

REPL = [
    ('V (header of the file)',
     r'% T3_paper.tex   draft 4, 1 December 2026' + NL +
     r'% Made by patch_T3_paper_d4.py from draft 3; the chain is build_T3_paper.py (draft 0), then the patches d1, d2, d3, d4.' + NL +
     r'% Not to be edited by hand: later changes go into a new patch script.' + NL +
     r'% Class: plain article for the draft. The class of the journal (quantumarticle) is to be applied' + NL +
     r'% when the package for submission is made; it was not installed where this draft was compiled.',
     r'% T3_paper.tex   draft 5, 1 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d5.py from draft 4; the chain is build_T3_paper.py (draft 0), then the patches d1 to d5.' + NL +
     r'% Not to be edited by hand: later changes go into a new patch script.' + NL +
     r'% Class: plain article. IOP Publishing accepts any common LaTeX class; its class iopjournal is optional.' + NL +
     r'% The version in the class of the journal Quantum is not kept from this draft on.'),
    ('V (the draft number on the title page)',
     r'\date{Draft 4, 1 December 2026}', r'\date{Draft 5, 1 December 2026}'),
    ('A (abstract: the source paper)',
     r'Anand, Valluri and Ghose computed the least such power, the recurrence period, for an open chain of $2$ to $10$ qubits; the nine values, from $8$ to $62$, are not monotonic in the number of qubits, and no formula was given.',
     r'Anand, Valluri and Ghose computed the least such power, the recurrence period, for an open chain of $2$ to $10$ qubits, and gave no formula.'),
    ('A (abstract: the chain)',
     r'doubled by the signs exactly when $3$ divides $N+1$. At every $N$ it is twice the weak period of the automaton. The order $P(N)$ is obtained from the factorisation of $N+1$ and from the multiplicative orders of the roots of explicit quadratic equations over finite fields.' + NL +
     r'For $N+1$ a power of two the period is $3(N+1)$.',
     r'doubled by the signs exactly when $3$ divides $N+1$. At every $N$ it is twice the weak period of the automaton, and it is $3(N+1)$ when $N+1$ is a power of two.'),
    ('A (abstract: the ring)',
     r'The order of its matrix is the period of the $\sigma^+$-automaton on a cycle, for which Sutner stated a formula without proof.' + NL +
     r'We prove a formula for every circumference, which differs from the stated one when the circumference is a power of two; we prove that the signs do not double the period, and that it coincides with the recurrence time of Sommers, Huse and Gullans for this automaton.',
     r'We prove a formula for the order of its matrix at every circumference; it agrees with a formula that Sutner stated without proof for the $\sigma^+$-automaton on a cycle, except at powers of two.' + NL +
     r'We prove that the signs do not double the period, and that it coincides with the recurrence time of Sommers, Huse and Gullans for this automaton.'),
    ('L (introduction, scope: the partners)',
     r'they correspond to the depths of Ref.~\cite{Sutner}, where their computation other than by brute force is posed as an open problem.',
     r'they correspond to the depths of Ref.~\cite{Sutner}, where their computation other than by brute force is posed as an open problem, and to the partners of Ref.~\cite{Zaidenberg} (Sec.~\ref{sec:related}).'),
    ('L (relation to earlier work: Barua and Ramakrishnan, now read)',
     r'For the weak period at these sizes it cites a conjecture of its author from 1988 and a first proof by Barua and Ramakrishnan in 1996.',
     r'For the weak period at these sizes it cites a conjecture of its author from 1988 and a first proof by Barua and Ramakrishnan~\cite{BR}. Corollary~4.7 of Ref.~\cite{BR} states that for $m=2^k-1$ the least $n\ge m$ for which the kernel of the $\sigma^+$-automaton on the $m\times n$ grid has the dimension $m$ is $n=m+(m+1)/2$; then $n+1=3\cdot2^{k-1}$.'),
    ('L (relation to earlier work: the numbers o(d) are least common multiples of partners; the first-order rules; the open mark narrowed)',
     r'\tocheck{The literature on $\sigma$-automata after Ref.~\cite{Sutner} has not been read for this draft. Found by title only, in a search of 1 December 2026: M.~Hunziker, A.~Machiavelo and J.~Park, Chebyshev polynomials over finite fields and reversibility of $\sigma$-automata on square grids, Theor. Comput. Sci. 320, 465 (2004); the survey arXiv:0706.2228 on periodic harmonic functions on lattices in positive characteristic; and, for Clifford automata on rings of size $2^k$, H.~Poulsen Nautrup and H.~J.~Briegel, arXiv:2312.13185. They are to be examined for statements on the periods before submission.}',
     r'\paragraph{The numbers $o(d)$.}' + NL +
     r'The equation that defines $o(d)$ is known from the study of harmonic functions on lattices over fields of characteristic two.' + NL +
     r'In the survey of Zaidenberg~\cite{Zaidenberg} two odd numbers $m$ and $n$ are called partners if $\xi+\xi^{-1}=1+\eta+\eta^{-1}$ holds for a root of unity $\xi$ of exact order $m$ and a root of unity $\eta$ of exact order $n$. The relation is symmetric: the equation is $x+x^{-1}+y+y^{-1}=1$, which defines an elliptic curve.' + NL +
     r'The partners form a graph on the odd numbers, introduced there after a suggestion of D.~Zagier, in which an edge is labelled by half the number of solutions.' + NL +
     r'In these terms $o(d)$ is the least common multiple of the partners of $d$.' + NL +
     r'The proof of Proposition~1.15 of Ref.~\cite{Zaidenberg}, a proposition credited there to Zagier, shows that partners have the same suborder $r$ of $2$, the least $r\ge1$ with $2^r\equiv\pm1$ modulo the number, so that each of them divides $2^{2r}-1$; this contains Remark~\ref{rem:o}.' + NL +
     r'The figures of Ref.~\cite{Zaidenberg} show the graph for $r\le12$. For the $19$ odd numbers with $2\le r\le8$, from $5$ to $257$, the partners and the labels computed here are those of its Figure~1. For example $7$ and $9$ are partners of each other only, which gives $o(7)=9$ and $o(9)=7$, and $17$ has the partners $15$ and $17$, which gives $o(17)=255$.' + NL +
     r'The subject of Ref.~\cite{Zaidenberg} is the existence of nonzero harmonic functions on tori; the periods of the recurrence are not treated there.' + NL + NL +
     r'The first-order rules, in which one pattern alone determines the next, pose a different problem. For the rules $150$ and $90$ with fixed and with periodic boundary Sutner~\cite{Sutner2} determines the nilpotent and the regular part of the automaton and the order of the regular part; the rule for the order of a matrix used there is that of Lemma~\ref{lem:order}.' + NL +
     r'\tocheck{Not read: M.~Hunziker, A.~Machiavelo and J.~Park, Chebyshev polynomials over finite fields and reversibility of $\sigma$-automata on square grids, Theor. Comput. Sci. 320, 465 (2004). As described in Ref.~\cite{Zaidenberg}, its results concern the existence of harmonic functions on square toric boards. To be read before submission.}'),
    ('L (the automaton on a ring: Poulsen Nautrup and Briegel, and the period of their fractal example)',
     r'None of these three papers gives a period on a ring of general size.',
     r'None of these three papers gives a period on a ring of general size.' + NL +
     r'Poulsen Nautrup and Briegel~\cite{PNB} state that a fractal automaton on a ring of size $2^k$ returns to the identity after a number of steps of the order of the size (their Lemma~1).' + NL +
     r'Their fractal example, $X_i\mapsto X_{i-1}Z_iX_{i+1}$ and $Z_i\mapsto X_{i-1}Y_iX_{i+1}$ (their Eq.~(3)), has the matrix $\mathsf c\,M_C\,\mathsf c^{-1}$ with $\mathsf c=\bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)$.' + NL +
     r'By Corollary~\ref{cor:general} every Clifford unitary on the ring that commutes with the translation and has these images up to signs has the recurrence period $L(C)$, at every $C\ge3$. This is $3C/2$ at $C=2^k$; at the other sizes it follows Table~\ref{tab:ring}, for instance $510$ at $C=15$ and $25165821$ at $C=47$.'),
    ('L (tools: the rule for the order)',
     r'The rule that gives the order of a matrix over $\F$ from its Jordan blocks is Theorem~2.3 of Ref.~\cite{VT}, which attributes the relation to Ref.~\cite{GuanHe}.',
     r'The rule that gives the order of a matrix over $\F$ from its minimal polynomial is used in Ref.~\cite{Sutner2}; in the language of Jordan blocks it is Theorem~2.3 of Ref.~\cite{VT}, which attributes the relation to Ref.~\cite{GuanHe}.'),
    ('L (after Lemma 6)',
     r'The same statement in the language of Jordan blocks is Theorem~2.3 of Ref.~\cite{VT}, where it is credited to Ref.~\cite{GuanHe}.',
     r'The same statement is used in Ref.~\cite{Sutner2} for the order of an additive automaton on a generalised eigenspace. In the language of Jordan blocks it is Theorem~2.3 of Ref.~\cite{VT}, where it is credited to Ref.~\cite{GuanHe}.'),
    ('L (Remark 1: the credit)',
     r'so it lies in the field with $2^k$ elements, and $\lambda$ lies in the field with $2^{2k}$ elements.' + NL + r'\end{rem}',
     r'so it lies in the field with $2^k$ elements, and $\lambda$ lies in the field with $2^{2k}$ elements.' + NL +
     r'The statement is contained in the proof of Proposition~1.15 of Ref.~\cite{Zaidenberg}, a proposition credited there to D.~Zagier (Sec.~\ref{sec:related}).' + NL + r'\end{rem}'),
    ('V (checks: how the work was produced, as the policy of the publisher asks for the methods)',
     r'The general Lemmas~\ref{lem:order}, \ref{lem:residue}, \ref{lem:twist}, \ref{lem:local} and \ref{lem:vanish} have no check of their own.',
     r'The derivations and the scripts were produced with an AI model under the direction of the author; this is described in the AI disclosure statement in the Acknowledgments.' + NL +
     r'The general Lemmas~\ref{lem:order}, \ref{lem:residue}, \ref{lem:twist}, \ref{lem:local} and \ref{lem:vanish} have no check of their own.'),
    ('L (the list of checks: the partners and the example of Poulsen Nautrup and Briegel)',
     r'the orders for the rule $\sigma$ (\texttt{facts3r} N0 to N5).',
     r'the orders for the rule $\sigma$ (\texttt{facts3r} N0 to N5).' + NL +
     r'\item The numbers $o(d)$ as least common multiples of partners, and the suborders of the partners, for odd $d$ from $5$ to $129$; the partners and the labels for the suborders $2$ to $8$ against Figure~1 of Ref.~\cite{Zaidenberg}; the matrix of the example of Ref.~\cite{PNB} and its order for $C=3$ to $130$ (\texttt{facts3s} N1 to N4).'),
    ('L (the sentence on the quoted statements)',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,Sutner,RCB,VK,AVDG,SVW,GUWZ,G} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}, \texttt{facts3r});',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,Sutner,RCB,VK,AVDG,SVW,GUWZ,G,Zaidenberg,Sutner2,BR,PNB} were checked against the text of the PDFs (\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}, \texttt{facts3r}, \texttt{facts3s});'),
    ('L (page images)',
     r'so its formulas (6) and (7) were also read on the page images.',
     r'so its formulas (6) and (7) were also read on the page images. The same was done for Figure~1 of Ref.~\cite{Zaidenberg} and for Corollary~4.7 of Ref.~\cite{BR}, whose PDF is a scan.'),
    ('L (open questions: the curve)',
     r'To compute these orders, the depths of Ref.~\cite{Sutner}, other than by brute force is the open problem~7.2 of that reference.',
     r'To compute these orders, the depths of Ref.~\cite{Sutner}, other than by brute force is the open problem~7.2 of that reference.' + NL +
     r'In the terms of Ref.~\cite{Zaidenberg} they are the orders of the coordinates of the points of the curve $x+x^{-1}+y+y^{-1}=1$ over the algebraic closure of $\F$.'),
    ('V (data availability statement)',
     r'\section*{Data and code}' + NL +
     r'The scripts of all checks, their outputs, and the dated predictions written before the runs are in the archive \tocheck{repository and DOI, to be assigned at deposit}.',
     r'\section*{Data availability statement}' + NL +
     r'The data that support the findings of this study are the scripts of all checks, their outputs, and the dated predictions written before the runs. They are openly available in the archive \tocheck{repository and DOI, to be assigned at deposit}.'),
    ('V (the AI disclosure statement stands in the Acknowledgments)',
     r'\section*{Author contribution and use of AI tools}' + NL +
     r'\tocheck{Draft of the statement. To be completed and confirmed by the author.}' + NL +
     r'The derivations, the scripts, the checks and the text of this paper were produced with the AI model Claude (Anthropic) in sessions directed by the author, under a written protocol of the author.',
     r'\section*{Acknowledgments}' + NL +
     r'\paragraph{AI disclosure statement.}' + NL +
     r'\tocheck{Draft of the statement. To be completed and confirmed by the author. The policy of IOP Publishing asks that it names the tool, says how it was used, and says how far the author verified its outputs.}' + NL +
     r'The derivations, the scripts, the checks and the text of this paper were produced with the AI model Claude (Anthropic) in sessions directed by the author, under a written protocol of the author.' + NL +
     r'\tocheck{Model versions, to be confirmed by the author: the sessions of 1 December 2026 ran on Claude Fable 5.2; the audits were made by agents of the Opus class of the same provider.}'),
    ('V, O (what is not audited; the references are to be verified by the author)',
     r'\tocheck{The corrections made after the third audit, and the revision that followed the reading of Ref.~\cite{Sutner} (draft~4), have not been audited.}',
     r'\tocheck{The corrections made after the third audit, and the revisions that followed the reading of Ref.~\cite{Sutner} and of the later literature (drafts~4 and 5), have not been audited.}' + NL +
     r'\tocheck{The reference list was compiled by the model from the PDF files supplied by the author. The policy of IOP Publishing does not allow such tools to generate reference lists and asks the authors to verify every cited source: each entry is to be checked by the author against its source.}'),
    ('V (other acknowledgments)',
     r'\section*{Acknowledgments}' + NL + r'\tocheck{To be written by the author.}',
     r'\paragraph{Other acknowledgments.}' + NL + r'\tocheck{To be written by the author.}'),
    ('L (the bibliography: four entries)',
     r'\bibitem{G} J.~G\"utschow, Entanglement generation of Clifford quantum cellular automata, Appl. Phys. B \textbf{98}, 623 (2010); arXiv:1001.1062v1.',
     r'\bibitem{G} J.~G\"utschow, Entanglement generation of Clifford quantum cellular automata, Appl. Phys. B \textbf{98}, 623 (2010); arXiv:1001.1062v1.' + NL +
     r'\bibitem{Zaidenberg} M.~Zaidenberg, Periodic harmonic functions on lattices and points count in positive characteristic, arXiv:0706.2228v2 (2007).' + NL +
     r'\bibitem{Sutner2} K.~Sutner, Decomposition of additive cellular automata, Complex Systems \textbf{13}, 245 (2001).' + NL +
     r'\bibitem{BR} R.~Barua and S.~Ramakrishnan, $\sigma$-game, $\sigma^+$-game and two-dimensional additive cellular automata, Theor. Comput. Sci. \textbf{154}, 349 (1996).' + NL +
     r'\bibitem{PNB} H.~Poulsen Nautrup and H.~J.~Briegel, Measurement-based quantum computation from Clifford quantum cellular automata, arXiv:2312.13185v2 (2024).'),
]


def rd(*parts):
    with open(os.path.join(HERE, *parts), encoding='utf-8') as fh:
        return fh.read()


def wr(text, *parts):
    with open(os.path.join(HERE, *parts), 'w', encoding='utf-8') as fh:
        fh.write(text)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


d4 = rd('T3_paper_d4.tex')
assert md5(d4) == '36ef6ee6975063a2a9e77eb567507644', md5(d4)
d5 = d4
for label, old, new in REPL:
    got = d5.count(old)
    assert got == 1, ('not exactly one match', label, got)
    d5 = d5.replace(old, new)

assert d5.count(r'\tocheck{') == 11, d5.count(r'\tocheck{')
assert d5.count(r'\section*{Acknowledgments}') == 1 and d5.count(r'\section*{Data availability statement}') == 1
for lab in (r'\bibitem{Zaidenberg}', r'\bibitem{Sutner2}', r'\bibitem{BR}', r'\bibitem{PNB}'):
    assert d5.count(lab) == 1, lab
for key in ('Zaidenberg', 'Sutner2', 'BR', 'PNB'):
    assert d5.count('{' + key + '}') + d5.count(',' + key + ',') + d5.count(',' + key + '}') >= 2, key
assert 'quantumarticle' not in d5 and 'Author contribution and use of AI tools' not in d5

wr(d5, 'T3_paper_d5.tex')
wr(d5, 'T3_paper.tex')
out = ['changes_d4_to_d5.txt   written by patch_T3_paper_d5.py', '',
       'From draft 4 (md5 %s) to draft 5 (md5 %s) of the paper, article class.' % (md5(d4), md5(d5)),
       'V: the venue, J. Phys. A, and what its publisher asks. L: the literature read on 1 December 2026 (seven papers).',
       'A: the abstract. O: other changes of the session.  %d changes.' % len(REPL), '']
for k, (label, old, new) in enumerate(REPL, 1):
    out += ['%d. %s' % (k, label), '   old: ' + old.replace(NL, r' \n '), '   new: ' + new.replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d4_to_d5.txt')
print('%d replacements, each matched exactly once' % len(REPL))
print('T3_paper_d5.tex md5 %s   %d bytes' % (md5(d5), len(d5.encode('utf-8'))))
sys.exit(0)
