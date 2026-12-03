#!/usr/bin/env python3
# patch_T3_paper_d8.py   (quantum-emergence session, topic T3; begun 1 December, completed 2 December 2026)
#
# Makes draft 8 of the paper and of the supplement from draft 7, by replacements that must match
# the stated number of times (once unless a number is given).  Draft 7 is the version that the
# fourth audit read.
#   T3_paper_d7.tex        md5 bc3a226407f41dfacb8e62c2cbef1725
#   T3_supplement_d7.tex   md5 fd0be25490328a6672c0556c3d74e8b0
# Output: T3_paper_d8.tex (copy: T3_paper.tex), T3_supplement_d8.tex (copy: T3_supplement.tex),
# changes_d7_to_d8.txt.
#
# Reasons.  (O) The session's own reading of the text layer of draft 7 (board, Entry 6, section 19).
# (A) The fourth audit (audit/AUDIT4_T3_paper_outcomes.md; gate facts3y); the label names the finding.
# (M) The last open mark and the word "Draft" on the title page.
# Usage: python3 patch_T3_paper_d8.py
# Compile the paper first, then the supplement, in the same folder (package xr-hyper).

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'
PR = "'"
SELFDUAL = (r'The model and the literature on it are described in Ref.~\cite{AVG}. All the cases treated here have the Ising angle and the kick angle equal to $\pi/4$, '
            r'which places the bulk of the chain at the self-dual point of the model, as noted there.')

REPL = [
    ('M (header of the file)',
     r'% T3_paper.tex   draft 7, 1 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d7.py from draft 6; the chain is build_T3_paper.py (draft 0), then the patches d1 to d7.',
     r'% T3_paper.tex   draft 8, 2 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d8.py from draft 7; the chain is build_T3_paper.py (draft 0), then the patches d1 to d8.'),
    ('M (title page: the word Draft goes; the number of the version is in the properties of the PDF)',
     r'\date{Draft 7, 1 December 2026\\[2pt]',
     r'\hypersetup{pdfsubject={Version 8 of 2 December 2026}}' + NL + r'\date{2 December 2026\\[2pt]'),
    ('M (the macro of the open marks, no longer used)',
     r'% open points of the draft; every one of them has to be gone before submission' + NL + r'\newcommand{\tocheck}[1]{\textbf{[#1]}}' + NL,
     r''),
    ('O (abstract: the sentence on the checks names the two models it is about)',
     r'The periods were checked by exact computation on chains of up to $128$ qubits and rings of up to $130$ sites.',
     r'The periods of the chain with its boundary fields and of the ring were checked by exact computation up to $128$ qubits and $130$ sites.'),
    ('O (introduction: the two sentences on Ref. AVG stood between "a linear map" and "this map"; they are taken out here and set at two other places of the paragraph)',
     SELFDUAL + NL + r'The matrix of this map is invertible',
     r'The matrix of this map is invertible'),
    ('O (introduction: the first of the two sentences, after the first sentence of the paper, so that Ref. AVG stays the first citation)',
     r'once per period, a kick by a transverse field.',
     r'once per period, a kick by a transverse field.' + NL + r'The model and the literature on it are described in Ref.~\cite{AVG}.'),
    ('O (introduction: the second of the two sentences, at the end of the paragraph)',
     r'which are described by $2\times2$ matrices of Laurent polynomials over $\F$.' + NL + NL + r'Anand, Valluri and Ghose~\cite{AVG} studied',
     r'which are described by $2\times2$ matrices of Laurent polynomials over $\F$.' + NL +
     r'All the cases treated here have the Ising angle and the kick angle equal to $\pi/4$, which places the bulk of the chain at the self-dual point of the model, as noted in Ref.~\cite{AVG}.' + NL + NL +
     r'Anand, Valluri and Ghose~\cite{AVG} studied'),
    ('O (relation to earlier work: what the paper adds, with the statements of draft 7)',
     r'and the parts of Theorem~\ref{thm:G} on signs), and Theorem~\ref{thm:F} on shifts.',
     r'and the parts of Theorem~\ref{thm:G} on signs), Theorem~\ref{thm:F} on shifts, Theorem~\ref{thm:free} on the chain without boundary fields, and the phases of Sec.~\ref{sec:phase}.'),
    ('O, A-G1 and A-L2 (proof of the theorem on the chain without boundary fields: it is the vector of R that is fixed, and the matrix has no fixed vector)',
     r'\emph{Signs.} If $3\nmid N$ the string $R$ of Lemma~\ref{lem:residue} has a fixed vector, so it is a multiple of the identity and the period is $L(2N)$.',
     r'\emph{Signs.} If $3\nmid N$ the matrix $M' + PR + r'$ has no fixed vector other than zero, as just shown. The vector of the string $R$ of Lemma~\ref{lem:residue} is fixed by $M' + PR + r'$, so $R$ is a multiple of the identity and the period is $L(2N)$.'),
    ('A-E1, A-L1 and A-G2 (the same proof: the second neighbour of the site 1 is the mirror image of the site 1, not its own; why the ring matrix keeps the invariant vectors)',
     r'and at these sites $(1+u+u^{-1})x$ is $B' + PR + r'$ applied to them, because the second neighbour of the site $1$ is its own mirror image, and likewise at the site $N$.' + NL +
     r'So $M' + PR + r'$ is the restriction of $M_{2N}$ to the vectors $(x|z)$ with $\rho x=x$ and $\rho z=z$.',
     r'and at these sites $(1+u+u^{-1})x$ is $B' + PR + r'$ applied to them: on the ring the neighbours of the site $1$ are the sites $2$ and $2N$, and the site $2N$ is the mirror image of the site $1$, so that the entry of $x$ there is $x_1$ and cancels the term $x_1$ of the site itself; in the same way the site $N+1$ is the mirror image of the site $N$.' + NL +
     r'The reflection reverses the direction of the ring, $\rho(ux)=u^{-1}\rho(x)$, so it commutes with the multiplication by $1+u+u^{-1}$. Hence $M_{2N}$ maps the vectors $(x|z)$ with $\rho x=x$ and $\rho z=z$ to vectors of the same kind, and $M' + PR + r'$ is its restriction to them.'),
    ('A-U1 (results: what the result of Raussendorf gives for g = 0)',
     r'For $g=0$ the statement of Theorem~\ref{thm:G}(a) is contained in a result of Raussendorf~\cite{Raussendorf} (Sec.~\ref{sec:related}).',
     r'For $g=0$ the recurrence after $2(N+1)$ steps that Theorem~\ref{thm:G}(a) states follows from a result of Raussendorf~\cite{Raussendorf} (Sec.~\ref{sec:related}).'),
    ('A-U1 (relation to earlier work: the same, with what that result leaves to the proof here)',
     r'For $g=0$ Theorem~\ref{thm:G}(a) is therefore contained in that result, which also gives the phase: $U_F^{2(N+1)}=(-i)^{(N+1)^2}$.',
     r'For $g=0$ it gives $U_F^{2(N+1)}=(-i)^{(N+1)^2}$, which is the recurrence of Theorem~\ref{thm:G}(a) with its phase; that no smaller power of $U_F$ is a multiple of the identity follows from the order $2(N+1)$ of the matrix, found in the proof of that theorem.'),
    ('A-L4 (the phase: a Pauli string is written p, as elsewhere in the paper; P is the order of the matrix)',
     r'has the form $\exp(-i\frac{\pi}{4}P)$ with a Pauli string $P$, and',
     r'has the form $\exp(-i\frac{\pi}{4}p)$ with a Pauli string $p$, and'),
    ('A-L4 (the same, in the equation)',
     r'\exp\Bigl(-i\frac{\pi}{4}P\Bigr)=\omega\,G_P,\qquad G_P=\tfrac12\bigl((1-i)-(1+i)P\bigr).',
     r'\exp\Bigl(-i\frac{\pi}{4}p\Bigr)=\omega\,G_p,\qquad G_p=\tfrac12\bigl((1-i)-(1+i)p\bigr).'),
    ('A-L4 (the same, after the equation)',
     r'The matrix $G_P$ has its entries in the ring $\mathbb{Z}[i,\frac12]$, and its eigenvalues are $-i$ on the eigenspace $P=1$ and $1$ on the eigenspace $P=-1$.',
     r'The matrix $G_p$ has its entries in the ring $\mathbb{Z}[i,\frac12]$, and its eigenvalues are $-i$ on the eigenspace $p=1$ and $1$ on the eigenspace $p=-1$.'),
    ('A-L3, A-G3 and O (the lemma on the phase and its proof: the exponent is written m, so that no power reads as a transpose; why the trace is a + bi with rational a, b; the complex conjugate written with a star, which a text layer keeps)',
     r'Let $V$ be a unitary matrix with entries in $\mathbb{Z}[i,\frac12]$, and let $V^{T}=c$ for an integer $T\ge1$ and a number $c$. Then $c$ is a fourth root of unity.' + NL +
     r'If $T$ is even, then $c\operatorname{tr}V=\operatorname{tr}V$ when $4$ divides $T$, and $c\operatorname{tr}V=\overline{\operatorname{tr}V}$ otherwise.' + NL +
     r'If $T$ is odd, then $c\operatorname{tr}V^{2}=\operatorname{tr}V$ when $T\equiv3\pmod 4$, and $c\operatorname{tr}V^{2}=\overline{\operatorname{tr}V}$ when $T\equiv1\pmod 4$.' + NL +
     r'\end{lem}' + NL + r'\begin{proof}' + NL +
     r'The number $c$ is an entry of $V^T$, so $c=a/2^k$ with $a$ in $\mathbb{Z}[i]$ and $|a|^2=4^k$. By unique factorisation in $\mathbb{Z}[i]$ the number $a$ is a unit times $(1+i)^{2k}=(2i)^k$, so $c$ is a fourth root of unity.' + NL +
     r'Then $V^{4T}=1$, and the eigenvalues $\lambda_j$ of $V$ are roots of unity of order dividing $4T$. For $n$ prime to $4T$ let $\sigma_n$ be the automorphism of the field of the $4T$-th roots of unity that raises each of them to the power $n$. It sends $\operatorname{tr}V=\sum_j\lambda_j$ to $\sum_j\lambda_j^n=\operatorname{tr}V^n$.' + NL +
     r'Since $\operatorname{tr}V=a' + PR + r'+b' + PR + r'i$ with rational $a' + PR + r'$ and $b' + PR + r'$, also $\sigma_n(\operatorname{tr}V)=a' + PR + r'+b' + PR + r'i^n$.' + NL +
     r'For even $T$ take $n=T+1$, which is prime to $4T$: then $V^{n}=cV$ and $i^n=(-1)^{T/2}i$. For odd $T$ take $n=T+2$, which is prime to $4T$: then $V^n=cV^2$, and $i^n$ is $i$ for $T\equiv3$ and $-i$ for $T\equiv1\pmod4$.',
     r'Let $V$ be a unitary matrix with entries in $\mathbb{Z}[i,\frac12]$, and let $V^{m}=c$ for an integer $m\ge1$ and a number $c$. Then $c$ is a fourth root of unity.' + NL +
     r'Write $w^{*}$ for the complex conjugate of a number $w$. If $m$ is even, then $c\operatorname{tr}V=\operatorname{tr}V$ when $4$ divides $m$, and $c\operatorname{tr}V=(\operatorname{tr}V)^{*}$ otherwise.' + NL +
     r'If $m$ is odd, then $c\operatorname{tr}V^{2}=\operatorname{tr}V$ when $m\equiv3\pmod 4$, and $c\operatorname{tr}V^{2}=(\operatorname{tr}V)^{*}$ when $m\equiv1\pmod 4$.' + NL +
     r'\end{lem}' + NL + r'\begin{proof}' + NL +
     r'The number $c$ is an entry of $V^{m}$, so $c=a/2^k$ with $a$ in $\mathbb{Z}[i]$ and $|a|^2=4^k$. By unique factorisation in $\mathbb{Z}[i]$ the number $a$ is a unit times $(1+i)^{2k}=(2i)^k$, so $c$ is a fourth root of unity.' + NL +
     r'Then $V^{4m}=1$, and the eigenvalues $\lambda_j$ of $V$ are roots of unity of order dividing $4m$. For $n$ prime to $4m$ let $\sigma_n$ be the automorphism of the field of the $4m$-th roots of unity that raises each of them to the power $n$. It sends $\operatorname{tr}V=\sum_j\lambda_j$ to $\sum_j\lambda_j^n=\operatorname{tr}V^n$.' + NL +
     r'The entries of $V$ lie in $\mathbb{Z}[i,\frac12]$, so $\operatorname{tr}V=a' + PR + r'+b' + PR + r'i$ with rational $a' + PR + r'$ and $b' + PR + r'$; and $i$ is one of the $4m$-th roots of unity, so $\sigma_n(\operatorname{tr}V)=a' + PR + r'+b' + PR + r'i^n$.' + NL +
     r'For even $m$ take $n=m+1$, which is prime to $4m$: then $V^{n}=cV$ and $i^n=(-1)^{m/2}i$. For odd $m$ take $n=m+2$, which is prime to $4m$: then $V^n=cV^2$, and $i^n$ is $i$ for $m\equiv3$ and $-i$ for $m\equiv1\pmod4$.'),
    ('O (the complex conjugate written with a star, in the proof of the theorem on the phase of the chain; the lemma is applied there with m = T)',
     r'the lemma gives $c=\overline{\operatorname{tr}V_F}/\operatorname{tr}V_F$,',
     r'the lemma gives $c=(\operatorname{tr}V_F)^{*}/\operatorname{tr}V_F$,'),
    ('O (the theorem on the phase of the chain: the Jacobi symbol also by its rule)',
     r'which is $i$ or $-i$; here $\bigl(\tfrac{3}{N+1}\bigr)=\pm1$ is the Jacobi symbol.',
     r'which is $i$ or $-i$; here $\bigl(\tfrac{3}{N+1}\bigr)$ is the Jacobi symbol, equal to $1$ if $N+1\equiv\pm1\pmod{12}$ and to $-1$ if $N+1\equiv\pm5\pmod{12}$.'),
    ('M and A-U2 (AI disclosure statement: the fourth audit, and what the second agent contributed; the last open mark goes)',
     r'Three such audits were made: of the first version of the proofs, of the first draft of this paper, and of the corrections that followed. The findings and the outcome of each are in the archive. \tocheck{The corrections made after the third audit, and the revisions that followed the reading of Ref.~\cite{Sutner}, of the later literature and of an independent review (drafts~4 to 6), have not been audited.}',
     r'Four such audits were made: of the first version of the proofs, of the first draft of this paper, of the corrections that followed, and of the seventh draft, where the subject was what had been written after the third audit. The findings and the outcome of each are in the archive; the report of the fourth names what it did not check. The corrections that answer the fourth audit were checked by scripts and have not been audited again.' + NL +
     r'A second AI agent of the same provider was given the sixth draft, in which the phase at the recurrence was an open question, and was asked for suggestions. It proposed the statement of Theorem~\ref{thm:free} with numerical evidence, and it found the rule of Theorem~\ref{thm:phase} by computations of its own and gave it in the form with the Jacobi symbol. In the sessions the same rule had been found and proved before the report of that agent arrived; the proof of Theorem~\ref{thm:free} was written after it.'),
    ('A-U2 (the same statement: the two references to which the second agent pointed)',
     r'References~\cite{MOW} and \cite{Raussendorf} were found by a second AI agent that was asked for a critical reading of a draft; they were read on the web, the first in a reprint and the second in its arXiv version.',
     r'References~\cite{MOW} and \cite{Raussendorf}, to which the second agent pointed, were read on the web, the first in a reprint and the second in its arXiv version.'),
    ('A-U2 (section on the checks: the program of the second agent)',
     r'The phases of the chain were also computed at $54$ sizes up to $N=64$ by a program of a second AI agent, which had no knowledge of the proofs and evaluates the scalar through exact sums of Gauss type.',
     r'The phases of the chain were also computed at $54$ sizes up to $N=64$ by a program of a second AI agent, which evaluates the scalar through exact sums of Gauss type. That agent worked from the sixth draft, in which the phase was an open question, and found the rule of Theorem~\ref{thm:phase} from these values; see the AI disclosure statement.'),
    ('A-G3 (section on the checks: the phases also from the full matrices in exact integer arithmetic, a check made with the gate of the audit)',
     r'and the phases themselves from dense state vectors for $N\le21$, $N=23$ and $C\le16$.',
     r'and the phases themselves from dense state vectors for $N\le21$, $N=23$ and $C\le16$, and from the full matrices of one step in exact integer arithmetic for $N\le6$ and $C\le7$.'),
    ('A-U3 (section on the checks: the predictions)',
     r'Before each group of computations the expected outcome was written down and dated; the prediction files are in the same archive.',
     r'For the principal computations the expected outcome was written down and dated before the run; these predictions are in the same archive.'),
    ('A (section on the checks: what was recomputed before the text was changed)',
     r'The findings of the three audits and of one review were recomputed before the text was changed.',
     r'The findings of the four audits, of one review and of the report of the second AI agent were recomputed before the text was changed.'),
]

SREPL = [
    ('A (the item on the audits)',
     r'\item The findings of the three audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p} and \texttt{facts3o}.',
     r'\item The findings of the four audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p}, \texttt{facts3o} and \texttt{facts3y}.'),
    ('A (a new item: the checks made with the gate of the fourth audit)',
     r'(\texttt{facts3x} X5; the program is in the archive).' + NL + r'\end{itemize}',
     r'(\texttt{facts3x} X5; the program is in the archive).' + NL +
     r'\item Theorems~\ref{P-thm:phase} and \ref{P-thm:phasering} on the full matrices of one step in exact integer arithmetic, for $N=2$ to $6$ and $C=3$ to $7$; the reflection in the proof of Theorem~\ref{P-thm:free} for $N=2$ to $40$; the least period of the transition function of Ref.~\cite{Raussendorf} for $N=2$ to $64$ (\texttt{facts3y} Y1, Y2, Y5).' + NL +
     r'\end{itemize}'),
    ('M (header of the file)',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 7, 1 December 2026',
     r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 8, 2 December 2026'),
    ('M (title page)', r'\date{Draft 7, 1 December 2026}', r'\date{2 December 2026}'),
    ('M (the macro of the open marks, no longer used)',
     r'% open points of the draft; every one of them has to be gone before submission' + NL + r'\newcommand{\tocheck}[1]{\textbf{[#1]}}' + NL,
     r''),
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


d7 = rd('T3_paper_d7.tex')
s7 = rd('T3_supplement_d7.tex')
assert md5(d7) == 'bc3a226407f41dfacb8e62c2cbef1725', md5(d7)
assert md5(s7) == 'fd0be25490328a6672c0556c3d74e8b0', md5(s7)
d8 = apply(d7, REPL)
assert d8.count(r'\tocheck') == N_MARKS, d8.count(r'\tocheck')
assert d8.count(r'\overline{\operatorname{tr}') == 0
OLD_ORDER = re.findall(r'\\bibitem\{([^}]+)\}', d8)
ORDER = first_citations(d8)
d8, _ = reorder_list(d8, ORDER)
assert first_citations(d8) == ORDER == re.findall(r'\\bibitem\{([^}]+)\}', d8)

s8 = apply(s7, SREPL)
assert bibblock(s7) == bibblock(d7)
s8 = s8.replace(bibblock(s7), bibblock(d8))
labels = set(re.findall(r'\\label\{([^}]+)\}', d8))
used = set(re.findall(r'\\(?:eq)?ref\{P-([^}]+)\}', s8))
assert used and used <= labels, sorted(used - labels)
assert s8.count(r'\tocheck') == 0

wr(d8, 'T3_paper_d8.tex')
wr(d8, 'T3_paper.tex')
wr(s8, 'T3_supplement_d8.tex')
wr(s8, 'T3_supplement.tex')
out = ['changes_d7_to_d8.txt   written by patch_T3_paper_d8.py', '',
       'Paper: from draft 7 (md5 %s) to draft 8 (md5 %s).' % (md5(d7), md5(d8)),
       'Supplement: from draft 7 (md5 %s) to draft 8 (md5 %s); its reference list is that of the paper.' % (md5(s7), md5(s8)),
       'O: own reading of the text layer of draft 7. A: the fourth audit, with the number of the finding. M: the last marks.',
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
wr(NL.join(out) + NL, 'changes_d7_to_d8.txt')
print('%d + %d replacements with the stated numbers of matches; open marks left: %d' % (len(REPL), len(SREPL), N_MARKS))
print('T3_paper_d8.tex md5 %s   %d bytes' % (md5(d8), len(d8.encode('utf-8'))))
print('T3_supplement_d8.tex md5 %s   %d bytes' % (md5(s8), len(s8.encode('utf-8'))))
sys.exit(0)
