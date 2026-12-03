#!/usr/bin/env python3
# build_T3_onefile.py   (quantum-emergence session, topic T3, 2 December 2026)
#
# Makes one file out of the paper and its supplement, for the preprint record: the paper as it is,
# and after its reference list the text of the supplement under an unnumbered heading.  Nothing is
# rewritten: the text of the paper is that of T3_paper_dN.tex, the text of the appended part is that
# of T3_supplement_dN.tex between its title and its reference list, with the references to the paper
# made internal (the prefix "P-" of the labels goes).  The journal gets the two separate files.
#
# Usage: python3 build_T3_onefile.py N      (N the number of the draft; writes T3_onefile_dN.tex
#        and the copy T3_onefile.tex in this folder)

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = '\n'
if len(sys.argv) != 2 or not sys.argv[1].isdigit():
    print('usage: python3 build_T3_onefile.py N')
    sys.exit(2)
N = sys.argv[1]


def rd(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as fh:
        return fh.read()


def once(text, needle):
    assert text.count(needle) == 1, (needle, text.count(needle))
    return text.index(needle)


paper = rd('T3_paper_d%s.tex' % N)
supp = rd('T3_supplement_d%s.tex' % N)

# the body of the supplement: after its title, before its reference list
a = once(supp, r'\maketitle') + len(r'\maketitle')
b = once(supp, r'\begin{thebibliography}')
body = supp[a:b].strip(NL)
n_ref = len(re.findall(r'\\(?:eq)?ref\{P-', body))
body = re.sub(r'\\(eq)?ref\{P-', lambda m: '\\' + (m.group(1) or '') + 'ref{', body)
assert 'P-' not in re.sub(r'\\texttt\{[^}]*\}', '', body), 'a prefix is left'
labels = set(re.findall(r'\\label\{([^}]+)\}', paper))
used = set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}', body))
assert used <= labels, sorted(used - labels)
assert r'\label{' not in body and r'\bibitem' not in body
# the reference lists of the two files are the same list
bib = lambda t: t[t.index(r'\begin{thebibliography}'):t.index(r'\end{thebibliography}')]
assert bib(paper) == bib(supp)
# the title of the supplement, as the heading of the appended part
m = re.search(r'\\title\{Supplementary material to ``[^\']*\'\':\\\\ (the checks by exact computation)\}', supp)
assert m, 'title of the supplement not found'

end = once(paper, r'\end{document}')
head = paper[:end].rstrip(NL)
first = head.split(NL)[0]
assert first.startswith('% T3_paper.tex   draft ' + N + ','), first
head = head.replace(first, '% T3_onefile.tex   the paper of draft ' + N + ' with its supplementary material in one file; made by build_T3_onefile.py, not to be edited by hand.'
                    + NL + first, 1)
out = (head + NL + NL
       + r'\clearpage' + NL
       + r'\renewcommand{\labelitemi}{$\bullet$}' + NL
       + r'\phantomsection' + NL
       + r'\section*{Supplementary material: ' + m.group(1) + '}' + NL + NL
       + body + NL + NL
       + r'\end{document}' + NL)
for name in ('T3_onefile_d%s.tex' % N, 'T3_onefile.tex'):
    with open(os.path.join(HERE, name), 'w', encoding='utf-8') as fh:
        fh.write(out)
md5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
print('paper md5 %s, supplement md5 %s' % (md5(paper), md5(supp)))
print('T3_onefile_d%s.tex md5 %s   %d bytes; %d references to the paper made internal' % (N, md5(out), len(out.encode('utf-8')), n_ref))
