#!/usr/bin/env python3
# patch_T3_paper_d6.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 6 of the paper from draft 5, and the supplement, by replacements that must match the
# stated number of times (once unless a number is given).
#   T3_paper_d5.tex    md5 f8c8ce7b3e5e871826fe7f66c0ce2a32
# Output: T3_paper_d6.tex (copy: T3_paper.tex), T3_supplement_d6.tex (copy: T3_supplement.tex),
# changes_d5_to_d6.txt.
#
# Reasons.  (H) The author gave his address and a reserved DOI of Zenodo for the header.
# (S) By his instruction the list of checks moves into supplementary material: the itemized list of
# Section 9 is cut out and becomes the body of the supplement; Section 9 keeps a summary of the ranges.
# (R) The independent review of draft 5 (audit/REVIEW1_T3_paper_outcomes.md; gate facts3t).
# (L) Hunziker, Machiavelo and Park (Theor. Comput. Sci. 320, 465) was read; its open mark goes.
# Usage: python3 patch_T3_paper_d6.py
# The supplement takes the numbers of the paper from T3_paper.aux (package xr-hyper, labels with
# the prefix P-): compile the paper first, then the supplement, in the same folder.

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'
DOI = '10.5281/zenodo.24726489'
MAIL = 'plamen.stoychev@informationphysicsinstitute.net'
DOILINK = r'\href{https://doi.org/' + DOI + r'}{doi:' + DOI + r'}'
QUOTED = r'\cite{AVG,SNBER,SHG,VT,Sutner,RCB,VK,AVDG,SVW,GUWZ,G,Zaidenberg,Sutner2,BR,PNB'
SCRIPTS_Q = (r'\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}, '
             r'\texttt{facts3r}, \texttt{facts3s}')

REPL = [
    ('H (header of the file)',
     r'% T3_paper.tex   draft 5, 1 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d5.py from draft 4; the chain is build_T3_paper.py (draft 0), then the patches d1 to d5.',
     r'% T3_paper.tex   draft 6, 1 December 2026, prepared for J. Phys. A: Math. Theor.' + NL +
     r'% Made by patch_T3_paper_d6.py from draft 5; the chain is build_T3_paper.py (draft 0), then the patches d1 to d6.' + NL +
     r'% The list of checks is in T3_supplement.tex, made by the same patch.'),
    ('R (the text layer of the PDF: every glyph mapped to Unicode)',
     r'\documentclass[11pt,a4paper]{article}',
     r'\documentclass[11pt,a4paper]{article}' + NL + r'\input{glyphtounicode}\pdfgentounicode=1'),
    ('H (title page: the address of the author)',
     r'\author{Plamen Stoychev\\[2pt] {\normalsize Information Physics Institute, Sofia}\\ {\normalsize ORCID 0009-0006-7994-1816}}',
     r'\author{Plamen Stoychev\\[2pt] {\normalsize Information Physics Institute, Sofia}\\ {\normalsize ORCID 0009-0006-7994-1816}\\ {\normalsize\texttt{' + MAIL + r'}}}'),
    ('H (title page: the draft number and the DOI)',
     r'\date{Draft 5, 1 December 2026}',
     r'\date{Draft 6, 1 December 2026\\[2pt] {\normalsize Zenodo: ' + DOILINK + r'}}'),
    ('R (the doubling by the signs as a matter of fixed strings and translation: one mechanism for the chain and the ring)',
     r'On the ring the algebra $\F[u]/(u^C-1)$ is a product of local rings, and the order of the step matrix is found in each of them.',
     r'On the ring the algebra $\F[u]/(u^C-1)$ is a product of local rings, and the order of the step matrix is found in each of them.' + NL +
     r'The doubling by the signs has one mechanism on the chain and on the ring. If the matrix of a Clifford unitary $U$ has the order $P$, then $U^{P}$ is a phase times a Pauli string that $U$ fixes (Lemma~\ref{lem:residue}); so the signs can double the period only if the matrix has a fixed vector other than zero.' + NL +
     r'The chain has one exactly when $3$ divides $N+1$, and the ring exactly when $3$ divides $C$.' + NL +
     r'On the homogeneous ring that string is invariant under translation, and no fixed string other than the identity is; so the period is not doubled. One reversed field removes the invariance, and the period doubles exactly when $3$ divides $C$.'),
    ('R (Table 1: the mark is an asterisk, which a reader of the text layer cannot take for a digit)',
     r'^{\dagger}$', r'^{\ast}$', 14),
    ('R (Table 1: the caption)',
     r'A dagger marks the sizes with $3\mid N+1$', r'An asterisk marks the sizes with $3\mid N+1$'),
    ('R (the unitary itself: what the odd part means for the sizes that are powers of two)',
     r'and the largest period in that range is $108086391056891901$, at $C=121$.' + NL +
     r'Appendix~F of Ref.~\cite{VK} rests on two facts that it quotes:',
     r'and the largest period in that range is $108086391056891901$, at $C=121$.' + NL +
     r'By Remark~\ref{rem:odd} the period is the power of two in $C$ times a number that depends on the odd part of $C$ alone, so the sizes $2^n$ are not representative of the others.' + NL +
     r'Appendix~F of Ref.~\cite{VK} rests on two facts that it quotes:'),
    ('L (Hunziker, Machiavelo and Park, now read; the open mark goes)',
     r'\tocheck{Not read: M.~Hunziker, A.~Machiavelo and J.~Park, Chebyshev polynomials over finite fields and reversibility of $\sigma$-automata on square grids, Theor. Comput. Sci. 320, 465 (2004). As described in Ref.~\cite{Zaidenberg}, its results concern the existence of harmonic functions on square toric boards. To be read before submission.}',
     r'Hunziker, Machiavelo and Park~\cite{HMP} study the reversibility of the automata on square grids over prime fields; their criterion is the same equation $x+x^{-1}+y+y^{-1}=1$ in roots of unity, and periods are not treated there.'),
    ('R (a remark: the period of the ring by the odd part of the circumference)',
     r'\begin{proof} Compare \eqref{eq:C} for $w=v+1$, $c=q$ with \eqref{eq:A} in the three cases of $e$. \end{proof}',
     r'\begin{proof} Compare \eqref{eq:C} for $w=v+1$, $c=q$ with \eqref{eq:A} in the three cases of $e$. \end{proof}' + NL + NL +
     r'\begin{rem}[the odd part of the circumference]\label{rem:odd}' + NL +
     r'By \eqref{eq:C}, $L(2^wc)=2^w\,L(c)$ for every odd $c\ge3$ and every $w\ge0$, and $L(2^w)=3\cdot2^{w-1}$ for $w\ge1$.' + NL +
     r'Indeed, for odd $c\ge3$ the right-hand side of \eqref{eq:C} is $2^{w}\lcm\{3,o(d)\}$ if $3\nmid c$, where $c$ itself is a divisor greater than $3$, and $2^{w+1}\lcm\{3,o(d)\}$ if $3\mid c$; here $d$ runs over the divisors $d>3$ of $c$, and the numbers $o(d)$ are odd by Remark~\ref{rem:o}.' + NL +
     r'So the ratio $L(C)/C$ depends on the odd part of $C$ alone. It is $3/2$ for the powers of two, and $2$, $3$, $9/7$ and $34$ for the odd parts $3$, $5$, $7$ and $15$; for the odd part $121$ it is about $8.9\cdot10^{14}$.' + NL +
     r'For the chain the corresponding statement is Corollary~\ref{cor:families}.' + NL +
     r'\end{rem}'),
    ('R (the subscript of the automaton without field, written out: "gl" was read as "g1")',
     r'\mathrm{gl}', r'\mathrm{glider}', 10),
    ('S (Section 9: the name of the statement on data)',
     r'The scripts and their outputs are in the archive named in the statement on data and code.',
     r'The scripts and their outputs are in the archive named in the data availability statement.'),
    ('S, L (the sentence on the quoted statements: one more reference; the names of the scripts go to the supplement)',
     r'The statements quoted from Refs.~' + QUOTED + r'} were checked against the text of the PDFs (' + SCRIPTS_Q + r');',
     r'The statements quoted from Refs.~' + QUOTED + r',HMP} were checked against the text of the PDFs by scripts;'),
    ('H (data availability statement: the DOI; one open mark for another)',
     r'They are openly available in the archive \tocheck{repository and DOI, to be assigned at deposit}.',
     r'They are openly available at Zenodo, ' + DOILINK + r'. \tocheck{The DOI is reserved; the record has to be published, with the archive of the scripts in it, before submission.} The checks are listed statement by statement in the supplementary material.'),
    ('O (what is not audited)',
     r'and the revisions that followed the reading of Ref.~\cite{Sutner} and of the later literature (drafts~4 and 5), have not been audited.}',
     r'and the revisions that followed the reading of Ref.~\cite{Sutner}, of the later literature and of an independent review (drafts~4 to 6), have not been audited.}'),
    ('L (the bibliography: one entry)',
     r'\bibitem{PNB} H.~Poulsen Nautrup and H.~J.~Briegel, Measurement-based quantum computation from Clifford quantum cellular automata, arXiv:2312.13185v2 (2024).',
     r'\bibitem{PNB} H.~Poulsen Nautrup and H.~J.~Briegel, Measurement-based quantum computation from Clifford quantum cellular automata, arXiv:2312.13185v2 (2024).' + NL +
     r'\bibitem{HMP} M.~Hunziker, A.~Machiavelo, and J.~Park, Chebyshev polynomials over finite fields and reversibility of $\sigma$-automata on square grids, Theor. Comput. Sci. \textbf{320}, 465 (2004).'),
]

# Section 9 of the paper: what replaces the list.  Every range named here is in the list of the supplement.
SUMMARY = (
    r'For the chain \eqref{eq:model} and the ring \eqref{eq:ring} every other lemma, theorem, corollary and remark was checked, at every $N$ from $2$ to $128$ and at every $C$ from $3$ to $130$ unless a smaller range is named here.' + NL +
    r'The smaller ranges are these: Theorem~\ref{thm:B} for general unitaries with the matrix $M$, on products $pU_F$ with random Pauli strings $p$ for $N\le40$; Corollary~\ref{cor:rev} at every site for $N\le40$ and at the sites $1$, $2$, $3$ for $N\le128$; Lemma~\ref{lem:localorders} for $d\le33$ and small $w$; Corollary~\ref{cor:chainring} for $N\le64$; the matrix identity of Remark~\ref{rem:weak} and the rule for the matrix at the head of Sec.~\ref{sec:other} for $N\le12$.' + NL +
    r'Corollary~\ref{cor:general} was checked for the circuit of Ref.~\cite{VK}; for the example of Ref.~\cite{PNB} the conjugacy and the order of its matrix were checked.' + NL +
    r'The orders $P(N)$ for $N\le41$ and $L(C)$ for $C\le130$ were recomputed by a second implementation, and Tables~\ref{tab:chain} and \ref{tab:ring} were written from the stored results by a script.' + NL +
    r'The dated prediction for Theorem~\ref{thm:G}(d) was not met at $C$ divisible by $4$; the proof above uses the corrected argument.' + NL +
    r'The findings of the three audits and of one review were recomputed before the text was changed.' + NL +
    r'The supplementary material lists the checks statement by statement, with the names of the scripts.')

# The supplement: one phrase of the list changes, because the proof is not in the supplement; three items are added.
SUP_PHRASE = (r'the proof above uses the corrected argument', r'the proof in the paper uses the corrected argument')
EXTRA_ITEMS = (
    r'\item Remark~\ref{rem:odd}: $C=3$ to $130$ (\texttt{facts3t} T4). The fixed strings of the ring and their behaviour under translation, as used in the paragraph on the method in Sec.~\ref{sec:intro}: from the explicit matrix for $C=3$ to $130$ (\texttt{facts3t} T5, T7).' + NL +
    r'\item The findings of a review of draft~5 were recomputed before the text was changed; among them the period at $N=35$, by the formula and by iteration of the recurrence (\texttt{facts3t} T1 to T3).' + NL +
    r'\item The statements quoted from Refs.~' + QUOTED + r',HMP}: against the text of the PDFs (' + SCRIPTS_Q + r', \texttt{facts3t} T6).' + NL)
SUP_HEAD = (
    r'% T3_supplement.tex   supplementary material to T3_paper.tex, draft 6, 1 December 2026' + NL +
    r'% Made by patch_T3_paper_d6.py: the itemized list of Section 9 of draft 5, with the prefix P- in its labels,' + NL +
    r'% one phrase changed and three items added.' + NL +
    r'% Not to be edited by hand: later changes go into a new patch script.' + NL +
    r'% Compile T3_paper.tex first: the numbers come from T3_paper.aux through the package xr-hyper.' + NL)


def rd(*parts):
    with open(os.path.join(HERE, *parts), encoding='utf-8') as fh:
        return fh.read()


def wr(text, *parts):
    with open(os.path.join(HERE, *parts), 'w', encoding='utf-8') as fh:
        fh.write(text)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


d5 = rd('T3_paper_d5.tex')
assert md5(d5) == 'f8c8ce7b3e5e871826fe7f66c0ce2a32', md5(d5)
d6 = d5
for item in REPL:
    label, old, new = item[0], item[1], item[2]
    want = item[3] if len(item) > 3 else 1
    got = d6.count(old)
    assert got == want, ('wrong number of matches', label, got, want)
    d6 = d6.replace(old, new)

# the list of checks: cut out of Section 9 for the supplement
assert d6.count(r'\begin{itemize}') == 1 and d6.count(r'\end{itemize}') == 1
i0, i1 = d6.index(r'\begin{itemize}'), d6.index(r'\end{itemize}') + len(r'\end{itemize}')
block = d6[i0:i1]
assert block in d5, 'the list of checks was changed by a replacement'
assert d6.index(r'\section{Checks by exact computation}') < i0 < d6.index(r'\section{Open questions}')
d6 = d6[:i0] + SUMMARY + d6[i1:]

assert d6.count(r'\tocheck{') == 10, d6.count(r'\tocheck{')
assert d6.count(r'\dagger') == 0 and d6.count(r'^{\ast}$') == 14
assert d6.count(r'\mathrm{gl}}') == 0 and d6.count(r'\mathrm{glider}') == 10
assert d6.count(DOI) == 4 and d6.count(MAIL) == 1
assert d6.count(r'\begin{itemize}') == 0 and d6.count(r'\texttt{facts3') == 0
for lab in (r'\label{rem:odd}', r'\bibitem{HMP}', r'\cite{HMP}'):
    assert d6.count(lab) == 1, lab

# the supplement
pre = d6[d6.index(r'\documentclass'):d6.index(r'\begin{document}')]
hyper = r'\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}'
assert pre.count(hyper) == 1
# The labels of the paper enter with the prefix P-, so that the reference list of the supplement keeps its own keys.
# The bullet of the list is set from the math font: the text bullet comes from a bitmap font here.
pre = pre.replace(hyper, r'\usepackage{xr-hyper}' + NL + hyper + NL + r'\externaldocument[P-]{T3_paper}' + NL +
                  r'\renewcommand{\labelitemi}{$\bullet$}')
b0, b1 = d6.index(r'\begin{thebibliography}'), d6.index(r'\end{thebibliography}') + len(r'\end{thebibliography}')
assert block.count(SUP_PHRASE[0]) == 1
items = block.replace(SUP_PHRASE[0], SUP_PHRASE[1])
items = items[:items.index(r'\end{itemize}')] + EXTRA_ITEMS + r'\end{itemize}'
body = (r'\begin{document}' + NL +
        r'\title{Supplementary material to ``Exact recurrence of the Clifford kicked Ising chain and ring' "''" r':\\ the checks by exact computation}' + NL +
        r'\author{Plamen Stoychev\\[2pt] {\normalsize Information Physics Institute, Sofia}\\ {\normalsize ORCID 0009-0006-7994-1816}\\ {\normalsize\texttt{' + MAIL + r'}}}' + NL +
        r'\date{Draft 6, 1 December 2026}' + NL + r'\maketitle' + NL + NL +
        r'\noindent This supplement lists the checks by exact computation behind the paper, statement by statement.' + NL +
        r'The numbers of the sections, theorems, lemmas, corollaries, remarks, equations, tables and references are those of the paper.' + NL +
        r'Names in typewriter type are scripts of the archive at Zenodo, ' + DOILINK + r', which also holds their outputs and the dated predictions written before the runs.' + NL +
        r'Each check prints one line with the value found and the value expected.' + NL + NL +
        r'All checks use exact arithmetic over $\F$ and Pauli tableaux with exact phases; dense unitaries serve as reference at small sizes.' + NL +
        r'The general Lemmas~\ref{lem:order}, \ref{lem:residue}, \ref{lem:twist}, \ref{lem:local} and \ref{lem:vanish} have no check of their own.' + NL +
        items + NL + NL)
nref = body.count(r'\ref{') + body.count(r'\eqref{')
body = body.replace(r'\ref{', r'\ref{P-').replace(r'\eqref{', r'\eqref{P-')
assert body.count('{P-') == nref and nref > 0, (body.count('{P-'), nref)
bib = d6[b0:b1]
assert r'\ref{' not in bib and r'\label{' not in body
sup = SUP_HEAD + pre + body + bib + NL + r'\end{document}' + NL

wr(d6, 'T3_paper_d6.tex')
wr(d6, 'T3_paper.tex')
wr(sup, 'T3_supplement_d6.tex')
wr(sup, 'T3_supplement.tex')
out = ['changes_d5_to_d6.txt   written by patch_T3_paper_d6.py', '',
       'From draft 5 (md5 %s) to draft 6 (md5 %s) of the paper, article class.' % (md5(d5), md5(d6)),
       'Supplement T3_supplement_d6.tex: md5 %s.' % md5(sup),
       'H: the header (address, DOI). S: the list of checks into the supplement. R: the independent review of draft 5.',
       'L: literature. O: other.  %d replacements; then the list of checks of Section 9 (md5 %s, %d characters)'
       % (len(REPL), md5(block), len(block)),
       'is cut out and replaced by a summary. The list is the body of the supplement, with the prefix P- in its labels,',
       'one phrase changed and three items added.', '']
for k, item in enumerate(REPL, 1):
    n = item[3] if len(item) > 3 else 1
    out += ['%d. %s%s' % (k, item[0], '' if n == 1 else '   [%d places]' % n),
            '   old: ' + item[1].replace(NL, r' \n '), '   new: ' + item[2].replace(NL, r' \n '), '']
k = len(REPL)
out += ['%d. S (Section 9: the summary that replaces the list)' % (k + 1), '   new: ' + SUMMARY.replace(NL, r' \n '), '',
        '%d. S (the supplement: one phrase of the list)' % (k + 2), '   old: ' + SUP_PHRASE[0], '   new: ' + SUP_PHRASE[1], '',
        '%d. S, R, L (the supplement: three items added to the list)' % (k + 3), '   new: ' + EXTRA_ITEMS.replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d5_to_d6.txt')
print('%d replacements with the stated numbers of matches; the list of checks moved (%d characters)' % (len(REPL), len(block)))
print('T3_paper_d6.tex md5 %s   %d bytes' % (md5(d6), len(d6.encode('utf-8'))))
print('T3_supplement_d6.tex md5 %s   %d bytes' % (md5(sup), len(sup.encode('utf-8'))))
sys.exit(0)
