#!/usr/bin/env python3
# facts3x_suggest_gate.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# What is taken from the report of the agent asked for suggestions (audit/SUGGEST1_T3_paper_report.md),
# recomputed here before it enters the paper.
#
#   X1  the 28 cycle lengths that Martin, Odlyzko and Wolfram (1984) list for the second-order rule
#       with x + 1 + 1/x, N = 3 to 30 (quoted from the OEIS entry A085596 and from the paper as read
#       on the web), against the stored orders L(3) to L(30)
#   X2  the transition function T = (CZ on every bond)(H on every site) of Raussendorf (2005):
#       its matrix against that of the chain with g = 0; T^(N+1) and the mirror; the signs
#   X3  U_F as a circuit: omega^(-(2N+1)) (HS on every site)(CZ on every bond), on dense matrices
#   X4  three values of the period used in one sentence of the introduction
#   X5  the phases that the agent computed by a method of its own, against the formula of the theorem
#       on the phase on the chain (Theorem 9 of draft 7 and of draft 8)
#   X6  Theorem 3.1 of Sutner (2000): two phrases of its statement in the text layer
#   X7  the chain without boundary fields (g = pi/4, b_1 = b_N = 0): the order of its matrix against
#       L(2N); the fixed space; the period with the signs; the trace of one step
#
# Usage: python3 -I facts3x_suggest_gate.py CLIFFORD_DIR TABLE.json RING_OUT.txt AGENT_S04_OUT.txt SUTNER.pdf
#   CLIFFORD_DIR: the folder that holds clifford.py (the exact tableau module of this project).
# X3 needs numpy; the rest is the standard library and clifford.py.
#
# Predictions: board, Entry 6, sections 16 and 17, written before the first run of each part.

import importlib.util
import json
import os
import random
import re
import subprocess
import sys
import time
from fractions import Fraction as Fr

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol), flush=True)


if len(sys.argv) != 6:
    print('usage: python3 -I facts3x_suggest_gate.py CLIFFORD_DIR TABLE.json RING_OUT.txt AGENT_S04_OUT.txt SUTNER.pdf')
    sys.exit(2)
spec = importlib.util.spec_from_file_location('clifford', os.path.join(sys.argv[1], 'clifford.py'))
cl = importlib.util.module_from_spec(spec)
sys.modules['clifford'] = cl
spec.loader.exec_module(cl)
with open(sys.argv[2]) as fh:
    TAB = json.load(fh)
TREC = {n: TAB[str(n)]['T'] for n in range(2, 129)}
L_ST = {}
with open(sys.argv[3]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
print('facts3x_suggest_gate.py   python %s' % sys.version.split()[0])
print()

# ---------------------------------------------------------------- X1
print('X1  Martin, Odlyzko and Wolfram, Commun. Math. Phys. 93, 219 (1984), Sec. 4E; OEIS A085596 (QUOTED, read on the web on 1 December 2026)')
MOW = [6, 6, 15, 12, 9, 12, 42, 30, 93, 24, 63, 18, 510, 24, 255, 84, 513, 60, 1170, 186, 6141, 48, 3075, 126, 3066, 36, 9831, 1020]
check('X1a the list has 28 terms, for N = 3 to 30', len(MOW), 28)
check('X1b sizes from 3 to 30 at which the listed cycle length differs from the stored order L(C)', [c for c in range(3, 31) if MOW[c - 3] != L_ST[c]], [])
check('X1c the listed values at N = 4, 8, 16 are 3 N / 2', [MOW[c - 3] for c in (4, 8, 16)], [6, 12, 24])
print()

# ---------------------------------------------------------------- X2
print('X2  Raussendorf, Phys. Rev. A 72, 052301 (2005), Eqs. (1) and (3): T = (CZ on the bonds)(H on the sites), T^(N+1) = mirror')


def chain_map(n, m_field, ring=False):
    # the Clifford map of U = (kicks exp(-i pi/4 Y)) (exp(-i pi/4 Z Z) on bonds) (exp(-i pi/4 Z))^m_j on site j
    maps = []
    for j in range(n - 1):
        maps.append(cl.conj_exp_ZZ(n, j, j + 1))
    if ring:
        maps.append(cl.conj_exp_ZZ(n, n - 1, 0))
    for j in range(n):
        for _ in range(m_field[j] % 4):
            maps.append(cl.conj_exp_Z(n, j))
    for j in range(n):
        maps.append(cl.conj_exp_Y(n, j))
    return cl.compose_all(maps)


def raussendorf(n):
    maps = [cl.conj_H(n, j) for j in range(n)] + [cl.conj_CZ(n, j, j + 1) for j in range(n - 1)]
    return cl.compose_all(maps)


def is_mirror(c, n, signs=True):
    ok = True
    for j in range(n):
        x, z, k = c.imgX[j]
        ok = ok and (x, z) == (1 << (n - 1 - j), 0) and (k == 0 or not signs)
        x, z, k = c.imgZ[j]
        ok = ok and (x, z) == (0, 1 << (n - 1 - j)) and (k == 0 or not signs)
    return ok


def xz_swapped_bits(c, n):
    # the matrix of the map after the exchange of x and z, as a tuple of bit pairs
    return ([(p[1], p[0]) for p in c.imgZ], [(p[1], p[0]) for p in c.imgX])


bad_matrix, bad_T, bad_T_early, g0_bits, g0_signs, g2_signs = [], [], [], [], [], []
for n in range(2, 65):
    t = raussendorf(n)
    u0 = chain_map(n, [1] + [0] * (n - 2) + [1])          # g = 0, b_1 = b_N = pi/4
    u2 = chain_map(n, [3] + [2] * (n - 2) + [3])          # g = pi/2
    a, b = xz_swapped_bits(t, n)
    if a != [p[:2] for p in u0.imgX] or b != [p[:2] for p in u0.imgZ]:
        bad_matrix.append(n)
    tp = t.power(n + 1)
    if not is_mirror(tp, n):
        bad_T.append(n)
    if any(is_mirror(t.power(e), n, signs=False) or t.power(e).is_identity_bits() for e in range(1, n + 1)):
        bad_T_early.append(n)
    up = u0.power(n + 1)
    if not is_mirror(up, n, signs=False):
        g0_bits.append(n)
    if not is_mirror(up, n):
        g0_signs.append(n)
    if not is_mirror(u2.power(n + 1), n):
        g2_signs.append(n)
check('X2a sizes (N = 2..64) where the matrix of T, after the exchange of x and z, is not the matrix of the chain with g = 0', bad_matrix, [])
check('X2b sizes where T^(N+1) is not the mirror with all signs +', bad_T, [])
check('X2c sizes where a power of T below N + 1 is the mirror or the identity on the bits', bad_T_early, [])
check('X2d sizes where the (N+1)-th power of the chain with g = 0 is not the mirror on the bits', g0_bits, [])
print('      chain with g = 0: sizes where the (N+1)-th power is the mirror on the bits and some sign is -: %s' % g0_signs)
print('      chain with g = pi/2: the same: %s' % (g2_signs if len(g2_signs) < 40 else '%d sizes, the first %s' % (len(g2_signs), g2_signs[:8])))
print()

# ---------------------------------------------------------------- X3
print('X3  U_F = omega^(-(2N+1)) (H S on every site)(CZ on every bond), dense, N = 2..7')
import numpy as np     # noqa: E402

OM = np.exp(1j * np.pi / 4)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.array([[1, 0], [0, 1j]])


def op(p, j, n):
    out = np.array([[1.0 + 0j]])
    for k in range(n):
        out = np.kron(out, p if k == j else np.eye(2))
    return out


def rot(p):
    return (np.eye(len(p)) - 1j * p) / np.sqrt(2)


def dense_UF(n):
    u = np.eye(2 ** n, dtype=complex)
    for j in range(n - 1):
        u = rot(op(Z, j, n) @ op(Z, j + 1, n)) @ u
    for j in range(n):
        u = rot(op(Z, j, n)) @ u
    u = rot(op(Z, 0, n)) @ rot(op(Z, n - 1, n)) @ u
    for j in range(n):
        u = rot(op(Y, j, n)) @ u
    return u


def dense_circuit(n):
    u = np.eye(2 ** n, dtype=complex)
    for j in range(n - 1):
        zz = op(Z, j, n) @ op(Z, j + 1, n)
        cz = (np.eye(2 ** n) + op(Z, j, n) + op(Z, j + 1, n) - zz) / 2
        u = cz @ u
    for j in range(n):
        u = op(H @ S, j, n) @ u
    return u


check('X3a sizes (N = 2..7) where U_F differs from omega^(-(2N+1)) times the circuit by more than 1e-12',
      [n for n in range(2, 8) if np.max(np.abs(dense_UF(n) - OM ** (-(2 * n + 1)) * dense_circuit(n))) > 1e-12], [])


def dense_g0(n):
    # the chain with g = 0 and b_1 = b_N = pi/4
    u = np.eye(2 ** n, dtype=complex)
    for j in range(n - 1):
        u = rot(op(Z, j, n) @ op(Z, j + 1, n)) @ u
    u = rot(op(Z, 0, n)) @ rot(op(Z, n - 1, n)) @ u
    for j in range(n):
        u = rot(op(Y, j, n)) @ u
    return u


def dense_hcz(n):
    u = np.eye(2 ** n, dtype=complex)
    for j in range(n - 1):
        zz = op(Z, j, n) @ op(Z, j + 1, n)
        u = ((np.eye(2 ** n) + op(Z, j, n) + op(Z, j + 1, n) - zz) / 2) @ u
    for j in range(n):
        u = op(H, j, n) @ u
    return u


check('X3b sizes (N = 2..7) where the chain with g = 0 differs from omega^(-(N+1)) (H on every site)(CZ on every bond)',
      [n for n in range(2, 8) if np.max(np.abs(dense_g0(n) - OM ** (-(n + 1)) * dense_hcz(n))) > 1e-12], [])
check('X3c sizes (N = 2..7) where the 2(N+1)-th power of the chain with g = 0 differs from (-i)^((N+1)^2), or its (N+1)-th power is a multiple of the identity',
      [n for n in range(2, 8) if np.max(np.abs(np.linalg.matrix_power(dense_g0(n), 2 * (n + 1)) - (-1j) ** ((n + 1) ** 2) * np.eye(2 ** n))) > 1e-9
       or abs(abs(np.trace(np.linalg.matrix_power(dense_g0(n), n + 1))) - 2 ** n) < 1e-6], [])
print()

# ---------------------------------------------------------------- X4
print('X4  periods named in the introduction')
check('X4a T_rec(63), T_rec(127); T_rec(100) and its leading digits', (TREC[63], TREC[127], TREC[100], str(TREC[100])[:3], len(str(TREC[100]))),
      (192, 384, TREC[100], '225', 16))
print('      T_rec(100) = %d' % TREC[100])
check('X4b sizes (N = 2..128) with T_rec < 2 (N+1); sizes with T_rec = 2 (N+1)',
      ([n for n in TREC if TREC[n] < 2 * (n + 1)], [n for n in TREC if TREC[n] == 2 * (n + 1)]), ([], [4]))
print()

# ---------------------------------------------------------------- X5
print('X5  the phases computed by the agent with sums of Gauss type (its file s04_out.txt), against the theorem on the phase on the chain')
rows = []
with open(sys.argv[4]) as fh:
    for line in fh:
        mm = re.match(r'N=(\d+) Nmod8=\d+ T=(\d+) .*gamma=omega\^(\d)', line)
        if mm:
            rows.append(tuple(int(x) for x in mm.groups()))


def k_formula(n):
    return ((3 * n + 1) * TREC[n] + (4 if n % 6 == 0 else 0)) % 8


check('X5a number of sizes in the file; the largest; sizes whose period differs from the stored one; sizes whose phase differs from the formula',
      (len(rows), max(r[0] for r in rows), [r[0] for r in rows if r[1] != TREC[r[0]]], [r[0] for r in rows if r[2] != k_formula(r[0])]), (54, 64, [], []))
check('X5b of these, the sizes with gamma = i and with gamma = -i', ([r[0] for r in rows if r[2] == 2], [r[0] for r in rows if r[2] == 6]),
      ([4, 6, 10, 12, 18, 22, 28, 30, 34, 36], [16, 24, 42, 54, 64]))
print()

# ---------------------------------------------------------------- X6
print('X6  Sutner, Theor. Comput. Sci. 230, 49 (2000), Theorem 3.1 (read on the page image; two phrases in the text layer)')
txt = subprocess.run(['pdftotext', '-raw', sys.argv[5], '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
txt = re.sub(r'\s+', ' ', txt)
check('X6a "Theorem 3.1." and "is the suborder of 2 in the multiplicative group"',
      (txt.count('Theorem 3.1.'), txt.count('is the suborder of 2 in the multiplicative group')), (1, 1))
check('X6b "be an irreducible polynomial of degree k and d its depth"', txt.count('be an irreducible polynomial of degree k and d its depth'), 1)
print()
# ---------------------------------------------------------------- X7
print('X7  the chain without boundary fields: J = g = h = pi/4, b_1 = b_N = 0')


def mat_mul(a, b, n):
    # a, b: lists of n rows (bit masks, bit c = column c); returns a b over F_2
    out = []
    for r in range(n):
        acc, row, j = 0, a[r], 0
        while row:
            if row & 1:
                acc ^= b[j]
            row >>= 1
            j += 1
        out.append(acc)
    return out


def mat_pow(a, e, n):
    out = [1 << j for j in range(n)]
    while e:
        if e & 1:
            out = mat_mul(out, a, n)
        a = mat_mul(a, a, n)
        e >>= 1
    return out


def free_matrix(n):
    # M' on vectors (x | z), x in bits 0..n-1, z in bits n..2n-1:  x' = B' x + z,  z' = x
    rows = []
    for j in range(n):
        r = 0
        if j > 0:
            r |= 1 << (j - 1)
        if j < n - 1:
            r |= 1 << (j + 1)
        if 0 < j < n - 1:
            r |= 1 << j
        rows.append(r | (1 << (n + j)))
    rows += [1 << j for j in range(n)]
    return rows


def ident(n):
    return [1 << j for j in range(n)]


def order_from(a, n, bound):
    # the order of a, known to divide bound
    assert mat_pow(a, bound, n) == ident(n)
    o = bound
    for p in cl.factorint(bound):
        while o % p == 0 and mat_pow(a, o // p, n) == ident(n):
            o //= p
    return o


bad_order = [n for n in range(2, 66) if order_from(free_matrix(n), 2 * n, L_ST[2 * n]) != L_ST[2 * n]]
check('X7a [PX7a] sizes (N = 2..65) where the order of the matrix differs from L(2N)', bad_order, [])


def rotl(x, c):
    return ((x << 1) | (x >> (c - 1))) & ((1 << c) - 1)


def rotr(x, c):
    return (x >> 1) | ((x & 1) << (c - 1))


def reflect(x, c):
    # site j (bit j-1, j = 1..c) to site c + 1 - j
    return sum(((x >> (j - 1)) & 1) << (c - j) for j in range(1, c + 1))


def rank(vs):
    basis = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p not in basis:
                basis[p] = v
                break
            v ^= basis[p]
    return len(basis)


bad_sym = []
for n in range(2, 41):
    c = 2 * n
    # monomial u^j is site j, bit j - 1, for j = 1..c (u^c = 1 is site c); multiplication by u is a rotation
    vs, v = [], (1 << (c - 1)) | 1               # 1 + u  = site c + site 1
    for k in range(n):
        vs.append(v)
        v = rotl(v, c) ^ rotr(v, c)              # times s = u + 1/u
    if any(reflect(x, c) != x for x in vs) or rank(vs) != n:
        bad_sym.append(n)
check('X7b [PX7b] sizes (N = 2..40) where the vectors (1+u) s^k, k < N, are not N independent vectors invariant under the reflection', bad_sym, [])


def kernel_plus_one(a, n):
    # the vectors v with a v = v (a acts on columns: (a v)_r = parity(row_r & v)); returned as a basis
    rows = [a[r] ^ (1 << r) for r in range(n)]
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p not in piv:
                piv[p] = r
                break
            r ^= piv[p]
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = 1 << f
        for p in sorted(piv):                    # back substitution from the low pivots up
            if bin(piv[p] & v & ~(1 << p)).count('1') % 2:
                v |= 1 << p
        basis.append(v)
    return basis


def qprime(n):
    x = sum(1 << (j - 1) for j in range(1, n + 1) if j % 3 != 2)
    return x | (x << n)


bad_fix = []
for n in range(2, 66):
    a = free_matrix(n)
    ker = kernel_plus_one(a, 2 * n)
    want = [qprime(n)] if n % 3 == 0 else []
    if ker != want:
        bad_fix.append(n)
check('X7c [PX7c] sizes (N = 2..65) where the fixed space is not: zero if 3 does not divide N, spanned by q\' if 3 | N', bad_fix, [])


def y_string(n, xmask):
    # the product of Y over the sites of xmask, as a Pauli (x, z, k): Y = i X Z
    return (xmask, xmask, bin(xmask).count('1') % 4)


bad_T, bad_eps, bad_res = [], [], []
for n in range(2, 65):
    u = chain_map(n, [1] * n)
    L = L_ST[2 * n]
    p = u.power(L)
    scalar = p.is_identity()
    if not p.is_identity_bits() or scalar != (n % 3 != 0) or not u.power(2 * L).is_identity():
        bad_T.append(n)
    for q in cl.factorint(L):                    # no proper divisor of L gives the identity on the bits
        if u.power(L // q).is_identity_bits():
            bad_T.append((n, q))
    if n % 3 == 0:
        xm = qprime(n) & ((1 << n) - 1)
        Q = y_string(n, xm)
        if u.apply(Q) != Q:
            bad_eps.append(n)
        c = cl.conj_pauli(n, Q)
        if p.imgX != c.imgX or p.imgZ != c.imgZ:
            bad_res.append(n)
check('X7d [PX7d] sizes (N = 2..64) where it fails that the L(2N)-th power is the identity on the bits, is the identity with the signs exactly when 3 does not divide N, that the 2 L(2N)-th power is the identity, and that no L(2N)/p-th power is the identity on the bits',
      bad_T, [])
check('X7e [PX7d] sizes with 3 | N where U Q\' U^(-1) is not +Q\'; where the L(2N)-th power is not the conjugation by Q\'', (bad_eps, bad_res), ([], []))


def symp(a, b, n):
    xa, za, xb, zb = a & ((1 << n) - 1), a >> n, b & ((1 << n) - 1), b >> n
    return (bin(xa & zb).count('1') + bin(za & xb).count('1')) % 2


def sum_over_period(a, n, e):
    # 1 + a + ... + a^(e-1), by the binary expansion of e:  S_(2k) = S_k (1 + a^k),  S_(k+1) = S_k a + 1
    s, pw = [0] * n, ident(n)                    # S_0 = 0, a^0
    for bit in bin(e)[2:]:
        s = [x ^ y for x, y in zip(s, mat_mul(s, pw, n))]
        pw = mat_mul(pw, pw, n)
        if bit == '1':
            s = [x ^ y for x, y in zip(mat_mul(s, a, n), ident(n))]
            pw = mat_mul(pw, a, n)
    return s


bad_S = []
for n in range(2, 31):
    a = free_matrix(n)
    s = sum_over_period(a, 2 * n, L_ST[2 * n])
    q = qprime(n)
    for col in range(2 * n):
        v = 1 << col
        sv = sum(((bin(s[r] & v).count('1') % 2) << r) for r in range(2 * n))
        want = q if (n % 3 == 0 and symp(v, q, n)) else 0
        if sv != want:
            bad_S.append(n)
            break
check('X7f [PX7e] sizes (N = 2..30) where the sum over a period is not: zero if 3 does not divide N, a -> <a,q\'> q\' if 3 | N', bad_S, [])

# the trace of one step, normalised: (1-i)/2 for each kick; -i for each bond with z z' = 1 and each field gate with z = 1


class G:
    __slots__ = ('re', 'im')

    def __init__(self, re=0, im=0):
        self.re, self.im = Fr(re), Fr(im)

    def __add__(self, o):
        return G(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def norm(self):
        return self.re * self.re + self.im * self.im


KAPPA, MI, ONE = G(Fr(1, 2), Fr(-1, 2)), G(0, -1), G(1)


def trace_free(n):
    # sum over z of prod phi(z_j) prod beta(z_j z_(j+1)), times kappa^n; one field gate on every site
    v = [MI, ONE]                                 # phi(+1) = -i, phi(-1) = 1
    for _ in range(n - 1):
        v = [(v[0] * MI + v[1]) * MI, v[0] + v[1] * MI]
    t = v[0] + v[1]
    for _ in range(n):
        t = t * KAPPA
    return t


check('X7g [PX7f] sizes (N = 2..128) where |tr|^2 of the normalised step is not 2 (3 | N) or 1 (otherwise)',
      [n for n in range(2, 129) if trace_free(n).norm() != (2 if n % 3 == 0 else 1)], [])
u3 = np.eye(8, dtype=complex)
for j in range(2):
    u3 = rot(op(Z, j, 3) @ op(Z, j + 1, 3)) @ u3
for j in range(3):
    u3 = rot(op(Z, j, 3)) @ u3
for j in range(3):
    u3 = rot(op(Y, j, 3)) @ u3
t3 = trace_free(3)
check('X7h the same trace at N = 3 on the dense matrix (difference below 1e-12)',
      abs(np.trace(u3) * OM ** (-8) - complex(float(t3.re), float(t3.im))) < 1e-12, True)
print('      periods with the signs for N = 2..12: %s' % ' '.join('%d:%d' % (n, L_ST[2 * n] * (2 if n % 3 == 0 else 1)) for n in range(2, 13)))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
