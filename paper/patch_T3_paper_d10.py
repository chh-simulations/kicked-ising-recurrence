#!/usr/bin/env python3
# patch_T3_paper_d10.py   (quantum-emergence session, topic T3, 3 December 2026)
#
# Makes draft 10 of the paper and of the supplement from draft 9, by replacements that must match
# the stated number of times (once unless a number is given).
#   T3_paper_d9.tex        md5 e512a4e63122dac7fb37937a27dbc98b
#   T3_supplement_d9.tex   md5 adc1cb9b389f483bd7cf6a1c4726a168
# Output: T3_paper_d10.tex (copy: T3_paper.tex), T3_supplement_d10.tex (copy: T3_supplement.tex),
# changes_d9_to_d10.txt.
#
# Reasons.  (A) The fifth audit, of draft 9 (audit/AUDIT5_T3_paper_outcomes.md; gate facts4a), with
# the name of the finding.  (P) The public copy of the scripts: the repository is named beside the
# Zenodo record.  (M) Header, date and version.
# Usage: python3 patch_T3_paper_d10.py
# Compile the paper first, then the supplement, in the same folder (package xr-hyper).

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'
REPO = r'\url{https://github.com/chh-simulations/kicked-ising-recurrence}'

REPL = [
    ('M (header of the file)',
     r'% T3_paper.tex   draft 9, 2 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d9.py from draft 8; the chain is build_T3_paper.py (draft 0), then the patches d1 to d9.',
     r'% T3_paper.tex   draft 10, 3 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d10.py from draft 9; the chain is build_T3_paper.py (draft 0), then the patches d1 to d10.'),
    ('M (the number of the version in the properties of the PDF)',
     r'\hypersetup{pdfsubject={Version 9 of 2 December 2026}}',
     r'\hypersetup{pdfsubject={Version 10 of 3 December 2026}}'),
    ('M (the date on the title page)',
     r'\date{2 December 2026\\[2pt]',
     r'\date{3 December 2026\\[2pt]'),
    ('A, L1 (introduction: the sentence with the rule for the phase was too long to be read aloud; it is now four sentences)',
     r'The phase at the recurrence follows from the trace of one step (Sec.~\ref{sec:phase}): $U_F^{\Trec(N)}$ is the identity if $N$ is odd or $3$ divides $N+1$, and otherwise it is $\bigl(\tfrac{3}{N+1}\bigr)(-i)^{\Trec(N)/2}$, which is $i$ or $-i$, with the Jacobi symbol $\bigl(\tfrac{3}{N+1}\bigr)$ equal to $1$ if $N+1\equiv\pm1$ and to $-1$ if $N+1\equiv\pm5$ modulo $12$ (Theorem~\ref{thm:phase}); on the ring $U_C^{L(C)}=e^{3\pi i\,CL(C)/4}$ (Theorem~\ref{thm:phasering}).',
     r'The phase at the recurrence follows from the trace of one step (Sec.~\ref{sec:phase}). By Theorem~\ref{thm:phase}, $U_F^{\Trec(N)}$ is the identity if $N$ is odd or $3$ divides $N+1$, and otherwise it is $\bigl(\tfrac{3}{N+1}\bigr)(-i)^{\Trec(N)/2}$, which is $i$ or $-i$. The Jacobi symbol $\bigl(\tfrac{3}{N+1}\bigr)$ is $1$ if $N+1\equiv\pm1$ and $-1$ if $N+1\equiv\pm5$ modulo $12$. On the ring $U_C^{L(C)}=e^{3\pi i\,CL(C)/4}$ (Theorem~\ref{thm:phasering}).'),
    ('A, I1 (scope: the phase for g = 0 is stated in Sec. 3, so it is excepted here)',
     r'The phase at the recurrence is determined for the chain \eqref{eq:model} and the ring \eqref{eq:ring}, and not for the other fields of Sec.~\ref{sec:other}.',
     r'The phase at the recurrence is determined for the chain \eqref{eq:model} and the ring \eqref{eq:ring}, and for $g=0$ (Sec.~\ref{sec:related}); for the other fields of Sec.~\ref{sec:other} it is not.'),
    ('A, E2 (after Theorem 7: the order of the factors; the string stands on the left, as in the proof of part (b))',
     r'The operator for $g=3\pi/4$ is, up to a phase, that for $g=\pi/4$ times the Pauli string $\prod_jX_j$; this string commutes with $Q$',
     r'The operator for $g=3\pi/4$ is, up to a phase, the product $\bigl(\prod_jX_j\bigr)U_F$ of the Pauli string $\prod_jX_j$ and the operator $U_F$ for $g=\pi/4$, in this order; this string commutes with $Q$'),
    ('A, G3 (relation to earlier work, the rule sigma: why the maximal cycle length of the paper of 1984 is the order of the matrix)',
     r'the proof is said there to be simple and is not given.',
     r'the proof is said there to be simple and is not given. For an invertible linear map of a finite vector space the maximal cycle length is the order of the map, because there is a vector that a polynomial in the map sends to zero only if that polynomial in the map is zero.'),
    ('A, G2 (relation to earlier work, the chain with g = 0: the step from the remark on the total spin to the least period also uses the reflection)',
     r'is $N$ if $N+1$ divides $t$ and zero otherwise; it follows that no power of $T$ below the $2(N+1)$-th is a multiple of the identity.',
     r'is $N$ if $N+1$ divides $t$ and zero otherwise. A power of $T$ that is a multiple of the identity leaves this expectation at $N$, so its exponent is a multiple of $N+1$; and $T^{N+1}$, being the reflection, is not a multiple of the identity for $N\ge2$. It follows that no power of $T$ below the $2(N+1)$-th is a multiple of the identity.'),
    ('A, U1, L2 (the same paragraph: the phase for g = 0 had no reason; the appendix of Ref. [13] fixes the power N+1 up to a phase, and the reality of the matrices fixes the rest)',
     r'For $g=0$ the period of Theorem~\ref{thm:G}(a) is therefore in that paper in substance, and \eqref{eq:g0} adds the phase: $U_F^{2(N+1)}=(-i)^{(N+1)^2}$.',
     r'For $g=0$ the period of Theorem~\ref{thm:G}(a) is therefore in that paper in substance. The phase can be added. The proof in his appendix determines $T^{N+1}$ through its action on the operators $X_j$ and $Z_j$, that is, up to a phase. The matrices of $T$ and of the reflection are real, so this phase is $1$ or $-1$ and $T^{2(N+1)}$ is the identity. With \eqref{eq:g0} one obtains $U_F^{2(N+1)}=(-i)^{(N+1)^2}$ for $g=0$.'),
    ('A, G1 (after Corollary 3: why the vectors of the embedding are sent to vectors of the same kind)',
     r'which acts on their entries at the sites $1,\dots,N$ as $1+A$. So $M$ is the restriction',
     r'which acts on their entries at the sites $1,\dots,N$ as $1+A$. Indeed, the multiplication commutes with the reflection, and for such a vector $x$ the image has at the site $0$ the entry $x_{-1}+x_0+x_1=2x_1=0$ and at the site $N+1$ the entry $x_N+x_{N+1}+x_{N+2}=2x_N=0$, because $x_{N+2}=x_{-N}=x_N$. So $M$ is the restriction'),
    ('A, E1, I3 (proof of Theorem 7(a): the matrix M_0 is the matrix of Ref. [13] entry for entry; what is exchanged is the order of the two parts of the vectors)',
     r'(a) Let $M_0=\begin{pmatrix}A&1\\1&0\end{pmatrix}$; with the two halves of the coordinates exchanged it is the matrix of Eq.~(9) of Ref.~\cite{Raussendorf}. As in Lemma~\ref{lem:cyclic}, with $B=A$, it is cyclic with minimal polynomial',
     r'(a) Let $M_0=\begin{pmatrix}A&1\\1&0\end{pmatrix}$. Entry for entry it is the matrix of Eq.~(9) of Ref.~\cite{Raussendorf}, which acts there on vectors written with the $z$ part first; the Hadamard gates that relate $U_F$ to $T$ exchange the two parts. As in Lemma~\ref{lem:cyclic}, with $B=A$, the matrix $M_0$ is cyclic with minimal polynomial'),
    ('A, U4 (section on the checks: the archive also lists the checks made without a dated prediction)',
     r'these predictions are in the same archive.',
     r'these predictions are in the same archive, with a list of the checks that were made without one.'),
    ('M (section on the checks: five audits)',
     r'The findings of the four audits, of two reviews',
     r'The findings of the five audits, of two reviews'),
    ('A, I1 (open question 2: the phase for g = 0 is given in Sec. 3)',
     r'Section~\ref{sec:phase} gives the phase at the recurrence for the chain \eqref{eq:model} and the ring \eqref{eq:ring}. For the other fields',
     r'Section~\ref{sec:phase} gives the phase at the recurrence for the chain \eqref{eq:model} and the ring \eqref{eq:ring}, and Sec.~\ref{sec:related} gives it for $g=0$. For the other fields'),
    ('P, A, U2 (data availability statement: the repository beside the Zenodo record; the statement supposes that the record is published with these files)',
     r'They are openly available at Zenodo, \href{https://doi.org/10.5281/zenodo.24726489}{doi:10.5281/zenodo.24726489}. The checks are listed',
     r'They are openly available at Zenodo, \href{https://doi.org/10.5281/zenodo.24726489}{doi:10.5281/zenodo.24726489}, and the same files are kept in the repository ' + REPO + r'. The checks are listed'),
    ('A, U5 (AI disclosure statement: five audits, and what has not been audited)',
     r'Four such audits were made: of the first version of the proofs, of the first draft of this paper, of the corrections that followed, and of the seventh draft, where the subject was what had been written after the third audit. The findings and the outcome of each are in the archive; the report of the fourth names what it did not check. The corrections that answer the fourth audit, and the changes of the ninth draft, which followed a second review and the reading of two sources, were checked by scripts and have not been audited again.',
     r'Five such audits were made. The first three were of the first version of the proofs, of the first draft of this paper and of the corrections that followed. The fourth was of the seventh draft, where the subject was what had been written after the third audit. The fifth was of the ninth draft, where the subject was every change made after the seventh: the answers to the fourth audit and to a second review, and what is said of two sources that had then been read in full. The findings and the outcome of each are in the archive; the reports of the fourth and of the fifth name what they did not check. The corrections that answer the fifth audit were checked by scripts and have not been audited again.'),
    ('A, U3 (AI disclosure statement: the form of Theorem 9 with the Jacobi symbol is that of the second agent)',
     r'In the sessions the same rule had been found and proved before the report of that agent arrived; the proof of Theorem~\ref{thm:free} was written after it.',
     r'In the sessions the same rule had been found and proved, in another form, before the report of that agent arrived; the form of Theorem~\ref{thm:phase} with the Jacobi symbol is the one that agent gave. The proof of Theorem~\ref{thm:free} was written after its report.'),
]

SREPL = [
    ('M (header of the file)',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 9, 2 December 2026',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 10, 3 December 2026'),
    ('A, I2 (header of the file: the patches that changed it)',
     r'and changed by patch_T3_paper_d7.py.',
     r'and changed by the patches d7 to d10.'),
    ('M (title page)',
     r'\date{2 December 2026}',
     r'\date{3 December 2026}'),
    ('P (where the scripts are: the repository beside the Zenodo record)',
     r'which also holds their outputs and the dated predictions written before the runs.',
     r'which also holds their outputs and the dated predictions written before the runs. The same files are kept in the repository ' + REPO + r'.'),
    ('M (five auditors, with the folder of the fifth)',
     r'The four auditors and the second AI agent named in the paper wrote programs of their own, which are in the archive (the folders \texttt{audit/auditor\_files} to \texttt{audit/auditor4\_files} and',
     r'The five auditors and the second AI agent named in the paper wrote programs of their own, which are in the archive (the folders \texttt{audit/auditor\_files} to \texttt{audit/auditor5\_files} and'),
    ('M (the item on the audits)',
     r'\item The findings of the four audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p}, \texttt{facts3o} and \texttt{facts3y}.',
     r'\item The findings of the five audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p}, \texttt{facts3o}, \texttt{facts3y} and \texttt{facts4a}.'),
    ('A (a new item: the checks made with the gate of the fifth audit)',
     r'none led to the correction of a statement (\texttt{facts3z} Z7).' + NL + r'\end{itemize}',
     r'none led to the correction of a statement (\texttt{facts3z} Z7).' + NL +
     r'\item The findings of the fifth audit, of draft~9. The chain with $g=0$: the operator from its definition against the circuit of Eq.~\eqref{P-eq:g0}, and its period and phase, for $N=2$ to $7$; the power $N+1$ of the transition function of Ref.~\cite{Raussendorf} against the reflection, in exact integer arithmetic, for $N=2$ to $8$, and on the state with all qubits in $|0\rangle$ for $N=9$ to $16$; the matrix of that function in both orders of the coordinates, for $N=2$ to $6$ (\texttt{facts4a} A1, A2). The operator for $g=3\pi/4$ as the product of $\prod_jX_j$ and $U_F$ in this order, for $N=2$ to $7$ (A3). The step added to the paragraph after Corollary~\ref{P-cor:chainring}, for $N=2$ to $64$ (A4). The greatest cycle length against the order of the matrix, over all states, for rings of $3$ to $9$ sites and chains of $2$ to $9$ sites (A6).' + NL +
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


d9 = rd('T3_paper_d9.tex')
s9 = rd('T3_supplement_d9.tex')
assert md5(d9) == 'e512a4e63122dac7fb37937a27dbc98b', md5(d9)
assert md5(s9) == 'adc1cb9b389f483bd7cf6a1c4726a168', md5(s9)
d10 = apply(d9, REPL)
assert d10.count(r'\tocheck') == N_MARKS, d10.count(r'\tocheck')
OLD_ORDER = re.findall(r'\\bibitem\{([^}]+)\}', d10)
ORDER = first_citations(d10)
d10, _ = reorder_list(d10, ORDER)
assert first_citations(d10) == ORDER == re.findall(r'\\bibitem\{([^}]+)\}', d10)

s10 = apply(s9, SREPL)
assert bibblock(s9) == bibblock(d9)
s10 = s10.replace(bibblock(s9), bibblock(d10))
labels = set(re.findall(r'\\label\{([^}]+)\}', d10))
used = set(re.findall(r'\\(?:eq)?ref\{P-([^}]+)\}', s10))
assert used and used <= labels, sorted(used - labels)
assert s10.count(r'\tocheck') == 0

wr(d10, 'T3_paper_d10.tex')
wr(d10, 'T3_paper.tex')
wr(s10, 'T3_supplement_d10.tex')
wr(s10, 'T3_supplement.tex')
out = ['changes_d9_to_d10.txt   written by patch_T3_paper_d10.py', '',
       'Paper: from draft 9 (md5 %s) to draft 10 (md5 %s).' % (md5(d9), md5(d10)),
       'Supplement: from draft 9 (md5 %s) to draft 10 (md5 %s); its reference list is that of the paper.' % (md5(s9), md5(s10)),
       'A: the fifth audit, with the name of the finding. P: the public copy of the scripts. M: header, date and version.',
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
wr(NL.join(out) + NL, 'changes_d9_to_d10.txt')
print('%d + %d replacements with the stated numbers of matches; open marks left: %d' % (len(REPL), len(SREPL), N_MARKS))
print('T3_paper_d10.tex md5 %s   %d bytes' % (md5(d10), len(d10.encode('utf-8'))))
print('T3_supplement_d10.tex md5 %s   %d bytes' % (md5(s10), len(s10.encode('utf-8'))))
sys.exit(0)
