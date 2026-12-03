#!/usr/bin/env python3
# patch_T3_paper_d2.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 2 of the paper from draft 1 by replacements, each of which must match exactly once.
#   T3_paper_d1.tex                    md5 fab4a12d4e54bb93b29cd0f158eebef3
#   quantum/T3_paper_quantum_d1.tex    md5 0b0f02c0ea3a4fdeb06d0ebdded9bdb0
# Output: T3_paper_d2.tex, quantum/T3_paper_quantum_d2.tex, changes_d1_to_d2.txt, and copies of the
# two new files under the names T3_paper.tex and quantum/T3_paper_quantum.tex (the current draft).
# Reason for draft 2: two sources were read from their PDFs on 1 December (facts3q): the earlier
# paper of the group of the source paper, and the journal version of Ref. [8].  All changes are
# marked O (changes of the session); none answers an audit.  Usage: python3 patch_T3_paper_d2.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'

COMMON = [
    ('O (the earlier paper of the group of the source paper: read from its PDF and cited)',
     r'\tocheck{The earlier paper of the same group on exact recurrences, Quantum 10, 2074 (2026), arXiv:2508.09933, is to be read and cited here.}',
     r'In an earlier paper~\cite{AVDG} the same group, with J.~Davis, set up an arithmetic framework for exact, state-independent recurrences of Floquet unitaries.' + NL +
     r'Its Theorem~2.2 states that a $d\times d$ unitary with entries in a number field $K$ can be periodic with period $n$ only if $\varphi(n)$ divides $d!\,[K:\mathbb{Q}]$, with $\varphi$ the totient function.' + NL +
     r'The example treated there is the kicked top, and Ising models are named as within reach of the method.'),
    ('O (Ref. [8] from the journal version: the statement of the main text and the theorem of the appendix)',
     r'Reference~\cite{VK} states that translation-invariant Clifford circuits have exact recurrences of the unitary on time scales linear in the system size, and proves for centred translation-invariant automata that the recurrence time of the unitary is at most $12C$ at $C=2^n$.',
     r"The main text of Ref.~\cite{VK} states that translation-invariant Clifford circuits have exact recurrences of the unitary on time scales linear in the system size, and refers to its Appendix~F. The theorem proved there, for centred translation-invariant automata, bounds the recurrence time of the unitary by $12C$ ``at least for system sizes'' $C=2^n$."),
    ('O (the open point on Ref. [8] goes; the largest period of the range is named)',
     r'the first being $C=15$ with the period $510$.' + NL +
     r'\tocheck{All statements about Ref.~\cite{VK}, here, in the abstract, in the introduction and after Corollary~\ref{cor:general}, rest on version 1 of the arXiv paper. The journal version is to be read before submission.}',
     r'the first being $C=15$ with the period $510$, and the largest period in that range is $108086391056891901$, at $C=121$.'),
    ('O (the list of checks: the new source)',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,RCB,VK} were checked',
     r'The statements quoted from Refs.~\cite{AVG,SNBER,SHG,VT,RCB,VK,AVDG} were checked'),
    ('O (the list of checks: the new script)',
     r'(\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}); for Ref.~\cite{VK}',
     r'(\texttt{facts3f}, \texttt{facts3i}, \texttt{facts3l}, \texttt{facts3p}, \texttt{facts3q}); for Ref.~\cite{VK}'),
    ('O (the list of checks: both versions of Ref. [8] were read)',
     r'for Ref.~\cite{VK} the arXiv version~1 was read.',
     r'for Ref.~\cite{VK} the arXiv version~1 and the journal version were read.'),
    ('O (the bibliography: the new reference)',
     r'\end{thebibliography}',
     r'\bibitem{AVDG} A.~Anand, D.~Valluri, J.~Davis, and S.~Ghose, Quantum recurrences and the arithmetic of Floquet dynamics, Quantum \textbf{10}, 2074 (2026); arXiv:2508.09933v3.' + NL +
     r'\end{thebibliography}'),
]

ARTICLE_ONLY = [
    ('O (header of the file)',
     r'% T3_paper.tex   draft 1, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d1.py from draft 0 (T3_paper_d0.tex, assembled by build_T3_paper.py).',
     r'% T3_paper.tex   draft 2, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d2.py from draft 1, which patch_T3_paper_d1.py makes from draft 0 (build_T3_paper.py).'),
    ('O (the draft number on the title page)',
     r'\date{Draft 1, 1 December 2026}', r'\date{Draft 2, 1 December 2026}'),
]

QUANTUM_ONLY = [
    ('O (header of the file)',
     r'% T3_paper_quantum.tex   draft 1: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d1.py from draft 0. Not to be edited by hand.',
     r'% T3_paper_quantum.tex   draft 2: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d2.py from draft 1. Not to be edited by hand.'),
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


art1 = rd('T3_paper_d1.tex')
qua1 = rd('quantum', 'T3_paper_quantum_d1.tex')
assert md5(art1) == 'fab4a12d4e54bb93b29cd0f158eebef3', md5(art1)
assert md5(qua1) == '0b0f02c0ea3a4fdeb06d0ebdded9bdb0', md5(qua1)

art2 = apply(apply(art1, ARTICLE_ONLY, 'article'), COMMON, 'article')
qua2 = apply(apply(qua1, QUANTUM_ONLY, 'quantum'), COMMON, 'quantum')
for name, t in (('article', art2), ('quantum', qua2)):
    assert t.count(r'\tocheck{') == 8, (name, t.count(r'\tocheck{'))
    assert t.count('AVDG') == 3, (name, t.count('AVDG'))
ia, iq = art2.index(r'\begin{abstract}'), qua2.index(r'\begin{abstract}')
assert art2[ia:] == qua2[iq:], 'the two versions differ after the title block'

wr(art2, 'T3_paper_d2.tex')
wr(qua2, 'quantum', 'T3_paper_quantum_d2.tex')
wr(art2, 'T3_paper.tex')
wr(qua2, 'quantum', 'T3_paper_quantum.tex')

out = ['changes_d1_to_d2.txt   written by patch_T3_paper_d2.py', '',
       'From draft 1 (md5 %s) to draft 2 (md5 %s) of the paper, article class.' % (md5(art1), md5(art2)),
       'The same changes are made in the version for the class of the journal (md5 %s to %s).' % (md5(qua1), md5(qua2)),
       'All changes are marked O: they follow from two sources read on 1 December 2026 (facts3q).',
       '%d changes of the text, %d of the two headers and the date.' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)), '']
for k, (label, old, new) in enumerate(COMMON, 1):
    out += ['%d. %s' % (k, label), '   old: ' + old.replace(NL, r' \n '), '   new: ' + new.replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d1_to_d2.txt')
print('%d + %d replacements, each matched exactly once' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)))
print('T3_paper_d2.tex md5 %s   %d bytes' % (md5(art2), len(art2.encode('utf-8'))))
print('quantum/T3_paper_quantum_d2.tex md5 %s   %d bytes' % (md5(qua2), len(qua2.encode('utf-8'))))
sys.exit(0)
