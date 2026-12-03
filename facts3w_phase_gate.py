#!/usr/bin/env python3
# facts3w_phase_gate.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The phase gamma at the recurrence, U^T = gamma, for the chain U_F and the ring U_C: the gate of
# the derivation on the board (BOARD_T3_paper.md, Entry 6, section 11).
#
# Each gate exp(-i (pi/4) P) of one step is omega G_P, omega = exp(i pi/4), with
# G_P = ((1-i) - (1+i) P)/2, a matrix over Z[i, 1/2] with the eigenvalues -i (on P = +1) and 1.
# One step has g gates (g = 3N + 1 on the chain, g = 3C on the ring), so U = omega^g V with V over
# Z[i, 1/2].  If V^T = c then c is a fourth root of unity, and (the lemma) for even T:
#     c tr V = tr V          if 4 | T,
#     c tr V = conj(tr V)    if T = 2 mod 4;
# for odd T:  c tr(V^2) = tr V if T = 3 mod 4, and c tr(V^2) = conj(tr V) if T = 1 mod 4.
#
#   W1  the trace of V for the chain, by a 2 x 2 transfer matrix, in exact arithmetic
#   W2  the residues of T_rec modulo 4 and 8, from the stored table
#   W3  the phase of the chain: c, the formula, the dense values of facts3v
#   W4  the ring: tr V, tr V^2 by a 4 x 4 transfer matrix, c, the dense values
#   W5  the lemma and the transfer matrices on dense matrices (numpy), small sizes
#
# Usage: python3 -I facts3w_phase_gate.py TABLE.json RING_OUT.txt FACTS3V_OUT.txt [more outputs of facts3v ...]
# W1 to W4 use the standard library only (exact arithmetic); W5 needs numpy.
#
# Predictions PW1 to PW5: board, Entry 6, section 11, written at 21:05 on 1 December 2026, before
# this script existed.
# First run: 17 PASS, 1 FAIL. The failure was in my expectation of a count (W4b: the odd C from 3 to
# 130 that 3 does not divide are 42, not 43); corrected. Then W4f and W4g were added: the characteristic
# polynomial of the 4 x 4 transfer matrix, which the proof for odd L uses.

import json
import re
import sys
import time
from fractions import Fraction as Fr

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


class G:
    # a Gaussian rational
    __slots__ = ('re', 'im')

    def __init__(self, re=0, im=0):
        self.re, self.im = Fr(re), Fr(im)

    def __add__(self, o):
        return G(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im

    def conj(self):
        return G(self.re, -self.im)

    def norm(self):
        return self.re * self.re + self.im * self.im

    def inv(self):
        n = self.norm()
        return G(self.re / n, -self.im / n)

    def __repr__(self):
        if self.im == 0:
            return str(self.re)
        if self.re == 0:
            return {1: 'i', -1: '-i'}.get(self.im, '%si' % self.im)
        return '%s%s%si' % (self.re, '+' if self.im > 0 else '-', '' if abs(self.im) == 1 else abs(self.im))


ONE, ZERO, I, MI = G(1), G(0), G(0, 1), G(0, -1)
KAPPA = G(Fr(1, 2), Fr(-1, 2))          # (1 - i)/2: the diagonal entry of G_Y in the basis of Z


def mmul(a, b):
    n, m, k = len(a), len(b[0]), len(b)
    out = [[ZERO] * m for _ in range(n)]
    for r in range(n):
        for c in range(m):
            acc = ZERO
            for t in range(k):
                acc = acc + a[r][t] * b[t][c]
            out[r][c] = acc
    return out


def mpow(a, e):
    n = len(a)
    out = [[ONE if r == c else ZERO for c in range(n)] for r in range(n)]
    while e:
        if e & 1:
            out = mmul(out, a)
        a = mmul(a, a)
        e >>= 1
    return out


def tr(a):
    acc = ZERO
    for r in range(len(a)):
        acc = acc + a[r][r]
    return acc


def gpow(x, e):
    out = ONE
    for _ in range(e):
        out = out * x
    return out


def beta(z1, z2):
    return MI if z1 == z2 else ONE          # the eigenvalue of G_ZZ: -i on Z Z = +1


def phi(z, f=1):
    return gpow(MI, f) if z == 1 else ONE   # f gates G_Z on the site: (-i)^f on Z = +1


ZS = (1, -1)
S = [[beta(a, b) for b in ZS] for a in ZS]


def dmat(f):
    return [[phi(ZS[r], f) if r == c else ZERO for c in range(2)] for r in range(2)]


def tr_chain(n):
    # tr V for the chain of n sites: boundary sites carry two gates G_Z, the others one
    row = [[phi(z, 2) for z in ZS]]
    for j in range(2, n + 1):
        row = mmul(mmul(row, S), dmat(2 if j == n else 1))
    return gpow(KAPPA, n) * (row[0][0] + row[0][1])


TN = [[KAPPA * x for x in r] for r in mmul(S, dmat(1))]       # the normalised transfer matrix
# two time slices on the ring: the state of a site is (z1, z2)
ST = [(a, b) for a in ZS for b in ZS]


def w2(s):
    a, b = s
    return KAPPA * KAPPA * (ONE if a == b else G(-1)) * phi(a) * phi(b)


T2 = [[beta(s[0], t[0]) * beta(s[1], t[1]) * w2(t) for t in ST] for s in ST]

if len(sys.argv) < 4:
    print('usage: python3 -I facts3w_phase_gate.py TABLE.json RING_OUT.txt FACTS3V_OUT.txt [more ...]')
    sys.exit(2)
print('facts3w_phase_gate.py   python %s' % sys.version.split()[0])
print()
with open(sys.argv[1]) as fh:
    TAB = json.load(fh)
TREC = {n: TAB[str(n)]['T'] for n in range(2, 129)}
L_ST = {}
with open(sys.argv[2]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
DENSE = {'chain': {}, 'ring': {}}
for path in sys.argv[3:]:
    kind = None
    with open(path) as fh:
        for line in fh:
            mm = re.match(r'(chain|ring)  size: k', line)
            if mm:
                kind = mm.group(1)
            elif kind and re.match(r'\s+\d+:\d+', line):
                for a, b in re.findall(r'(\d+):(\d+)', line):
                    assert DENSE[kind].get(int(a), int(b)) == int(b)
                    DENSE[kind][int(a)] = int(b)
                kind = None

# ---------------------------------------------------------------- W1
print('W1  tr V for the chain, V = omega^(-(3N+1)) U_F, by the 2 x 2 transfer matrix')
t2 = mmul(TN, TN)
check('W1a the normalised transfer matrix satisfies t^2 + t + 1 = 0 (so t^3 = 1)',
      all(t2[r][c] + TN[r][c] + (ONE if r == c else ZERO) == ZERO for r in range(2) for c in range(2)), True)
TRV = {n: tr_chain(n) for n in range(2, 129)}
print('      tr V for N = 2..7: %s' % '  '.join('%d: %r' % (n, TRV[n]) for n in range(2, 8)))
check('W1b tr V depends on N modulo 3 (number of N from 2 to 125 with tr V_(N+3) = tr V_N)', sum(TRV[n + 3] == TRV[n] for n in range(2, 126)), 124)


def cls(n):
    x = TRV[n]
    return 'square -1' if x * x == G(-1) else 'square 1' if x * x == ONE else 'norm 2' if x.norm() == 2 else 'other'


check('W1c [PW1] (tr V)^2 = -1 if N = 0, (tr V)^2 = 1 if N = 1, |tr V|^2 = 2 if N = 2 modulo 3 (number of N in agreement, N = 2..128)',
      sum(cls(n) == ('square -1', 'square 1', 'norm 2')[n % 3] for n in range(2, 129)), 127)
print()

# ---------------------------------------------------------------- W2
print('W2  T_rec modulo 4 and 8 (stored table, N = 2..128)')


def tclass(n):
    t = TREC[n]
    if (n + 1) % 3 == 0:
        return t % 8 == 0
    if n % 2 == 1:
        return t % 4 == 0
    return t % 4 == 2


check('W2a [PW2] 8 | T if 3 | N+1; 4 | T if N is odd; T = 2 mod 4 if N is even and 3 does not divide N+1 (number in agreement)',
      sum(tclass(n) for n in range(2, 129)), 127)
print()

# ---------------------------------------------------------------- W3
print('W3  the phase of the chain: U_F^T = omega^k')


def c_even(trv, t):
    # the lemma for even t and tr V not zero: the scalar c with V^t = c
    assert t % 2 == 0 and trv.norm() != 0
    return ONE if t % 4 == 0 else trv.conj() * trv.inv()


CN = {n: c_even(TRV[n], TREC[n]) for n in range(2, 129)}
check('W3a c is 1 or -1 at every N; c = -1 exactly when 6 | N (number in agreement)',
      (all(CN[n] in (ONE, G(-1)) for n in CN), sum((CN[n] == G(-1)) == (n % 6 == 0) for n in CN)), (True, 127))
KN = {n: ((3 * n + 1) * TREC[n] + (4 if CN[n] == G(-1) else 0)) % 8 for n in CN}
check('W3b [PW3] k = 0 if N is odd or 3 | N+1, and k is 2 or 6 otherwise (number in agreement)',
      sum((KN[n] == 0) if (n % 2 == 1 or (n + 1) % 3 == 0) else (KN[n] in (2, 6)) for n in KN), 127)
print('      k for N = 2..40: %s' % ' '.join('%d:%d' % (n, KN[n]) for n in range(2, 41)))
print('      sizes up to 128 with gamma = i: %d; with gamma = -i: %d; with gamma = 1: %d'
      % (sum(v == 2 for v in KN.values()), sum(v == 6 for v in KN.values()), sum(v == 0 for v in KN.values())))
ev = [n for n in KN if n % 2 == 0 and (n + 1) % 3 != 0]
check('W3e for even N with 3 not dividing N+1 the phase is (-1)^[6 | N] i^((N+1) T/2), with an odd exponent (number in agreement; number of such N)',
      (sum(KN[n] == (2 * ((n + 1) * TREC[n] // 2) + (4 if n % 6 == 0 else 0)) % 8 and ((n + 1) * TREC[n] // 2) % 2 == 1 for n in ev), len(ev)), (42, 42))
check('W3f the numbers of sizes up to 128 with gamma = 1, i, -i, and the first size with -i',
      (sum(v == 0 for v in KN.values()), sum(v == 2 for v in KN.values()), sum(v == 6 for v in KN.values()), min(n for n in KN if KN[n] == 6)), (85, 28, 14, 16))


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def k_jacobi(n):
    t = TREC[n]
    if t % 4 == 0:
        return 0
    return ((0 if jacobi(3, n + 1) == 1 else 4) - 2 * (t // 2)) % 8      # (3 | N+1) (-i)^(T/2)


check('W3g the same phase written with the Jacobi symbol: 1 if 4 | T, and (3 | N+1) (-i)^(T/2) if T = 2 mod 4 (number in agreement, N = 2..128)',
      sum(KN[n] == k_jacobi(n) for n in KN), 127)
check('W3h for even N with 3 not dividing N+1 the Jacobi symbol (3 | N+1) is 1 if N+1 is 1 or 11 modulo 12 and -1 if N+1 is 5 or 7 modulo 12 (number in agreement; residues that occur)',
      (sum(jacobi(3, n + 1) == (1 if (n + 1) % 12 in (1, 11) else -1) for n in ev), sorted(set((n + 1) % 12 for n in ev))), (42, [1, 5, 7, 11]))
dn = sorted(DENSE['chain'])
check('W3c [PW3] the dense values of facts3v equal the formula (sizes: %s)' % ' '.join(map(str, dn)),
      [n for n in dn if DENSE['chain'][n] != KN[n]], [])
check('W3d the nine sizes of Ref. AVG, N = 2..10: gamma = 1, 1, i, 1, i, 1, 1, 1, i', [KN[n] for n in range(2, 11)], [0, 0, 2, 0, 2, 0, 0, 0, 2])
print()

# ---------------------------------------------------------------- W4
print('W4  the ring: V = omega^(-3C) U_C, U_C^L = omega^k')
TRR = {c: tr(mpow(TN, c)) for c in range(3, 131)}
check('W4a [PW4] tr V = 2 if 3 | C and -1 otherwise (number in agreement, C = 3..130)',
      sum(TRR[c] == (G(2) if c % 3 == 0 else G(-1)) for c in TRR), 128)
oddL = [c for c in TRR if L_ST[c] % 2 == 1]
check('W4b L(C) is odd exactly when C is odd and 3 does not divide C (number in agreement); number of such C',
      (sum((L_ST[c] % 2 == 1) == (c % 2 == 1 and c % 3 != 0) for c in TRR), len(oddL)), (128, 42))
TR2 = {c: tr(mpow(T2, c)) for c in oddL}
print('      the 4 x 4 transfer matrix, times 2, rows (z1, z2) = ++, +-, -+, --: %s' % [[G(2) * x for x in r] for r in T2])
pw = [None] + [tr(mpow(T2, k)) for k in range(1, 5)]
el = [ONE]
for k in range(1, 5):          # Newton's identities: the elementary symmetric functions of the eigenvalues
    acc = ZERO
    for j in range(1, k + 1):
        term = el[k - j] * pw[j]
        acc = acc + (term if j % 2 == 1 else G(-1) * term)
    el.append(G(acc.re / k, acc.im / k))
check('W4f its characteristic polynomial is x^4 + x^3 + x + 1 = (x + 1)^2 (x^2 - x + 1): e1, e2, e3, e4', [repr(x) for x in el[1:]], ['-1', '0', '-1', '1'])
check('W4g tr V^2 on the ring is 2 (-1)^C + 2 cos(pi C/3), that is 4, -1, 1, -4, 1, -1 for C = 0..5 modulo 6 (number in agreement, C = 3..130)',
      sum(tr(mpow(T2, c)) == G((4, -1, 1, -4, 1, -1)[c % 6]) for c in range(3, 131)), 128)
check('W4c [PW4] tr V^2 = -1 at every C with odd L (the values that occur)', sorted(set(repr(v) for v in TR2.values())), ['-1'])
CR = {}
for c in TRR:
    t = L_ST[c]
    if t % 2 == 0:
        CR[c] = c_even(TRR[c], t)
    else:   # c tr V^2 = tr V (L = 3 mod 4) or conj(tr V) (L = 1 mod 4); tr V is real here
        CR[c] = (TRR[c] if t % 4 == 3 else TRR[c].conj()) * TR2[c].inv()
check('W4d [PW4] c = 1 at every C from 3 to 130 (number)', sum(v == ONE for v in CR.values()), 128)
KR = {c: (3 * c * L_ST[c]) % 8 for c in TRR}
dr = sorted(DENSE['ring'])
check('W4e [PW4] the dense values of facts3v equal omega^(3 C L) (sizes: %s)' % ' '.join(map(str, dr)),
      [c for c in dr if DENSE['ring'][c] != KR[c]], [])
print('      k for C = 3..24: %s' % ' '.join('%d:%d' % (c, KR[c]) for c in range(3, 25)))
print()

# ---------------------------------------------------------------- W5
print('W5  dense matrices (numpy): the entries of V, the traces, the lemma')
import numpy as np     # noqa: E402

OM = np.exp(1j * np.pi / 4)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def op(p, j, n):
    out = np.array([[1.0 + 0j]])
    for k in range(n):
        out = np.kron(out, p if k == j else np.eye(2))
    return out


def rot(p):
    return (np.eye(len(p)) - 1j * p) / np.sqrt(2)          # exp(-i (pi/4) P)


def dense(n, ring):
    u = np.eye(2 ** n, dtype=complex)
    for j in range(n - 1):
        u = rot(op(Z, j, n) @ op(Z, j + 1, n)) @ u
    if ring:
        u = rot(op(Z, n - 1, n) @ op(Z, 0, n)) @ u
    for j in range(n):
        u = rot(op(Z, j, n)) @ u
    if not ring:
        u = rot(op(Z, 0, n)) @ rot(op(Z, n - 1, n)) @ u     # the boundary fields b_1 = b_N = pi/4
    for j in range(n):
        u = rot(op(Y, j, n)) @ u
    g = 3 * n if ring else 3 * n + 1
    return u, u * OM ** (-g)


def cnum(x):
    return complex(float(x.re), float(x.im))


bad_entries, bad_trace, bad_lemma, bad_c, bad_tr2 = [], [], [], [], []
for ring, sizes in ((False, range(2, 9)), (True, range(3, 9))):
    for n in sizes:
        u, v = dense(n, ring)
        t = L_ST[n] if ring else TREC[n]
        e = v * 2 ** n
        if np.max(np.abs(e - np.round(e.real) - 1j * np.round(e.imag))) > 1e-9:
            bad_entries.append((ring, n))
        exact = TRR[n] if ring else TRV[n]
        if abs(np.trace(v) - cnum(exact)) > 1e-9:
            bad_trace.append((ring, n))
        vt = np.linalg.matrix_power(v, t)
        c = vt[0, 0]
        if np.max(np.abs(vt - c * np.eye(2 ** n))) > 1e-8:
            bad_c.append((ring, n, 'not scalar'))
        want = cnum(CR[n] if ring else CN[n])
        if abs(c - want) > 1e-8:
            bad_c.append((ring, n, c))
        m = t + 1 if t % 2 == 0 else t + 2
        lhs = np.trace(np.linalg.matrix_power(v, m))
        rhs = c * np.trace(v) if t % 2 == 0 else c * np.trace(v @ v)
        if abs(lhs - rhs) > 1e-7:
            bad_lemma.append((ring, n))
        if ring and n in TR2 and abs(np.trace(v @ v) - cnum(TR2[n])) > 1e-9:
            bad_tr2.append(n)
        if abs(np.linalg.matrix_power(u, t)[0, 0] - OM ** ((KR if ring else KN)[n])) > 1e-8:
            bad_c.append((ring, n, 'U^T'))
check('W5a [PW5] sizes where 2^n V has an entry that is not a Gaussian integer (chain N = 2..8, ring C = 3..8)', bad_entries, [])
check('W5b [PW5] sizes where tr V differs from the transfer-matrix value', bad_trace, [])
check('W5c sizes where V^T is not the scalar c found above, or U^T is not omega^k', bad_c, [])
check('W5d [PW5] sizes where tr V^(T+1) differs from c tr V (even T), or tr V^(T+2) from c tr V^2 (odd T)', bad_lemma, [])
check('W5e ring sizes with odd L (5, 7) where tr V^2 differs from the 4 x 4 transfer-matrix value', bad_tr2, [])
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
