#!/usr/bin/env python3
# patch_T3_paper_d9.py   (quantum-emergence session, topic T3, 2 December 2026)
#
# Makes draft 9 of the paper and of the supplement from draft 8, by replacements that must match
# the stated number of times (once unless a number is given).
#   T3_paper_d8.tex        md5 b7c56502670e27029c658cb50428945a
#   T3_supplement_d8.tex   md5 9e80aa3b4cbe37ec0a465f5f688a1e68
# Output: T3_paper_d9.tex (copy: T3_paper.tex), T3_supplement_d9.tex (copy: T3_supplement.tex),
# changes_d8_to_d9.txt.
#
# Reasons.  (S) The two sources that the author supplied as files on 2 December: Martin, Odlyzko and
# Wolfram (1984) and Raussendorf (2005), read in full; gate facts3z, parts Z1 to Z6.
# (R) The second review (audit/REVIEW2_T3_paper_outcomes.md; gate facts3z, part Z7).
# (M) Header and version.
# Usage: python3 patch_T3_paper_d9.py
# Compile the paper first, then the supplement, in the same folder (package xr-hyper).

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'

REPL = [
    ('M (header of the file)',
     r'% T3_paper.tex   draft 8, 2 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d8.py from draft 7; the chain is build_T3_paper.py (draft 0), then the patches d1 to d8.',
     r'% T3_paper.tex   draft 9, 2 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d9.py from draft 8; the chain is build_T3_paper.py (draft 0), then the patches d1 to d9.'),
    ('M (the number of the version in the properties of the PDF)',
     r'\hypersetup{pdfsubject={Version 8 of 2 December 2026}}',
     r'\hypersetup{pdfsubject={Version 9 of 2 December 2026}}'),
    ('R (introduction: the rule for the phases i and -i, which the abstract announces, stated where the reader first meets it)',
     r'$U_F^{\Trec(N)}$ is the identity if $N$ is odd or $3$ divides $N+1$, and it is $i$ or $-i$ otherwise (Theorem~\ref{thm:phase});',
     r'$U_F^{\Trec(N)}$ is the identity if $N$ is odd or $3$ divides $N+1$, and otherwise it is $\bigl(\tfrac{3}{N+1}\bigr)(-i)^{\Trec(N)/2}$, which is $i$ or $-i$, with the Jacobi symbol $\bigl(\tfrac{3}{N+1}\bigr)$ equal to $1$ if $N+1\equiv\pm1$ and to $-1$ if $N+1\equiv\pm5$ modulo $12$ (Theorem~\ref{thm:phase});'),
    ('R (after Theorem 2: where the statement on the fixed vectors is proved)',
     r'Hence $\Trec(N)=2P(N)$ if $3$ divides $N+1$ and $\Trec(N)=P(N)$ otherwise.' + NL + r'\end{thm}',
     r'Hence $\Trec(N)=2P(N)$ if $3$ divides $N+1$ and $\Trec(N)=P(N)$ otherwise.' + NL + r'\end{thm}' + NL +
     r'Parts (i) and (ii) rest on the fixed vectors of $M$: there is none other than zero unless $3$ divides $N+1$, and then the only one is the vector of $Q$ (Lemma~\ref{lem:fix}).'),
    ('R (after Theorem 7: why the field 3 pi/4 gives the period of pi/4)',
     r'since $g$ and $g+\pi$ give the same operator up to a phase,' + NL + r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover them.',
     r'since $g$ and $g+\pi$ give the same operator up to a phase,' + NL + r'Theorems~\ref{thm:B} and \ref{thm:G}(a,b) cover them.' + NL +
     r'The operator for $g=3\pi/4$ is, up to a phase, that for $g=\pi/4$ times the Pauli string $\prod_jX_j$; this string commutes with $Q$ when $3$ divides $N+1$, which is why part (b) repeats Theorem~\ref{thm:B}.'),
    ('S (results: the credit to Raussendorf, after his paper was read in full)',
     r'For $g=0$ the recurrence after $2(N+1)$ steps that Theorem~\ref{thm:G}(a) states follows from a result of Raussendorf~\cite{Raussendorf} (Sec.~\ref{sec:related}).',
     r'For $g=0$ the period of Theorem~\ref{thm:G}(a) is in substance in a paper of Raussendorf~\cite{Raussendorf} (Sec.~\ref{sec:related}).'),
    ('S (relation to earlier work, the rule sigma: the periods on the cycle are in the paper of 1984)',
     r'These are the orders of the matrices in Theorem~\ref{thm:G}(a) and (d).',
     r'These are the orders of the matrices in Theorem~\ref{thm:G}(a) and (d).' + NL +
     r'The periods on the cycle are already in Sec.~4E of Ref.~\cite{MOW}, which gives the maximal cycle length of the second-order rule with $x+x^{-1}$ and two values per site as $N$ for even $N$ and $2N$ for odd $N$; the proof is said there to be simple and is not given.'),
    ('S (relation to earlier work, the chain with g = 0: the matrix of the transition function)',
     r'for computation by translation-invariant operations on a chain (his Eq.~(1)).',
     r'for computation by translation-invariant operations on a chain (his Eq.~(1)); its action on Pauli strings is the matrix of his Eq.~(9).'),
    ('S (the same paragraph: the cycle of 2(N+1) steps, the remark on the total spin and what follows from it; the sentence of draft 8 gave his paper too little)',
     r'His Eq.~(3) states that $T^{N+1}$ is the reflection that sends the state of the chain into its mirror image. For $g=0$ it gives $U_F^{2(N+1)}=(-i)^{(N+1)^2}$, which is the recurrence of Theorem~\ref{thm:G}(a) with its phase; that no smaller power of $U_F$ is a multiple of the identity follows from the order $2(N+1)$ of the matrix, found in the proof of that theorem.' + NL +
     r'The case $g=\pi/2$ is not covered by it: there the power $N+1$ carries signs for odd $N\ge3$.',
     r'His Eq.~(3), proved in his appendix, states that $T^{N+1}$ is the reflection that sends the state of the chain into its mirror image, and he notes that a full cycle, after which $T$ returns to the identity, takes $2(N+1)$ steps.' + NL +
     r'He also remarks, without proof, that for the chain started with all qubits in the state $|0\rangle$ the expectation of $\sum_jZ_j$ after $t$ steps is $N$ if $N+1$ divides $t$ and zero otherwise; it follows that no power of $T$ below the $2(N+1)$-th is a multiple of the identity.' + NL +
     r'For $g=0$ the period of Theorem~\ref{thm:G}(a) is therefore in that paper in substance, and \eqref{eq:g0} adds the phase: $U_F^{2(N+1)}=(-i)^{(N+1)^2}$.' + NL +
     r'The case $g=\pi/2$ is not covered by it: there the power $N+1$ carries signs for odd $N\ge3$. The proof in Sec.~\ref{sec:other} obtains the period for both values from the order of the matrix.'),
    ('S (after Corollary 3: the embedding of the chain in the ring, with the two papers that have it)',
     r'\begin{proof} Compare \eqref{eq:C} for $w=v+1$, $c=q$ with \eqref{eq:A} in the three cases of $e$. \end{proof}',
     r'\begin{proof} Compare \eqref{eq:C} for $w=v+1$, $c=q$ with \eqref{eq:A} in the three cases of $e$. \end{proof}' + NL +
     r'That $P(N)$ divides $L(2(N+1))$ can be seen without the formulas. Number the sites of the ring of $2(N+1)$ sites from $0$. The vectors that are invariant under the reflection $j\mapsto -j$ and vanish at the sites $0$ and $N+1$ are sent to vectors of the same kind by the multiplication by $1+u+u^{-1}$, which acts on their entries at the sites $1,\dots,N$ as $1+A$. So $M$ is the restriction of $M_{2(N+1)}$ to the pairs of such vectors.' + NL +
     r'For rules of first order this embedding of a chain with fixed ends is in Sec.~4F of Ref.~\cite{MOW}; the appendix of Ref.~\cite{Raussendorf} solves the recurrence with $x+x^{-1}$ on the chain by the same folding.'),
    ('S (proof of Theorem 7(a): the matrix is that of Raussendorf)',
     r'(a) Let $M_0=\begin{pmatrix}A&1\\1&0\end{pmatrix}$. As in Lemma~\ref{lem:cyclic}, with $B=A$,',
     r'(a) Let $M_0=\begin{pmatrix}A&1\\1&0\end{pmatrix}$; with the two halves of the coordinates exchanged it is the matrix of Eq.~(9) of Ref.~\cite{Raussendorf}. As in Lemma~\ref{lem:cyclic}, with $B=A$,'),
    ('S (proof of Theorem 7(d): the order of the matrix was stated in 1984)',
     r'as stated in Ref.~\cite{SNBER}. Let $S$ be the sum over a period.',
     r'as stated in Refs.~\cite{SNBER,MOW}. Let $S$ be the sum over a period.'),
    ('R (section on the checks: two reviews)',
     r'The findings of the four audits, of one review and of the report of the second AI agent were recomputed before the text was changed.',
     r'The findings of the four audits, of two reviews and of the report of the second AI agent were recomputed before the text was changed.'),
    ('S (section on the checks: how the two files were read)',
     r'The same was done for Figure~1 of Ref.~\cite{Zaidenberg} and for Corollary~4.7 of Ref.~\cite{BR}, whose PDF is a scan.',
     r'The same was done for Figure~1 of Ref.~\cite{Zaidenberg} and for Corollary~4.7 of Ref.~\cite{BR}, whose PDF is a scan. The file of Ref.~\cite{MOW} is a scan as well, and the formula quoted from its Sec.~4E was read on the page image; for Ref.~\cite{Raussendorf} the arXiv version~2 was read.'),
    ('S, R (AI disclosure statement: what has not been audited)',
     r'The corrections that answer the fourth audit were checked by scripts and have not been audited again.',
     r'The corrections that answer the fourth audit, and the changes of the ninth draft, which followed a second review and the reading of two sources, were checked by scripts and have not been audited again.'),
    ('S (AI disclosure statement: the two references are now files supplied by the author)',
     r'References~\cite{MOW} and \cite{Raussendorf}, to which the second agent pointed, were read on the web, the first in a reprint and the second in its arXiv version.',
     r'References~\cite{MOW} and \cite{Raussendorf} were pointed out by the second agent; the author then supplied their files, and what is said of them here was compared with these files as for the other references.'),
]

SREPL = [
    ('M (header of the file)',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 8, 2 December 2026',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 9, 2 December 2026'),
    ('R (which results come from more than one program)',
     r'\ref{P-lem:local} and \ref{P-lem:vanish} have no check of their own.' + NL + r'\begin{itemize}',
     r'\ref{P-lem:local} and \ref{P-lem:vanish} have no check of their own.' + NL +
     r'Several results were obtained by more than one program. The orders $P(N)$ and $L(C)$ were recomputed by a second implementation (\texttt{facts3o}). The four auditors and the second AI agent named in the paper wrote programs of their own, which are in the archive (the folders \texttt{audit/auditor\_files} to \texttt{audit/auditor4\_files} and \texttt{audit/suggest\_agent\_files}). Where an item below names tableaux, dense matrices or exact integer matrices side by side, these are separate computations of the same statement.' + NL +
     r'\begin{itemize}'),
    ('S (the statements quoted from the references: the two new files)',
     r'\texttt{facts3s}, \texttt{facts3t} T6).',
     r'\texttt{facts3s}, \texttt{facts3t} T6, \texttt{facts3z} Z1, Z2).'),
    ('S, R (new items: the checks made with the gate of the two sources and of the second review)',
     r'(\texttt{facts3y} Y1, Y2, Y5).' + NL + r'\end{itemize}',
     r'(\texttt{facts3y} Y1, Y2, Y5).' + NL +
     r'\item The statements of Sec.~\ref{P-sec:related} on Ref.~\cite{Raussendorf}: the signal of the total spin of its remark~2, for $N=2$ to $64$ and every number of steps up to $2(N+1)$, with the consequence that no smaller power of the transition function is a multiple of the identity; the matrix of its Eq.~(9) for $N=2$ to $64$ (\texttt{facts3z} Z3, Z4).' + NL +
     r'\item The order for the rule with $x+x^{-1}$ on rings of $3$ to $130$ sites, as Ref.~\cite{MOW} states it for two values per site; the embedding of the chain in the ring of $2(N+1)$ sites described after Corollary~\ref{P-cor:chainring}, for $N=2$ to $40$ (\texttt{facts3z} Z5, Z6).' + NL +
     r'\item The points of a second review, of draft~8, were recomputed; none led to the correction of a statement (\texttt{facts3z} Z7).' + NL +
     r'\end{itemize}'),
]
N_MARKS = 0


def rd(*parts):
    with open(os.path.join(HERE, *parts), encoding='utf-8') as fh:
        return fh.read()


def wr(text, *parts):
    with open(os.path.join(HERE, *parts), 'w', encoding='utf-8') as fh:
        fh.write(text)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def apply(text, repl):
    for item in repl:
        label, old, new = item[0], item[1], item[2]
        want = item[3] if len(item) > 3 else 1
        got = text.count(old)
        assert got == want, ('wrong number of matches', label, got, want)
        text = text.replace(old, new)
    return text


def bibblock(t):
    return t[t.index(r'\begin{thebibliography}'):t.index(r'\end{thebibliography}') + len(r'\end{thebibliography}')]


def first_citations(t):
    body = t[t.index(r'\begin{document}'):t.index(r'\begin{thebibliography}')]
    order = []
    for grp in re.findall(r'\\cite\{([^}]+)\}', body):
        for k in grp.split(','):
            if k.strip() not in order:
                order.append(k.strip())
    return order


def reorder_list(t, order):
    blk = bibblock(t)
    lines = blk.split(NL)
    items = lines[1:-1]
    assert all(x.startswith(r'\bibitem{') for x in items)
    keys = [re.match(r'\\bibitem\{([^}]+)\}', x).group(1) for x in items]
    assert sorted(keys) == sorted(order), sorted(set(keys) ^ set(order))
    return t.replace(blk, NL.join([lines[0]] + [items[keys.index(k)] for k in order] + [lines[-1]])), keys


d8 = rd('T3_paper_d8.tex')
s8 = rd('T3_supplement_d8.tex')
assert md5(d8) == 'b7c56502670e27029c658cb50428945a', md5(d8)
assert md5(s8) == '9e80aa3b4cbe37ec0a465f5f688a1e68', md5(s8)
d9 = apply(d8, REPL)
assert d9.count(r'\tocheck') == N_MARKS, d9.count(r'\tocheck')
OLD_ORDER = re.findall(r'\\bibitem\{([^}]+)\}', d9)
ORDER = first_citations(d9)
d9, _ = reorder_list(d9, ORDER)
assert first_citations(d9) == ORDER == re.findall(r'\\bibitem\{([^}]+)\}', d9)

s9 = apply(s8, SREPL)
assert bibblock(s8) == bibblock(d8)
s9 = s9.replace(bibblock(s8), bibblock(d9))
labels = set(re.findall(r'\\label\{([^}]+)\}', d9))
used = set(re.findall(r'\\(?:eq)?ref\{P-([^}]+)\}', s9))
assert used and used <= labels, sorted(used - labels)
assert s9.count(r'\tocheck') == 0

wr(d9, 'T3_paper_d9.tex')
wr(d9, 'T3_paper.tex')
wr(s9, 'T3_supplement_d9.tex')
wr(s9, 'T3_supplement.tex')
out = ['changes_d8_to_d9.txt   written by patch_T3_paper_d9.py', '',
       'Paper: from draft 8 (md5 %s) to draft 9 (md5 %s).' % (md5(d8), md5(d9)),
       'Supplement: from draft 8 (md5 %s) to draft 9 (md5 %s); its reference list is that of the paper.' % (md5(s8), md5(s9)),
       'S: the two sources supplied as files (Martin, Odlyzko and Wolfram 1984; Raussendorf 2005). R: the second review. M: header and version.',
       '%d replacements in the paper, %d in the supplement. Open marks left in the paper: %d.' % (len(REPL), len(SREPL), N_MARKS),
       'The reference list is in the order of first citation: %s.' % ('unchanged' if ORDER == OLD_ORDER else 'changed, ' + ' '.join(ORDER)), '',
       'PAPER', '']
for name, repl in (('', REPL), ('S', SREPL)):
    if name:
        out += ['SUPPLEMENT', '']
    for k, item in enumerate(repl, 1):
        n = item[3] if len(item) > 3 else 1
        out += ['%s%d. %s%s' % (name, k, item[0], '' if n == 1 else '   [%d places]' % n),
                '   old: ' + item[1].replace(NL, r' \n '), '   new: ' + item[2].replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d8_to_d9.txt')
print('%d + %d replacements with the stated numbers of matches; open marks left: %d' % (len(REPL), len(SREPL), N_MARKS))
print('T3_paper_d9.tex md5 %s   %d bytes' % (md5(d9), len(d9.encode('utf-8'))))
print('T3_supplement_d9.tex md5 %s   %d bytes' % (md5(s9), len(s9.encode('utf-8'))))
sys.exit(0)
