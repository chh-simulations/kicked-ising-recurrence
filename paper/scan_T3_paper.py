#!/usr/bin/env python3
# scan_T3_paper.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The scan that the method asks for before a version goes out (section 2.4), as a kept script:
# register, cross-references, the paper against its supplement, fonts and the text layer.
# It does not replace the reading of the text dump.
#
# Usage: python3 -I scan_T3_paper.py PAPER.tex PAPER.pdf PAPER.log SUPPLEMENT.tex SUPPLEMENT.pdf SUPPLEMENT.log N_MARKS
#   N_MARKS: the number of open marks (\tocheck) that the paper is expected to have.
# Standard library only; needs pdftotext and pdffonts (poppler).
#
# Prediction Q8 (board, Entry 6, section 3a): every numbered lemma, theorem, corollary and remark
# other than the five general lemmas is named in the list of the supplement.

import re
import subprocess
import sys

RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0, warn=False):
    tag = 'PASS' if got == expected else ('WARN' if warn else 'FAIL')
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, check=True).stdout.decode('utf-8', 'replace')


if len(sys.argv) != 8:
    print('usage: python3 -I scan_T3_paper.py PAPER.tex PAPER.pdf PAPER.log SUPPLEMENT.tex SUPPLEMENT.pdf SUPPLEMENT.log N_MARKS')
    sys.exit(2)
ptex, ppdf, plog, stex, spdf, slog = sys.argv[1:7]
n_marks = int(sys.argv[7])
P = open(ptex, encoding='utf-8').read()
S = open(stex, encoding='utf-8').read()
PT = run('pdftotext', ppdf, '-')
ST = run('pdftotext', spdf, '-')
print('scan_T3_paper.py   python %s' % sys.version.split()[0])
print('  paper %s, supplement %s' % (ptex.split('/')[-1], stex.split('/')[-1]))
print()

print('S1  register')
BAN = re.compile(r'\b(hot|churning|parked|kin|practical teeth|does not move|genuinely|honestly|straightforward)\b', re.I)
body_p = P[P.index(r'\begin{document}'):]
body_s = S[S.index(r'\begin{document}'):]
check('S1a em-dashes in the two sources and the two text layers (U+2014, and --- in the sources)',
      [P.count('\u2014') + body_p.count('---'), S.count('\u2014') + body_s.count('---'), PT.count('\u2014'), ST.count('\u2014')], [0, 0, 0, 0])
check('S1b banned words in the two sources and the two text layers',
      [BAN.findall(body_p), BAN.findall(body_s), BAN.findall(PT), BAN.findall(ST)], [[], [], [], []])
heads = re.findall(r'\\(?:sub)?section\*?\{([^}]*)\}|\\paragraph\{([^}]*)\}', body_p)
names = ['Sutner', 'Zaidenberg', 'Zagier', 'Anand', 'Stephen', 'Sommers', 'Keyserlingk', 'Hunziker', 'Vadali', 'Nautrup', 'Briegel', 'Guan']
check('S1c names of persons in headings', [h for pair in heads for h in pair if any(n in h for n in names)], [])
# sentences that begin with a symbol: a dollar sign after a full stop and a space or a line break
sym = re.findall(r'(?<=\.\s)\$[^$]{0,40}\$', body_p)
check('S1d sentences of the paper that begin with a formula (found by pattern)', sym, [], warn=True)
print()

print('S2  open marks, cross-references, citations')
check('S2a open marks in the paper; in the supplement', (body_p.count(r'\tocheck{'), body_s.count(r'\tocheck{')), (n_marks, 0))
check('S2b "??" in the two text layers', (PT.count('??'), ST.count('??')), (0, 0))
logs = [open(f, encoding='latin-1').read() for f in (plog, slog)]
flag = re.compile(r'Warning|Overfull|Underfull|undefined|multiply|^!', re.M)
check('S2c lines of the two LaTeX logs with a warning, an overfull or underfull box, or an error', [len(flag.findall(x)) for x in logs], [0, 0])
labels = re.findall(r'\\label\{([^}]+)\}', P)
check('S2d labels of the paper defined twice', sorted(set(x for x in labels if labels.count(x) > 1)), [])
refs = set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}', P))
check('S2e references of the paper to labels that do not exist', sorted(refs - set(labels)), [])
bibkeys = re.findall(r'\\bibitem\{([^}]+)\}', P)
cited = set(k.strip() for grp in re.findall(r'\\cite\{([^}]+)\}', P) for k in grp.split(','))
check('S2f keys cited and not in the list; keys in the list and not cited', (sorted(cited - set(bibkeys)), sorted(set(bibkeys) - cited)), ([], []))
first = []
for grp in re.findall(r'\\cite\{([^}]+)\}', body_p):
    for k in grp.split(','):
        if k.strip() not in first:
            first.append(k.strip())
print('      order of first citation: %s' % ' '.join(first))
print('      order of the list:       %s' % ' '.join(bibkeys))
check('S2g the list is in the order of first citation', first == bibkeys, True, warn=True)
print()

print('S3  the paper against its supplement')
env = re.findall(r'\\begin\{(thm|lem|cor|rem)\}(?:\[[^\]]*\])?\\label\{([^}]+)\}', P)
check('S3a numbered statements of the paper: theorems, lemmas, corollaries, remarks',
      [sum(1 for e, _ in env if e == x) for x in ('thm', 'lem', 'cor', 'rem')], [sum(1 for e, _ in env if e == x) for x in ('thm', 'lem', 'cor', 'rem')])
general = {'lem:order', 'lem:residue', 'lem:twist', 'lem:local', 'lem:vanish'}
used = set(re.findall(r'\\(?:eq)?ref\{P-([^}]+)\}', S))
items = S[S.index(r'\begin{itemize}'):S.index(r'\end{itemize}')]
in_items = set(re.findall(r'\\(?:eq)?ref\{P-([^}]+)\}', items))
check('S3b [Q8] numbered statements, other than the five general lemmas, that the list of the supplement does not name',
      sorted(lab for _, lab in env if lab not in general and lab not in in_items), [])
check('S3c the five general lemmas exist in the paper and are named in the supplement outside the list',
      (sorted(general - set(lab for _, lab in env)), sorted(general - (used - in_items))), ([], []))
check('S3d labels that the supplement takes from the paper and the paper does not have', sorted(used - set(labels)), [])


def bib(t):
    return t[t.index(r'\begin{thebibliography}'):t.index(r'\end{thebibliography}')]


check('S3e the reference list of the supplement is that of the paper', bib(S) == bib(P), True)
scripts_s = set(re.findall(r'\\texttt\{(facts3[a-z\\_0-9]*)\}', S))
print('      scripts named in the supplement: %s' % ' '.join(sorted(x.replace('\\', '') for x in scripts_s)))
check('S3f names of scripts in the paper itself', len(re.findall(r'\\texttt\{facts3', P)), 0)
print()

print('S4  the PDF files')
for name, pdf in (('paper', ppdf), ('supplement', spdf)):
    rows = [r.split() for r in run('pdffonts', pdf).splitlines()[2:]]
    emb = sum(1 for r in rows if r[-5] != 'yes')
    uni = sum(1 for r in rows if r[-3] != 'yes')
    t3 = sum(1 for r in rows if 'Type' in r and r[r.index('Type') + 1] == '3')
    check('S4 %s: fonts not embedded, without a Unicode map, of Type 3 (of %d fonts)' % (name, len(rows)), (emb, uni, t3), (0, 0, 0))
# wc -w counts differently in a UTF-8 locale (it then splits at non-ASCII spaces too); the measure used here is that of the C locale
words = [int(subprocess.run(['wc', '-w'], input=t.encode('utf-8'), capture_output=True, env={'LC_ALL': 'C', 'PATH': '/usr/bin:/bin'}).stdout.split()[0])
         for t in (PT, ST)]
ab = P[P.index(r'\begin{abstract}'):P.index(r'\end{abstract}')]
print('      words by pdftotext and wc -w in the C locale: paper %d, supplement %d; pages: paper %s, supplement %s; words of the abstract in the source, about %d'
      % (words[0], words[1], re.search(r'Pages:\s+(\d+)', run('pdfinfo', ppdf)).group(1),
         re.search(r'Pages:\s+(\d+)', run('pdfinfo', spdf)).group(1), len(re.sub(r'\\[a-zA-Z]+|[${}]', ' ', ab).split())))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL' % (RES['PASS'], RES['WARN'], RES['FAIL']))
