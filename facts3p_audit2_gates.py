#!/usr/bin/env python3
# facts3p_audit2_gates.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Recomputation of findings of the second audit (draft 0 of the paper) before the text is changed.
#   S1  finding E1: what the paper of Vadali and Turner credits to Sutner and to Guan and He
#   S2  finding U2: how the source paper presents the model and its family of parameters
#   S3  finding G2: the circuit of von Keyserlingk et al., its one-site gate and its matrix
#   S4  finding G3: the polynomials behind o(5) = 5 and o(7) = 9
#   S5  finding G4: the order of Phi^2 in Theorem 7(a) at small sizes
#
# Usage:  python3 -I facts3p_audit2_gates.py AVG.pdf VT.pdf
# Standard library only; needs pdftotext (poppler).  The PDFs are data: they are read through
# pdftotext, nothing in them is executed, and the script is kept outside their folder.

import cmath
import math
import re
import subprocess
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    if tol:
        ok = abs(got - expected) <= tol
    else:
        ok = got == expected
    tag = 'PASS' if ok else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


def pdf_text(path):
    raw = subprocess.run(['pdftotext', '-raw', path, '-'], capture_output=True, check=True).stdout
    t = raw.decode('utf-8', 'replace')
    for a, b in ((chr(0x2019), "'"), (chr(0x2018), "'"), (chr(0x201C), '"'), (chr(0x201D), '"'),
                 (chr(0x2013), '-'), (chr(0x2014), '-'), (chr(0xFB01), 'fi'), (chr(0xFB02), 'fl'),
                 (chr(0xFB00), 'ff')):
        t = t.replace(a, b)
    t = re.sub(r'-\n(?=[a-z])', '', t)          # hyphen at a line break inside a word
    return re.sub(r'\s+', ' ', t)


def count(text, needle):
    return text.count(re.sub(r'\s+', ' ', needle))


if len(sys.argv) != 3:
    print('usage: python3 -I facts3p_audit2_gates.py AVG.pdf VT.pdf')
    sys.exit(2)
print('facts3p_audit2_gates.py   python %s' % sys.version.split()[0])
print()
avg = pdf_text(sys.argv[1])
vt = pdf_text(sys.argv[2])

# ------------------------------------------------------------------ S1  finding E1
print('S1  finding E1: the credits in the paper of Vadali and Turner (arXiv:2502.10898v2)')
check('S1a the rule for the cycle length is tied to Guan and He',
      (count(vt, 'established by Guan and He [7]'), count(vt, 'which Guan and He do in Theorem 3.4 of [7]')),
      (1, 1))
check('S1b one theorem and the recursions are said to be proven in the reference [17]',
      (count(vt, 'The following theorem is proven in Ref. [17]'), count(vt, 'These recursions (proven in [17])')),
      (1, 1))
check('S1c the references [7] and [17] are Guan and He, and Sutner',
      (count(vt, '[7] Guan, P.-H. and He, Y. (1986)'), count(vt, '[17] Sutner, K. (2000)')), (1, 1))
check('S1d the words proven in or proved in occur with [17] only in those two places',
      len(re.findall(r'prove[nd] in (?:Ref\. )?\[17\]', vt)), 2)
check('S1e the theorems 2.3, 3.1, 3.2, 3.3, 3.4 and 3.6 exist in that paper',
      [count(vt, 'Theorem %s' % k) > 0 for k in ('2.3', '3.1', '3.2', '3.3', '3.4', '3.6')], [True] * 6)
i1 = vt.find('The following theorem is proven in Ref. [17]')
i2 = vt.find('These recursions (proven in [17])')
labels = [(m.start(), m.group(1)) for m in re.finditer(r'Theorem (3\.[1-6])\.', vt)]
first = {}
for pos, lab in labels:
    first.setdefault(lab, pos)
print('      first statement of each theorem, in order of position: %s'
      % [lab for lab, pos in sorted(first.items(), key=lambda kv: kv[1])])
check('S1f the credit to [17] stands directly before Theorem 3.1, and the recursions after Theorem 3.2 begins',
      (0 < first.get('3.1', -1) - i1 < 80, first.get('3.2', 10 ** 9) < i2 < first.get('3.3', -1)), (True, True))
print()

# ------------------------------------------------------------------ S2  finding U2
print('S2  finding U2: the model and the family in the source paper (arXiv:2610.17137v1)')
check('S2a the model is called a well known model with three references',
      count(avg, 'well known model, kicked Ising 1D chain [52-54]'), 1)
check('S2b the family of Eq. (32) has g = (r/s) pi',
      (count(avg, 'we restrict attention to the one-parameter family'), count(avg, 'r, s ' + chr(0x2208) + ' Z. (32)')), (1, 1))
check('S2c the word introduce is not used by that paper for the model',
      len(re.findall(r'introduce[sd]? (?:the|a) (?:kicked|model)', avg)), 0)
print()

# ------------------------------------------------------------------ S3  finding G2
print('S3  finding G2: the circuit of von Keyserlingk et al., Eq. (33)')
I2 = [[1, 0], [0, 1]]
X = [[0, 1], [1, 0]]
Y = [[0, -1j], [1j, 0]]
Z = [[1, 0], [0, -1]]


def mm(A, B):
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def dag(A):
    return [[A[j][i].conjugate() if isinstance(A[j][i], complex) else A[j][i] for j in range(len(A))]
            for i in range(len(A[0]))]


def lin(*terms):
    n = len(terms[0][1])
    return [[sum(c * M[i][j] for c, M in terms) for j in range(n)] for i in range(n)]


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def dist(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A)))


Aop = lin((-1, X), (1, Y), (-1, Z))
check('S3a (-X + Y - Z)^2 = 3, so the one-site gate exp(i pi/(3 sqrt 3) (-X+Y-Z)) is (1 + i(-X+Y-Z))/2',
      mm(Aop, Aop), [[3, 0], [0, 3]])
G2 = lin((1, I2), (1j, Aop))                      # twice the gate, with Gaussian integer entries
check('S3b twice the gate times its adjoint (exact)', mm(G2, dag(G2)), [[4, 0], [0, 4]])
check('S3c the gate sends X to Z and Z to -Y (four times the conjugates, exact)',
      (mm(mm(G2, X), dag(G2)), mm(mm(G2, Z), dag(G2))),
      (lin((4, Z)), lin((-4, Y))))


def site_op(P, s, C):
    out = [[1]]
    for j in range(C):
        out = kron(out, P if j == s else I2)
    return out


def string_op(ops, C):
    out = [[1]]
    for j in range(C):
        out = kron(out, ops.get(j, I2))
    return out


devs = []
for C in (3, 4, 5):
    dim = 2 ** C
    g1 = [[v / 2 for v in row] for row in G2]
    G = [[1]]
    for j in range(C):
        G = kron(G, g1)
    diag = []
    for b in range(dim):
        z = [1 - 2 * ((b >> (C - 1 - j)) & 1) for j in range(C)]
        diag.append(cmath.exp(1j * math.pi / 4 * sum(z[j] * z[(j + 1) % C] for j in range(C))))
    U = [[G[i][j] * diag[j] for j in range(dim)] for i in range(dim)]
    Ud = dag(U)
    imX = mm(mm(U, site_op(X, 1, C)), Ud)
    imZ = mm(mm(U, site_op(Z, 1, C)), Ud)
    tX = string_op({0: Y, 1: Z, 2 % C: Y}, C) if C > 3 else string_op({0: Y, 1: Z, 2: Y}, C)
    tZ = site_op(Y, 1, C)
    devs.append((C, round(min(dist(imX, tX), dist(imX, lin((-1, tX)))), 12), round(dist(imZ, lin((-1, tZ))), 12)))
check('S3d dense, C = 3, 4, 5: U_f X_s U_f^-1 = +-Y_(s-1) Z_s Y_(s+1) and U_f Z_s U_f^-1 = -Y_s (deviations)',
      devs, [(3, 0.0, 0.0), (4, 0.0, 0.0), (5, 0.0, 0.0)])
print('      vectors (x|z): image of X_s is (u + 1/u | u + 1 + 1/u), image of Z_s is (1 | 1);')
print('      as columns they give the matrix [[u + 1/u, 1], [u + 1 + 1/u, 1]] of Eq. (59) of Sommers et al.')
print()

# ------------------------------------------------------------------ S4  finding G3
print('S4  finding G3: the polynomials G_5 and G_7 (polynomials over F_2 as integers, bit i for l^i)')


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def ppow(a, n):
    r = 1
    for _ in range(n):
        r = pmul(r, a)
    return r


def path_poly(n):
    p0, p1 = 0, 1                      # pi_0 = 0, pi_1 = 1, pi_(n+1) = x pi_n + pi_(n-1)
    for _ in range(n - 1):
        p0, p1 = p1, pmul(p1, 2) ^ p0
    return p1 if n >= 1 else 0


def G_poly(q):
    piq = path_poly(q)
    assert all(((piq >> i) & 1) == 0 for i in range(1, q, 2)), 'pi_q is not a square'
    g = [(piq >> (2 * i)) & 1 for i in range((q - 1) // 2 + 1)]       # pi_q(x) = g_q(x)^2 = g_q(x^2)
    h = (q - 1) // 2
    out = 0
    for i, gi in enumerate(g):
        if gi:
            out ^= pmul(1 << (h - i), ppow(0b111, i))                 # l^(h-i) (l^2 + l + 1)^i
    return out


check('S4a G_5(l) = l^4 + l^3 + l^2 + l + 1', G_poly(5), 0b11111)
check('S4b G_7(l) = l^6 + l^3 + 1', G_poly(7), 0b1001001)
check('S4c (l + 1) G_5 = l^5 + 1 and (l^3 + 1) G_7 = l^9 + 1, so the roots have the orders 5 and 9',
      (pmul(0b11, G_poly(5)), pmul(0b1001, G_poly(7))), ((1 << 5) | 1, (1 << 9) | 1))


def pmod0(a, m):
    dm = m.bit_length()
    while a.bit_length() >= dm:
        a ^= m << (a.bit_length() - dm)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod0(a, b)
    return a


check('S4d gcd(G_5, l + 1) = 1 and gcd(G_7, l^3 + 1) = 1, so no root has a smaller order',
      (pgcd(G_poly(5), 0b11), pgcd(G_poly(7), 0b1001)), (1, 1))
print()

# ------------------------------------------------------------------ S5  finding G4
print('S5  finding G4: Theorem 7(a), the order of Phi^2 with Phi = (l^(N+1) + 1)/(l + 1)')


def pmod(a, m):
    dm = m.bit_length()
    while a.bit_length() >= dm:
        a ^= m << (a.bit_length() - dm)
    return a


def order_of_l(m, bound):
    x = 1
    for n in range(1, bound + 1):
        x = pmod(x << 1, m)
        if x == 1:
            return n
    return None


ok = 0
for N in range(2, 41):
    phi = sum(1 << i for i in range(N + 1))            # 1 + l + ... + l^N
    o1 = order_of_l(phi, 4 * (N + 1))
    o2 = order_of_l(pmul(phi, phi), 4 * (N + 1))
    if o1 == N + 1 and o2 == 2 * (N + 1):
        ok += 1
check('S5a the order of l modulo Phi is N+1 and modulo Phi^2 is 2(N+1), N = 2 to 40', ok, 39)
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   (%.0f s)' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
sys.exit(1 if RES['FAIL'] else 0)
