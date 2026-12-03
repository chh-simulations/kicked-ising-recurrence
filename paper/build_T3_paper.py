#!/usr/bin/env python3
# build_T3_paper.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Assembles draft 0 of the paper, T3_paper_d0.tex, from
#   T3_proofs.tex            version 2, the audited and patched proofs (taken over, not retyped)
#   paper_preamble.tex, paper_front.tex, paper_values.tex, paper_related.tex, paper_back.tex
#   tables_generated.tex     written by facts3o_paper_tables.py
# The text of the proofs is changed only by the replacements listed in REPL; each of them must
# match exactly once in its segment.  Usage: python3 build_T3_paper.py   (in any folder)
# Later drafts are made from draft 0 by patch scripts (patch_T3_paper_d1.py and so on).

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_MD5 = 'e6458cb1ea8991d47989784d99e21394'      # T3_proofs.tex version 2


def rd(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as fh:
        return fh.read()


def cut(s, a, b):
    assert s.count(a) == 1, ('start marker not unique', a, s.count(a))
    assert s.count(b) == 1, ('end marker not unique', b, s.count(b))
    i, j = s.index(a), s.index(b)
    assert i < j
    return s[i:j]


src = rd('T3_proofs.tex')
got = hashlib.md5(src.encode('utf-8')).hexdigest()
assert got == SRC_MD5, ('T3_proofs.tex is not version 2', got)

seg = {
    'macros': cut(src, '\\newtheorem{thm}{Theorem}', '\\newcommand{\\abstracttext}'),
    'setting': cut(src, '\\section{Setting and statements}', '\\section{One step on Pauli strings}'),
    'proofs': cut(src, '\\section{One step on Pauli strings}',
                  '\\section{Checks by exact computation}\\label{sec:checks}'),
    'checks': cut(src, '\\section{Checks by exact computation}\\label{sec:checks}',
                  '\\begin{thebibliography}{9}'),
    'bib': cut(src, '\\begin{thebibliography}{9}', '\\end{document}'),
}

REPL = [
    # theorems are numbered in the paper (A to G become 1 to 7)
    ('macros', '\\renewcommand{\\thethm}{\\Alph{thm}}\n', ''),
    # labels needed by the new text
    ('setting', '\\section{Setting and statements}', '\\section{Setting and statements}\\label{sec:setting}'),
    # a title with mathematics: plain text for the PDF bookmark
    ('setting', '\\subsection{Pauli strings and matrices over $\\F$}',
     '\\subsection{Pauli strings and matrices over \\texorpdfstring{$\\F$}{F2}}'),
    ('proofs', '\\section{One step on Pauli strings}', '\\section{One step on Pauli strings}\\label{sec:step}'),
    ('proofs', '\\section{The ring}', '\\section{The ring}\\label{sec:ring}'),
    ('proofs', '\\begin{rem}', '\\begin{rem}\\label{rem:o}'),
    # the section on the checks: the archive, the predictions, the remark by reference, the tables
    ('checks', 'The scripts and their outputs are in the archive that accompanies this note.',
     'The scripts and their outputs are in the archive named in the statement on data and code. '
     'Before each group of computations the expected outcome was written down and dated; '
     'the prediction files are in the same archive.'),
    ('checks', '\\item Remark~1: odd', '\\item Remark~\\ref{rem:o}: odd'),
    ('checks', '\\end{itemize}',
     '\\item Tables~\\ref{tab:chain} and \\ref{tab:ring} and the figures quoted in Secs.~\\ref{sec:intro}, '
     '\\ref{sec:setting} and \\ref{sec:related}: written from the stored results and recomputed by a second '
     'implementation (\\texttt{facts3o}).\n\\end{itemize}'),
]

log = ['build_T3_paper.py', 'source T3_proofs.tex md5 %s' % got, '']
for name, old, new in REPL:
    n = seg[name].count(old)
    assert n == 1, ('replacement does not match exactly once', name, old, n)
    seg[name] = seg[name].replace(old, new)
    log.append('[%s] 1 match' % name)
    log.append('   old: ' + old.replace('\n', '\\n'))
    log.append('   new: ' + new.replace('\n', '\\n'))

parts = [
    rd('paper_preamble.tex'), seg['macros'], rd('paper_front.tex'), seg['setting'],
    rd('paper_values.tex'), rd('tables_generated.tex'), rd('paper_related.tex'),
    seg['proofs'], seg['checks'], rd('paper_back.tex'), seg['bib'], '\\end{document}\n',
]
out = ''.join(parts)
with open(os.path.join(HERE, 'T3_paper_d0.tex'), 'w', encoding='utf-8') as fh:
    fh.write(out)

# the same text in the class of the journal: another preamble and title block, the body unchanged
front = rd('paper_front.tex')
assert front.count('\\begin{abstract}') == 1
body_from_abstract = front[front.index('\\begin{abstract}'):]
qparts = [rd('paper_preamble_quantum.tex'), seg['macros'], rd('paper_title_quantum.tex'),
          body_from_abstract] + parts[3:]
qout = ''.join(qparts)
os.makedirs(os.path.join(HERE, 'quantum'), exist_ok=True)
with open(os.path.join(HERE, 'quantum', 'T3_paper_quantum_d0.tex'), 'w', encoding='utf-8') as fh:
    fh.write(qout)
i0, j0 = out.index('\\begin{abstract}'), qout.index('\\begin{abstract}')
assert out[i0:] == qout[j0:], 'the two versions differ after the title block'

kept = sum(len(seg[k]) for k in ('macros', 'setting', 'proofs', 'checks', 'bib'))
log += ['', 'replacements: %d, each matched exactly once' % len(REPL),
        'characters taken over from T3_proofs.tex after the replacements: %d of %d in the output' % (kept, len(out)),
        'quantum/T3_paper_quantum_d0.tex md5 %s   %d bytes; identical to T3_paper_d0.tex from the abstract on'
        % (hashlib.md5(qout.encode('utf-8')).hexdigest(), len(qout.encode('utf-8'))),
        'T3_paper_d0.tex md5 %s   %d bytes' % (hashlib.md5(out.encode('utf-8')).hexdigest(), len(out.encode('utf-8')))]
with open(os.path.join(HERE, 'build_T3_paper.log'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(log) + '\n')
print('\n'.join(log[-3:]))
sys.exit(0)
