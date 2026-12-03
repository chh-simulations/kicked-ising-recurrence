#!/usr/bin/env python3
# facts3q_quotes_check4.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Statements of the paper draft about two further sources, checked against the text of their PDFs.
#   S1  A. Anand, D. Valluri, J. Davis, S. Ghose, arXiv:2508.09933v3 (accepted in Quantum)
#   S2  C. W. von Keyserlingk et al., Phys. Rev. X 8, 021013 (2018), the journal version
#   S3  the same statements of S2 in the arXiv version 1 of that paper, which was read before
#
# Usage:  python3 -I facts3q_quotes_check4.py AVDG.pdf VK_PRX.pdf VK_arXiv_v1.pdf
# Standard library only; needs pdftotext (poppler).  The PDFs are data: they are read through
# pdftotext, nothing in them is executed, and the script is kept outside their folder.

import re
import subprocess
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}

# characters replaced before the comparison, given by code point
TABLE = [(0x2019, "'"), (0x2018, "'"), (0x201C, '"'), (0x201D, '"'), (0x2013, '-'), (0x2014, '-'),
         (0x2212, '-'), (0xFB01, 'fi'), (0xFB02, 'fl'), (0xFB00, 'ff'), (0xFB03, 'ffi'),
         (0x00FE, '+'), (0x00BC, '='), (0x00F0, '('), (0x00DE, ')'), (0x2192, '->'),
         (0x00D7, 'x'), (0x03D5, 'phi'), (0x03C6, 'phi')]


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


def pdf_text(path):
    raw = subprocess.run(['pdftotext', '-raw', path, '-'], capture_output=True, check=True).stdout
    t = raw.decode('utf-8', 'replace')
    for cp, rep in TABLE:
        t = t.replace(chr(cp), rep)
    t = re.sub(r'-\n(?=[a-z])', '', t)          # a word divided at the end of a line
    return re.sub(r'\s+', ' ', t)


def count(text, needle):
    return text.count(re.sub(r'\s+', ' ', needle))


if len(sys.argv) != 4:
    print('usage: python3 -I facts3q_quotes_check4.py AVDG.pdf VK_PRX.pdf VK_arXiv_v1.pdf')
    sys.exit(2)
print('facts3q_quotes_check4.py   python %s' % sys.version.split()[0])
print()
avdg = pdf_text(sys.argv[1])
prx = pdf_text(sys.argv[2])
v1 = pdf_text(sys.argv[3])

# ------------------------------------------------------------------ S1
print('S1  Anand, Valluri, Davis, Ghose, arXiv:2508.09933v3')
head = avdg[:500]
check('S1a title and the four authors at the head of the paper',
      [w in head for w in ('Quantum recurrences and the arithmetic of Floquet dynamics', 'Amit Anand',
                           'Dinesh Valluri', 'Jack Davis', 'Shohini Ghose')], [True] * 5)
check('S1b the stamps: arXiv number with version, and accepted in Quantum on 8 April 2026 (one per page)',
      (count(avdg, 'arXiv:2508.09933v3') >= 1, count(avdg, 'Accepted in Quantum 2026-04-08')), (True, 18))
check('S1c the subject: exact, state-independent recurrences of Floquet systems',
      count(avdg, 'here we address the problem of exact, state-independent recurrences in a broad class of '
                  'finite-dimensional Floquet systems'), 1)
check('S1d the method: all possible recurrence times from the cyclotomic structure of the spectrum',
      count(avdg, "identifies all possible recurrence times by analyzing the cyclotomic structure of the "
                  "Floquet unitary's spectrum"), 1)
check('S1e Theorem 2.2: a unitary over a number field K with period n; a totient divides d![K : Q]',
      (count(avdg, 'Theorem 2.2. If U is a d x d unitary matrix whose entries are in a field K, which is a '
                   'finite extension of Q and is periodic with period n then'),
       count(avdg, '(n) divides d![K : Q], where')), (1, 1))
check('S1f the example is the kicked top',
      count(avdg, 'To illustrate our method, we study the quantum kicked top (QKT) model'), 1)
check('S1g many-body systems: Ising models are named as within reach of the method',
      (count(avdg, '3.2 Extension to periodically driven many-body systems'),
       count(avdg, 'such as central spin models [30] and Ising models [49] satisfy the above restrictions'),
       count(avdg, 'Our method can hence be directly applied to such models for finding exact quantum '
                   'recurrences')), (1, 1, 1))
check('S1h the words Clifford, kicked Ising and stabilizer do not occur',
      (count(avdg, 'Clifford'), count(avdg, 'kicked Ising'), count(avdg.lower(), 'stabilizer')), (0, 0, 0))
print()

# ------------------------------------------------------------------ S2
print('S2  von Keyserlingk, Rakovszky, Pollmann, Sondhi, Phys. Rev. X 8, 021013 (journal version)')
check('S2a the running head of the journal', count(prx, 'PHYS. REV. X 8, 021013 (2018)') >= 1, True)
check('S2b Section V: exact recurrences on time scales linear in the system size, with a pointer to Appendix F',
      (count(prx, 'instance, one can prove that translation-invariant Clifford circuits have exact recurrences'),
       count(prx, 'on time scales linear in system size trec = O(L) (see Appendix F)')), (1, 1))
check('S2c Appendix F, its aim: for a certain family of system sizes',
      count(prx, 'invariant Clifford circuits have linear-in-system-size recurrence times (for a certain '
                 'family of system sizes)'), 1)
check('S2d Appendix F, Theorem 1: at most 12L, at least for system sizes L = 2^n',
      count(prx, 'Theorem 1. Translation-invariant centered CQCAs U have linear-in-system-size recurrence '
                 'times (at most trec = 12L), at least for system sizes L = 2n'), 1)
check('S2e the circuit is Eq. (33): the two exponents and the number',
      (count(prx, 'An explicit example of such a circuit has q = 2'), count(prx, '(-Xs+Ys-Zs)'),
       count(prx, 'ZsZs+1 . (33)')), (1, 1, 1))
check('S2f the action on operators is Eq. (34)',
      count(prx, 'Zs -> Ys Ys -> Ys-1XsYs+1; Xs -> Ys-1ZsYs+1: (34)'), 1)
check('S2g the words self-dual do not occur', count(prx.lower(), 'self-dual'), 0)
check('S2h the references [59], [60], [61] of the journal version',
      (count(prx, '[59] D.-M. Schlingemann, H. Vogts, and R. F. Werner, On the'),
       count(prx, 'Entanglement Generation of Clifford Quantum Cellular Automata, Appl. Phys. B 98, 623 (2010)'),
       count(prx, 'Time Asymptotics and Entanglement Generation of Clifford Quantum Cellular Automata, '
                  'J. Math. Phys. (N.Y.) 51, 015203 (2010)')), (1, 1, 1))
check('S2i Appendix F rests on them: the formalism, two facts, and the step to sizes 2^n',
      (count(prx, 'We utilize the technology and formalism of Ref.'), count(prx, 'Fact F.1. (Ref. [60], Theorem II.5)'),
       count(prx, 'Fact F.2. (From Ref. [60], Proposition II.13)'),
       len(re.findall(r'Using this result, G\S{1,3}tschow et al\. show that', prx))), (1, 1, 1, 1))
print()

# ------------------------------------------------------------------ S3
print('S3  the same statements in the arXiv version 1')
COMMON = ['instance, one can prove that translation-invariant Clifford circuits have exact recurrences',
          'invariant Clifford circuits have linear-in-system-size recurrence times (for a certain family of '
          'system sizes)',
          'Translation-invariant centered CQCAs U have linear-in-system-size recurrence times (at most',
          '12L), at least for system sizes L',
          'An explicit example of such a circuit has q']
def squash(t):
    return re.sub(r'[\s\-]+', '', t)


# First run: S3b compared the needles as typed and failed on three of them.  The arXiv version
# writes "translation invariant" and "linear in system size" where the journal has hyphens, and
# "App. F" where the journal has "Appendix F".  The comparison now ignores hyphens and spaces.
prx_s, v1_s = squash(prx), squash(v1)
check('S3a five needles, each once in the journal version (hyphens and spaces ignored)',
      [prx_s.count(squash(n)) for n in COMMON], [1] * 5)
check('S3b the same five needles, each once in the arXiv version 1 (hyphens and spaces ignored)',
      [v1_s.count(squash(n)) for n in COMMON], [1] * 5)
check('S3c the three spellings of the arXiv version 1 that differ from the journal',
      (count(v1, 'one can prove that translation invariant Clifford circuits have exact recurrences'),
       count(v1, 'have linear in system size recurrence times (at most'),
       count(v1, 'linear in system size trec = O(L) (see App. F)')), (1, 1, 1))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   (%.0f s)' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
sys.exit(1 if RES['FAIL'] else 0)
