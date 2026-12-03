#!/usr/bin/env python3
# patch_T3_paper_d3.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Makes draft 3 of the paper from draft 2 by replacements, each of which must match exactly once.
#   T3_paper_d2.tex                    md5 729a95f548f9ecbae6e1a6234cc43b8e
#   quantum/T3_paper_quantum_d2.tex    md5 9f0d428a5e6790260186ebef6937c3b4
# Output: T3_paper_d3.tex, quantum/T3_paper_quantum_d3.tex, changes_d2_to_d3.txt, and copies of the
# two new files under the names T3_paper.tex and quantum/T3_paper_quantum.tex (the current draft).
# Each replacement names the finding of the third audit that it answers (E, U, I, G, L), or is
# marked O for a change of the session's own.  Usage: python3 patch_T3_paper_d3.py

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'

COMMON = [
    ('E1 (the abstract on the checks of the general statements)',
     r'; the statements for general Clifford unitaries, and for a field reversed at an arbitrary site of the chain, were checked on smaller ranges.',
     r'; the statements for general Clifford unitaries were checked on samples, and those for a field reversed at an arbitrary site on chains of up to $40$ qubits.'),
    ('I2 (letters of the sentence on Ref. [9] that are in use elsewhere)',
     r'Its Theorem~2.2 states that a $d\times d$ unitary with entries in a number field $K$ can be periodic with period $n$ only if $\varphi(n)$ divides $d!\,[K:\mathbb{Q}]$, with $\varphi$ the totient function.',
     r'Its Theorem~2.2 states that a unitary of dimension $D$ whose entries lie in a number field of degree $m$ over the rationals can be periodic with period $n$ only if the totient of $n$ divides $D!\,m$.'),
    ('L1 (clauses that begin with a symbol: the formula in the introduction)',
     r'with $e=v+2$ if $3\mid q$, $e=v+1$ if $q>1$ and $3\nmid q$, and $e=v$ if $q=1$.',
     r'where the exponent is $e=v+2$ if $3\mid q$, is $e=v+1$ if $q>1$ and $3\nmid q$, and is $e=v$ if $q=1$.'),
    ('O (an open point: the papers on which the appendix of Ref. [8] rests)',
     r'and the largest period in that range is $108086391056891901$, at $C=121$.',
     r'and the largest period in that range is $108086391056891901$, at $C=121$.' + NL +
     r'\tocheck{Appendix~F of Ref.~\cite{VK} takes its formalism and the periodicity at sizes $2^n$ from G\"utschow and from G\"utschow, Uphoff, Werner and Zimbor\'as (its Refs.~[60] and [61]), and Ref.~\cite{VK} also cites Schlingemann, Vogts and Werner (its Ref.~[59]). These three papers are to be read and cited, and it is to be checked that they give no period at general sizes.}'),
    ('I1 (the two columns of the matrix named in their order)',
     r'The vectors of these images, $(1\,|\,1)$ and $(u+u^{-1}\,|\,1+u+u^{-1})$, are the columns of $M_{\mathrm{SDKI}}$, and $U_f$ commutes with the translation.',
     r'The vectors of these images, $(1\,|\,1)$ for $Z_s$ and $(u+u^{-1}\,|\,1+u+u^{-1})$ for $X_s$, are the second and the first column of $M_{\mathrm{SDKI}}$, and $U_f$ commutes with the translation.'),
    ('G1 (the reason why the string R commutes with the translation, written out)',
     r'The operator $U_C$ commutes with the translation by one site, hence so does $R$, and the vector $(x|z)$ of $R$ is invariant under translation, so that',
     r'The operator $U_C$ commutes with the translation $\mathcal{T}$ by one site, and $\gamma$ is a number; hence $\mathcal{T}R\mathcal{T}^{-1}=\gamma^{-1}\mathcal{T}U_C^{L}\mathcal{T}^{-1}=R$. The vector $(x|z)$ of $R$ is therefore invariant under translation, so that'),
    ('I2 (the letter b in the proof of Theorem 7(c))',
     r'With $N=2^{\alpha}b$, $b$ odd, the factor $l+1$ has multiplicity $2^{\alpha+1}$, the power of two in $2N$.',
     r'With $2^{\alpha}$ the largest power of two that divides $N$, the factor $l+1$ has multiplicity $2^{\alpha+1}$, the power of two in $2N$.'),
    ('U1 (what the second implementation recomputes, with its ranges)',
     r'written from the stored results, with the orders $P(N)$ and $L(C)$ recomputed by a second implementation (\texttt{facts3o}).',
     r'written from the stored results, with the orders $P(N)$ for $N\le41$ and $L(C)$ for $C\le130$ recomputed by a second implementation (\texttt{facts3o}).'),
    ('O (the list of checks: three audits)',
     r'\item The findings of the two audits were recomputed before the text was changed; the scripts are \texttt{facts3n} and \texttt{facts3p}.',
     r'\item The findings of the three audits were recomputed before the text was changed; the scripts are \texttt{facts3n}, \texttt{facts3p} and \texttt{facts3o}.'),
    ('O (the statement on AI use: three audits)',
     r'Two such audits were made, of the first version of the proofs and of the first draft of this paper; the findings and the outcome of each are in the archive. \tocheck{The corrections made after the second audit have not been audited.}',
     r'Three such audits were made: of the first version of the proofs, of the first draft of this paper, and of the corrections that followed. The findings and the outcome of each are in the archive. \tocheck{The corrections made after the third audit have not been audited.}'),
]

ARTICLE_ONLY = [
    ('O (header of the file)',
     r'% T3_paper.tex   draft 2, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d2.py from draft 1, which patch_T3_paper_d1.py makes from draft 0 (build_T3_paper.py).',
     r'% T3_paper.tex   draft 3, 1 December 2026, prepared for the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d3.py from draft 2; the chain is build_T3_paper.py (draft 0), then the patches d1, d2, d3.'),
    ('O (the draft number on the title page)',
     r'\date{Draft 2, 1 December 2026}', r'\date{Draft 3, 1 December 2026}'),
]

QUANTUM_ONLY = [
    ('O (header of the file)',
     r'% T3_paper_quantum.tex   draft 2: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d2.py from draft 1. Not to be edited by hand.',
     r'% T3_paper_quantum.tex   draft 3: the text of T3_paper.tex in the class of the journal Quantum' + NL +
     r'% Made by patch_T3_paper_d3.py from draft 2. Not to be edited by hand.'),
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


art2 = rd('T3_paper_d2.tex')
qua2 = rd('quantum', 'T3_paper_quantum_d2.tex')
assert md5(art2) == '729a95f548f9ecbae6e1a6234cc43b8e', md5(art2)
assert md5(qua2) == '9f0d428a5e6790260186ebef6937c3b4', md5(qua2)

art3 = apply(apply(art2, ARTICLE_ONLY, 'article'), COMMON, 'article')
qua3 = apply(apply(qua2, QUANTUM_ONLY, 'quantum'), COMMON, 'quantum')
for name, t in (('article', art3), ('quantum', qua3)):
    assert t.count(r'\tocheck{') == 9, (name, t.count(r'\tocheck{'))
    assert t.count(r'\mathcal{T}') == 5, (name, t.count(r'\mathcal{T}'))
    assert t.count('smaller ranges') == 0 and t.count('are the columns of') == 0, name
ia, iq = art3.index(r'\begin{abstract}'), qua3.index(r'\begin{abstract}')
assert art3[ia:] == qua3[iq:], 'the two versions differ after the title block'

wr(art3, 'T3_paper_d3.tex')
wr(qua3, 'quantum', 'T3_paper_quantum_d3.tex')
wr(art3, 'T3_paper.tex')
wr(qua3, 'quantum', 'T3_paper_quantum.tex')

out = ['changes_d2_to_d3.txt   written by patch_T3_paper_d3.py', '',
       'From draft 2 (md5 %s) to draft 3 (md5 %s) of the paper, article class.' % (md5(art2), md5(art3)),
       'The same changes are made in the version for the class of the journal (md5 %s to %s).' % (md5(qua2), md5(qua3)),
       'E, U, I, G, L: findings of the third audit (AUDIT3_T3_paper_report.md). O: changes of the session.',
       '%d changes of the text, %d of the two headers and the date.' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)), '']
for k, (label, old, new) in enumerate(COMMON, 1):
    out += ['%d. %s' % (k, label), '   old: ' + old.replace(NL, r' \n '), '   new: ' + new.replace(NL, r' \n '), '']
wr(NL.join(out) + NL, 'changes_d2_to_d3.txt')
print('%d + %d replacements, each matched exactly once' % (len(COMMON), len(ARTICLE_ONLY) + len(QUANTUM_ONLY)))
print('T3_paper_d3.tex md5 %s   %d bytes' % (md5(art3), len(art3.encode('utf-8'))))
print('quantum/T3_paper_quantum_d3.tex md5 %s   %d bytes' % (md5(qua3), len(qua3.encode('utf-8'))))
sys.exit(0)
