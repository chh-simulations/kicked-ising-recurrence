#!/usr/bin/env python3
# facts3t_review1_gates.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The findings of the independent review of draft 5 (audit/REVIEW1_T3_paper_draft5_review.txt),
# recomputed before anything is adopted; a statement on the odd part of the circumference that
# answers one of its suggestions; and the paper of Hunziker, Machiavelo and Park.
#
#   T1  the places that the review names as typos of notation, in the source of draft 5
#   T2  the same places in the text of the PDF of draft 5 as pdftotext gives it
#   T3  the recurrence period at N = 35 (the review proposes 336 for the entry of Table 1)
#   T4  L(2^w c) = 2^w L(c) for odd c >= 3; L(2^w) = 3 . 2^(w-1)
#   T5  the fixed space of the ring matrix
#   T6  M. Hunziker, A. Machiavelo, J. Park, Theor. Comput. Sci. 320 (2004) 465-483: needles
#   T7  fixed strings and translation on the ring, from the explicit matrix; the ratio L(C)/C at C = 121
#
# Usage:  python3 -I facts3t_review1_gates.py TABLE.json RING_OUT.txt T3_paper_d5.tex DRAFT5.pdf HMP.pdf
# Standard library only; needs pdftotext (poppler).
#
# The predictions Q1 to Q5 were written on the board (BOARD_T3_paper.md, Entry 6, section 3) at
# 20:05 on 1 December 2026, before this script existed.
# Part T7 was added after the first runs of T1 to T6 (md5 of the script in that state:
# 46b681ba755d1c6c1006990997ccd747), for two statements that draft 6 takes up: the sentence on fixed
# strings and translation in the paragraph on the method, and the ratio at the odd part 121 in
# Remark 3. Its predictions Q6 and Q7 are on the board, Entry 6, section 3a, written at 20:17,
# before T7 existed. T1 to T6 are unchanged.

import json
import re
import subprocess
import sys
import time
from fractions import Fraction

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


def pdf_text(path, raw=False):
    out = subprocess.run(['pdftotext', '-raw' if raw else '-layout', path, '-'], capture_output=True, check=True).stdout
    t = out.decode('utf-8', 'replace')
    for cp, rep in ((0x2013, '-'), (0x2212, '-'), (0x2019, "'")):
        t = t.replace(chr(cp), rep)
    if raw:
        t = re.sub(r'-\n(?=[a-z])', '', t)
    return re.sub(r'\s+', ' ', t)


def pdeg(a):
    return a.bit_length() - 1


def pmod(a, m):
    dm = pdeg(m)
    while a.bit_length() - 1 >= dm:
        a ^= m << (pdeg(a) - dm)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def split2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k, n


if len(sys.argv) != 6:
    print('usage: python3 -I facts3t_review1_gates.py TABLE.json RING_OUT.txt T3_paper_d5.tex DRAFT5.pdf HMP.pdf')
    sys.exit(2)
print('facts3t_review1_gates.py   python %s' % sys.version.split()[0])
print()
with open(sys.argv[1]) as fh:
    TAB = json.load(fh)
L_ST = {}
with open(sys.argv[2]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
with open(sys.argv[3], encoding='utf-8') as fh:
    src = fh.read()
txt = pdf_text(sys.argv[4])
hmp = pdf_text(sys.argv[5], raw=True)

# ---------------------------------------------------------------- T1
print('T1  the places named by the review, in the source of draft 5 (number of occurrences)')
check('T1a Sec. 2.2 ("x is missing", "the form (,)"): the source has x, z and the angle brackets',
      (src.count(r'with $x,z\in\F^N$'), src.count(r'it preserves the form $\langle\cdot,\cdot\rangle$')), (1, 1))
check('T1b Theorem 2 ("y for gamma"): the source has gamma; no "=y R"',
      (src.count(r'Then $U^{P}=\gamma R$ with $\gamma$ a phase'), src.count('=y R')), (1, 0))
check('T1c Theorem 3 ("the bar is missing"): the source has "3 \\mid c" in the formula, in the introduction and in the theorem',
      src.count(r'2^{w+1}\ \text{(if } 3\mid c)'), 2)
check('T1d Lemma 3(b) ("V_q, then Psi_q"): the source has Psi_q only',
      (src.count(r'Let $\Psi_q(y)=(y^q+1)/(y+1)$'), src.count('V_q'), src.count(r'\Psi_q')), (1, 0, 4))
check('T1e Lemma 10 ("incomplete parenthetical"): the source has the form in angle brackets',
      src.count(r'because $M$ preserves $\langle\cdot,\cdot\rangle$ and $M\mathsf q=\mathsf q$'), 1)
check('T1f Lemma 13 ("delta is missing", twice): the source has delta',
      (src.count(r'where $\delta$ generates the maximal ideal'), src.count(r'that sends $X$ to $\delta$ is onto')), (1, 1))
check('T1g Lemma 14 ("an overline"): the source has T^(2^t) M_C^(2^t), no overline in the paper',
      (src.count(r'=T^{2^t}M_C^{2^t}'), src.count(r'\overline')), (1, 0))
check('T1h Theorem 7(c) ("three rows"): the matrix M_1 has two rows',
      src.count(r'$M_1=\begin{pmatrix}B_1&1\\1&0\end{pmatrix}$'), 1)
check('T1i Theorem 7(d) ("M_g1", "fixesy"): the subscript is "gl" (ten places), and "fixes" is followed by a space',
      (src.count(r'\mathrm{gl}'), src.count('g1'), src.count(r'fixes $\mathcal{Y}$ with the sign $+$')), (10, 0, 2))
check('T1j Table 1 at N = 35, and the head of Table 2 (the pair of column heads C and L(C), four times in one row)',
      (src.count(r'35 & $672^{\dagger}$'), src.count(r'$C$ & $L(C)$')), (1, 4))
print()

# ---------------------------------------------------------------- T2
print('T2  the same places in the text layer of the PDF of draft 5, as pdftotext gives it')
dag = chr(0x2020)
check('T2a "x, z" with the membership sign; delta in Lemma 13; the value 672 with a dagger; no "6721"',
      (txt.count('with x, z ' + chr(0x2208)), txt.count(chr(0x03B4) + ' generates the maximal ideal'),
       txt.count('672' + dag), txt.count('6721')), (1, 1, 1, 0))
check('T2b the fourteen daggers of Table 1 are in the text layer as daggers',
      len(re.findall(r'\d' + dag, txt)), 14)
print()

# ---------------------------------------------------------------- T3
print('T3  the chain at N = 35 (N + 1 = 36 = 2^2 . 9)')
v, q = split2(36)
e = v + 2 if q % 3 == 0 else (v + 1 if q > 1 else v)
P_formula = 2 ** e * 3 * 7                      # lcm{3 (v >= 1), o(9) = 7}
N = 35
mask = (1 << N) - 1
a, b, n, wper, per = 0, 1, 0, None, None
while per is None and n < 5000:
    a, b = b, (((b << 1) ^ (b >> 1)) & mask) ^ b ^ a
    n += 1
    if a == 0:
        wper = wper or n
        if b == 1:
            per = n
check('T3a [Q2] stored (P, T) at N = 35; the formula of Theorem 1 with v = 2, q = 9, e = v + 2 = 4, o(9) = 7; '
      'iteration of the recurrence (weak period, period)',
      ((TAB['35']['P'], TAB['35']['T']), (v, q, e, P_formula), (wper, per)), ((336, 672), (2, 9, 4, 336), (336, 336)))
check('T3b the value 336 proposed by the review is P(35); with e = v + 1 the formula would give 168, the value the '
      'review computed for P(35)', (336 == TAB['35']['P'], 2 ** (v + 1) * 21), (True, 168))
print()

# ---------------------------------------------------------------- T4
print('T4  the odd part of the circumference')
pairs = [(C,) + split2(C) for C in range(3, 131)]
bad = [(C, w, c) for C, w, c in pairs if c >= 3 and L_ST[C] != 2 ** w * L_ST[c]]
check('T4a [Q3] L(2^w c) = 2^w L(c) for odd c >= 3, all C from 3 to 130 with such an odd part (exceptions; number tested)',
      (bad, sum(1 for C, w, c in pairs if c >= 3)), ([], 122))
check('T4b [Q3] L(2^w) = 3 . 2^(w-1) for w = 1..7', [L_ST[2 ** w] for w in range(1, 8)], [3 * 2 ** (w - 1) for w in range(1, 8)])
check('T4c the ratio L(c)/c for the odd parts 3, 5, 7, 9, 15, and 3/2 for the powers of two',
      ([str(Fraction(L_ST[c], c)) for c in (3, 5, 7, 9, 15)], str(Fraction(L_ST[64], 64))),
      (['2', '3', '9/7', '14/3', '34'], '3/2'))
print('      largest ratio L(c)/c for odd c up to 129: c = %d, about %.3g'
      % max(((c, L_ST[c] / c) for c in range(3, 130, 2)), key=lambda t: t[1]))
print()

# ---------------------------------------------------------------- T5
print('T5  the fixed space of M_C: vectors (x | x) with (1 + u + 1/u) x = 0')
dims = [pdeg(pgcd((1 << C) | 1, 0b111)) for C in range(3, 131)]
check('T5a [Q4] its dimension is 2 if 3 | C and 0 otherwise, C = 3..130 (number of C)',
      sum(d == (2 if C % 3 == 0 else 0) for C, d in zip(range(3, 131), dims)), 128)
print()

# ---------------------------------------------------------------- T6
print('T6  M. Hunziker, A. Machiavelo, J. Park, Theor. Comput. Sci. 320 (2004) 465-483')
check('T6a journal line and two of the authors at the head',
      [w in hmp[:330] for w in ('Theoretical Computer Science 320 (2004) 465-483', 'Markus Hunziker', 'Jihun Park')], [True] * 3)
check('T6b the subject: reversibility of two-dimensional additive automata on square grids',
      hmp.count('to investigate reversibility of two-dimensional additive cellular automata on'), 1)
check('T6c the equation of its criterion, as the text layer has it',
      hmp.count('x + 1 x + y + 1 y = x2(n+1) = y2(n+1) = 1'), 1)
check('T6d [Q5] words that do not occur: period, clifford, pauli, quantum',
      [hmp.lower().count(w) for w in ('period', 'clifford', 'pauli', 'quantum')], [0] * 4)
print()

# ---------------------------------------------------------------- T7
print('T7  fixed strings and translation on the ring, from the explicit 2C x 2C matrix; the ratio at C = 121')


def rot(x, C):
    return ((x << 1) | (x >> (C - 1))) & ((1 << C) - 1)


def rot_back(x, C):
    return (x >> 1) | ((x & 1) << (C - 1))


def ring_step(x, z, C):
    # one step of M_C on (x | z): x' = (1 + u + 1/u) x + z, z' = x; x and z are bit masks of length C
    return x ^ rot(x, C) ^ rot_back(x, C) ^ z, x


def fixed_space(C):
    # the kernel of M_C + 1 on F_2^(2C), by elimination; a vector (x | z) is the mask x + (z << C)
    full = (1 << C) - 1
    basis, kernel = {}, []
    for j in range(2 * C):
        x, z = (1 << j, 0) if j < C else (0, 1 << (j - C))
        x2, z2 = ring_step(x, z, C)
        v, comb = (x2 ^ x) | ((z2 ^ z) << C), 1 << j
        while v:
            piv = v.bit_length() - 1
            if piv not in basis:
                basis[piv] = (v, comb)
                break
            v, comb = v ^ basis[piv][0], comb ^ basis[piv][1]
        if v == 0:
            kernel.append(comb)
    span = {0}
    for b in kernel:
        span |= {a ^ b for a in span}
    for a in span:
        x, z = a & full, a >> C
        assert ring_step(x, z, C) == (x, z)
    return len(kernel), span


inv_fixed, dim_ok, three_ok, cyc_ok, n3 = 0, 0, 0, 0, 0
for C in range(3, 131):
    full = (1 << C) - 1
    inv_fixed += sum(1 for x in (0, full) for z in (0, full) if (x or z) and ring_step(x, z, C) == (x, z))
    dim, span = fixed_space(C)
    dim_ok += dim == (2 if C % 3 == 0 else 0)
    if C % 3 == 0:
        n3 += 1
        xs = [sum(1 << j for j in range(C) if j % 3 != a) for a in range(3)]
        vs = [x | (x << C) for x in xs]
        three_ok += span == set(vs) | {0}
        sh = [rot(x, C) | (rot(x, C) << C) for x in xs]
        cyc_ok += set(sh) == set(vs) and all(sh[a] != vs[a] for a in range(3)) and sh[0] in (vs[1], vs[2])
check('T7a [Q6] vectors (0 or Omega | 0 or Omega) other than zero that M_C fixes, C = 3..130 (number)', inv_fixed, 0)
check('T7b [Q6] dimension of the fixed space from the explicit matrix: 2 if 3 | C, 0 otherwise (number of C in agreement)', dim_ok, 128)
check('T7c [Q6] for 3 | C the fixed vectors other than zero are the three (x | x), x the indicator of the sites not congruent to a modulo 3 (in agreement; number of such C)',
      (three_ok, n3), (43, 43))
check('T7d [Q6] for 3 | C the translation by one site permutes the three, and none is invariant (number of C)', cyc_ok, 43)
check('T7e [Q7] L(121) = 3 (2^55 - 1) = 108086391056891901; the integer part of L(121)/121 divided by 10^13',
      (L_ST[121] == 3 * (2 ** 55 - 1), L_ST[121] == 108086391056891901, L_ST[121] // 121 // 10 ** 13), (True, True, 89))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
