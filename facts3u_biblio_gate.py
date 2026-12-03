#!/usr/bin/env python3
# facts3u_biblio_gate.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The reference list of the paper, entry by entry, against the PDF files of the cited works.
#   U1  the authors and the title of each entry on the first page of its own file
#   U2  the identifier of each entry (arXiv number and version with its year, or journal, volume,
#       first page and year) in its own file
#   U3  the journal data that the own file does not print: where the other files cite them
#   U4  the entries of the paper's source: the same strings are in the \bibitem lines
#   U5  one statement that the introduction quotes from Ref. AVG (the self-dual point)
#
# Usage:  python3 -I facts3u_biblio_gate.py T3_paper_dN.tex KEY=FILE.pdf ...
#   keys: AVG SNBER SHG VT Sutner RCB VK1 VKX AVDG SVW GUWZ G Zaidenberg Sutner2 BR PNB HMP MOW Raussendorf
# Standard library only; needs pdftotext (poppler).
#
# The predictions U-P1 to U-P3 are on the board (BOARD_T3_paper.md, Entry 6, section 8), written
# before the first run. The entry of Guan and He has no file: it is checked as the other files cite it.
# Two entries were added to the list after this script was written (Martin, Odlyzko and Wolfram;
# Raussendorf). For draft 7 and draft 8 they had been read on the web and had no file. The author
# supplied both files on 2 December; from draft 9 on they are tested like the others (keys MOW and
# Raussendorf). The file of 1984 is a scan whose text layer has a zero for the last letter of the
# second surname, so its pattern allows that; the stamp of the file of 2005 is of the old arXiv form,
# without a subject class in brackets, so the pattern of the stamp allows that too.
# After the first runs (on draft 6: 44 PASS, 1 FAIL, the failure being the surname of Ref. SNBER, as
# predicted) two things changed in this script: the numbers in the labels are now read from the
# order of the list in the source, because draft 7 puts the list in the order of first citation;
# and part U5 was added.

import re
import subprocess
import sys
import time
import unicodedata

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0, warn=False):
    tag = 'PASS' if got == expected else ('WARN' if warn else 'FAIL')
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


def norm(s):
    for a, b in (('\u2013', '-'), ('\u2212', '-'), ('\u2014', '-'), ('\u2019', "'"), ('\ufb01', 'fi'), ('\ufb02', 'fl'),
                 ('\u03c3', 'sigma'), ('\u00df', 'ss')):
        s = s.replace(a, b)
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r'-\n(?=[a-z])', '', s)
    s = s.lower()
    s = re.sub(r'[^a-z0-9:.+-]+', ' ', s)
    return re.sub(r'\s+', ' ', s)


def pdf_text(path, first=None, last=None):
    cmd = ['pdftotext', '-raw']
    if first:
        cmd += ['-f', str(first), '-l', str(last)]
    out = subprocess.run(cmd + [path, '-'], capture_output=True, check=True).stdout
    return norm(out.decode('utf-8', 'replace'))


def has_all(text, needles):
    return all(re.search(n, text) is not None for n in needles)


def near(text, journal_rx, tokens, width=110):
    # the journal name followed, within `width` characters, by every token as a whole number
    for m in re.finditer(journal_rx, text):
        w = text[m.start():m.start() + width]
        if all(re.search(r'(?<![0-9])%s(?![0-9])' % t, w) for t in tokens):
            return True
    return False


# key: (number in the list, surnames as patterns, words of the title, own identifier, journal data)
#   own identifier: ('arxiv', id with version, year) or ('journal', pattern of the name, [volume, page, year])
#   journal data that the own file may not print: (pattern of the name, [volume, page, year]) or None
E = {
    'AVG': (1, ['anand', 'valluri', 'ghose'], ['cyclotomic structure and exact recurrences', 'floquet many-body quantum dynamics'],
            ('arxiv', '2610.17137v1', '2026'), None),
    'SNBER': (2, ['stephen', 'poulsen nautrup', 'bermejo-vega', 'eisert', 'raussendorf'],
              ['subsystem symmetries', 'quantum cellular automata', 'computational phases of quantum matter'],
              ('arxiv', '1806.08780v3', None), (r'quantum', ['3', '142', '2019'])),
    'SHG': (3, ['sommers', 'huse', 'gullans'], ['crystalline quantum circuits'],
            ('arxiv', '2210.10808v3', None), (r'prx quantum', ['4', '030313', '2023'])),
    'VT': (4, ['vadali', 'turner'], ['equality of cycle lengths in one- and two-dimensional', 'automata'],
           ('arxiv', '2502.10898v2', '2026'), None),
    'Sutner': (5, ['sutner'], ['automata and chebyshev-polynomials'],
               ('journal', r'theoretical computer science', ['230', '49', '2000']), None),
    'RCB': (7, ['romero', 'chen', 'ban'], ['kicked-ising quantum battery'], ('arxiv', '2511.17835v2', '2026'), None),
    'VK1': (8, ['von keyserlingk', 'rakovszky', 'pollmann', 'sondhi'],
            ['operator hydrodynamics', 'otocs', 'entanglement growth in systems without conservation laws'],
            ('arxiv', '1705.08910v1', '2017'), None),
    'VKX': (8, ['von keyserlingk', 'rakovszky', 'pollmann', 'sondhi'],
            ['operator hydrodynamics', 'otocs', 'entanglement growth in systems without conservation laws'],
            ('journal', r'physical review x', ['8', '021013', '2018']), None),
    'AVDG': (9, ['anand', 'valluri', 'davis', 'ghose'], ['quantum recurrences and the arithmetic of floquet dynamics'],
             ('arxiv', '2508.09933v3', None), (r'quantum', ['10', '2074', '2026'])),
    'SVW': (10, ['schlingemann', 'vogts', 'werner'], ['on the structure of clifford quantum cellular automata'],
            ('arxiv', '0804.4447v1', None), (r'(j\. ?math\. ?phys|journal of mathematical physics)', ['49', '112104', '2008'])),
    'GUWZ': (11, [r'g.{0,3}utschow', 'uphoff', 'werner', r'zimbor.{0,3}as'],
             ['time asymptotics and entanglement generation of clifford quantum cellular automata'],
             ('arxiv', '0906.3195v2', None), (r'(j\. ?math\. ?phys|journal of mathematical physics)', ['51', '015203', '2010'])),
    'G': (12, [r'g.{0,3}utschow'], ['entanglement generation of clifford quantum cellular automata'],
          ('arxiv', '1001.1062v1', None), (r'(appl\. ?phys\. ?b|applied physics b)', ['98', '623', '2010'])),
    'Zaidenberg': (13, ['zaidenberg'], ['periodic harmonic functions on lattices and points count in positive characteristic'],
                   ('arxiv', '0706.2228v2', '2007'), None),
    'Sutner2': (14, ['sutner'], ['decomposition of additive cellular automata'],
                ('journal', r'complex systems', ['13', '245', '2001']), None),
    'BR': (15, ['barua', 'ramakrishnan'], ['game', 'two-dimensional', 'additive', 'cellular', 'automata'],
           ('journal', r'theoretical computer science', ['154', '349', '1996']), None),
    'PNB': (16, ['poulsen nautrup', 'briegel'], ['measurement-based quantum computation from clifford quantum cellular automata'],
            ('arxiv', '2312.13185v2', '2024'), None),
    'HMP': (17, ['hunziker', 'machiavelo', 'park'], ['chebyshev polynomials over', 'reversibility of', 'automata on square grids'],
            ('journal', r'theoretical computer science', ['320', '465', '2004']), None),
    'MOW': (18, ['martin', r'odlyzk[o0]', 'wolfram'], ['algebraic properties of cellular automata'],
            ('journal', r'commun\. ?math\. ?p ?hys', ['93', '219', '1984']), None),
    'Raussendorf': (19, ['raussendorf'], ['quantum computation via translation-invariant operations on a chain of qubits'],
                    ('arxiv', 'quant-ph/0505122v2', None), (r'(phys\. ?rev\. ?a|physical review a)(?![a-z])', ['72', '052301', '2005'])),
}
GUAN_HE = (r'(j\. ?stat\. ?phys|journal of statistical physics)', ['43', '463', '1986'])

if len(sys.argv) < 3:
    print('usage: python3 -I facts3u_biblio_gate.py T3_paper_dN.tex KEY=FILE.pdf ...')
    sys.exit(2)
print('facts3u_biblio_gate.py   python %s' % sys.version.split()[0])
print()
with open(sys.argv[1], encoding='utf-8') as fh:
    src = fh.read()
ORDER = re.findall(r'\\bibitem\{(\w+)\}', src)
NUM = {k: ORDER.index({'VK1': 'VK', 'VKX': 'VK'}.get(k, k)) + 1 for k in E}
print('order of the list in the source: %s' % ' '.join(ORDER))
FILES = dict(a.split('=', 1) for a in sys.argv[2:])
missing = sorted(set(E) - set(FILES))
check('U0 every key has a file', missing, [])
P1 = {k: pdf_text(FILES[k], 1, 1) for k in E}
FULL = {k: pdf_text(FILES[k]) for k in E}

print()
print('U1  authors and title on the first page of the own file')
for k, (num, names, title, ident, jdata) in E.items():
    check('U1 [%d] %s: every surname; every part of the title' % (NUM[k], k),
          (has_all(P1[k], names), has_all(P1[k], [re.escape(t) for t in title])), (True, True))

print()
print('U2  the identifier in the own file (arXiv: the stamp of the first page; journal: name, volume, first page, year)')
for k, (num, names, title, ident, jdata) in E.items():
    if ident[0] == 'arxiv':
        # norm() turns the slash of an old identifier into a space; the subject class in brackets is optional
        m = re.search(r'arxiv:%s(?: \S+)? \d+ [a-z]+ (\d{4})' % re.escape(ident[1].replace('/', ' ')), P1[k])
        got = m.group(1) if m else None
        if ident[2] is None:
            print('      [%d] %s: stamp arXiv:%s, year of this version %s (the entry gives the year of the journal)' % (NUM[k], k, ident[1], got))
            check('U2 [%d] %s: the stamp arXiv:%s is on the first page' % (NUM[k], k, ident[1]), m is not None, True)
        else:
            check('U2 [%d] %s: the stamp arXiv:%s and its year' % (NUM[k], k, ident[1]), got, ident[2])
    else:
        check('U2 [%d] %s: journal, volume, first page, year in the own file' % (NUM[k], k), near(FULL[k], ident[1], ident[2]), True)

print()
print('U3  journal data that the own file may not print: the own file, and the other files that cite them')
for k, (num, names, title, ident, jdata) in E.items():
    if jdata is None:
        continue
    own = near(FULL[k], jdata[0], jdata[1])
    others = sorted(o for o in E if o != k and near(FULL[o], jdata[0], jdata[1]))
    print('      [%d] %s %s: in the own file %s; cited so in %s' % (NUM[k], k, jdata[1], own, others))
    check('U3 [%d] %s: volume, page and year after the journal name, in the own file or in another file' % (NUM[k], k),
          own or len(others) > 0, True, warn=True)


def cites_guan_he(text):
    # around the title: the two names, the journal, and volume, first page and year as whole numbers.
    # (The file that cites it puts the year before the title, so the window opens before the title.)
    title = 'exact results for deterministic cellular automata with additive rules'
    for m in re.finditer(re.escape(title), text):
        w = text[max(0, m.start() - 60):m.end() + 70]
        if (re.search(r'guan', w) and re.search(r'(?<![a-z])he(?![a-z])', w) and re.search(GUAN_HE[0], w)
                and all(re.search(r'(?<![0-9])%s(?![0-9])' % t, w) for t in GUAN_HE[1])):
            return True
    return False


others = sorted(o for o in E if cites_guan_he(FULL[o]))
print('      [%d] Guan and He %s: cited with title, journal, volume, first page and year in %s' % (ORDER.index('GuanHe') + 1, GUAN_HE[1], others))
check('U3 [%d] Guan and He: the files that cite it with these data' % (ORDER.index('GuanHe') + 1), others, ['VT'], warn=True)

print()
print('U4  the entries of the source of the paper carry the same data')
bib = src[src.index(r'\begin{thebibliography}'):src.index(r'\end{thebibliography}')]
items = re.findall(r'\\bibitem\{(\w+)\}(.*)', bib)
check('U4a number of entries; the entries that have no file among the arguments', (len(items), sorted(k for k, _ in items if k not in E and k != 'VK')),
      (19, ['GuanHe']))
nb = {key: norm(text.replace('~', ' ').replace('\\"u', 'u').replace("\\'a", 'a').replace('\\textbf', ' ')) for key, text in items}
bad = []
for k, (num, names, title, ident, jdata) in E.items():
    key = {'VK1': 'VK', 'VKX': 'VK'}.get(k, k)
    t = nb[key]
    ok = all(re.search(n.split(' ')[-1] if 'poulsen' not in n else 'poulsen nautrup', t) for n in names)
    if ident[0] == 'arxiv':
        ok = ok and ('arxiv:' + ident[1].replace('/', ' ').split('v')[0]) in t
    else:
        ok = ok and all(re.search(r'(?<![0-9])%s(?![0-9])' % x, t) for x in ident[2])
    if jdata is not None:
        ok = ok and all(re.search(r'(?<![0-9])%s(?![0-9])' % x, t) for x in jdata[1])
    if not ok:
        bad.append(k)
check('U4b entries whose surnames, identifier or journal data differ from those tested above', bad, [])
check('U4c the entry of Guan and He has volume 43, page 463, year 1986',
      all(re.search(r'(?<![0-9])%s(?![0-9])' % x, nb['GuanHe']) for x in GUAN_HE[1]), True)

print()
print('U5  quoted from Ref. AVG in the introduction')
check('U5a "The choices J = h = pi/4 place the bulk circuit at the self-dual point" (as the text layer has it)',
      len(re.findall(r'the choices j h .{0,8}4 place the bulk circuit at the self-dual point', FULL['AVG'])), 1)
check('U5b it introduces the model with references to the literature: "kicked Ising 1D chain [52-54]"',
      len(re.findall(r'well known model kicked ising 1d chain 52-54', FULL['AVG'])), 1)
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
