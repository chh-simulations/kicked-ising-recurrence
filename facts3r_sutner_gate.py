#!/usr/bin/env python3
# facts3r_sutner_gate.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The periods of the paper against K. Sutner, "sigma-Automata and Chebyshev-polynomials",
# Theor. Comput. Sci. 230, 49-73 (2000), and the statements quoted from five new sources.
#
#   N   numbers.  per+ and wper+ of the rule sigma+ on paths P_N (N = 2..128) and on cycles C_m
#       (m = 3..130), computed here from their definitions, against the stored orders P(N), L(C),
#       the stored recurrence times, and Sutner's formulas (6) and (7) as printed.
#   Q   quoted statements, as needles in the text of the PDFs:
#       Q1 Sutner;  Q2 Guetschow, arXiv:1001.1062v1;  Q3 Guetschow, Uphoff, Werner, Zimboras,
#       arXiv:0906.3195v2;  Q4 Schlingemann, Vogts, Werner, arXiv:0804.4447v1;  Q5 the booklet of the
#       conference Cellular Automata '86 (abstract of Guan and He);  Q6 the word "Sutner" in the PDFs
#       of the other papers.
#
# Definitions (Sutner, Section 5.2).  pi_0 = 0, pi_1 = 1, pi_{n+2} = x pi_{n+1} + pi_n over F_2.
#   S+ = 1 + adjacency matrix of the graph H over F_2.
#   per+(H)  = least n > 0 with pi_i(S+) = pi_{i+n}(S+) for all i >= 0;
#   wper+(H) = least n > 0 with pi_n(S+) = 0.
# With Mat = [[S+, 1], [1, 0]] one has Mat^n = [[pi_{n+1}(S+), pi_n(S+)], [pi_n(S+), pi_{n-1}(S+)]]
# (checked below on explicit matrices, N0), so per+ is the order of Mat and
# {n : pi_n(S+) = 0} = {n : Mat^n is a scalar} is the set of multiples of wper+.
#
# Method.  The algebra F_2[S+] is F_2[x]/(mu) with mu the minimal polynomial of S+ (path: degree N,
# verified on vectors, N1a) or the ring F_2[u]/(u^m - 1) (cycle).  pi_n is computed by the doubling
# rules pi_{2k} = S pi_k^2, pi_{2k+1} = pi_{k+1}^2 + pi_k^2.  A stored value n is accepted as an order
# when Mat^n = 1 and Mat^(n/r) != 1 for every prime r of n; a value w is accepted as wper+ when
# pi_w = 0 and pi_(w/r) != 0 for every prime r of w.  Where the period is at most BF_MAX the sequence
# is also iterated on vectors, with no polynomial arithmetic (brute force).
#
# Usage:  python3 -I facts3r_sutner_gate.py TABLE.json RING_OUT.txt SUTNER.pdf G.pdf GUWZ.pdf SVW.pdf
#                 CA86.pdf AVG.pdf SNBER.pdf SHG.pdf VT.pdf RCB.pdf VK_arXiv_v1.pdf AVDG.pdf VK_PRX.pdf
# Standard library only; needs pdftotext (poppler).  The PDFs are data: they are read through
# pdftotext, nothing in them is executed, and the script is kept outside their folder.
#
# The predictions P1 to P9 for part N were written on the board (BOARD_T3_paper.md, Entry 4,
# section 4) at 19:03 on 1 December 2026, before this script existed.

import json
import math
import random
import re
import subprocess
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}
NMAX, CMAX, BF_MAX = 128, 130, 2200000


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


# ---------------------------------------------------------------- integers
def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):      # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n)
        x = y = rng.randrange(0, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def primes_of(n):
    out = set()
    stack = [n]
    while stack:
        k = stack.pop()
        if k == 1:
            continue
        for p in (2, 3, 5, 7, 11, 13):
            while k % p == 0:
                out.add(p)
                k //= p
        if k == 1:
            continue
        if is_prime(k):
            out.add(k)
        else:
            d = rho(k)
            stack += [d, k // d]
    return sorted(out)


def lcm(a, b):
    return a * b // math.gcd(a, b)


def split2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k, n


# ---------------------------------------------------------------- polynomials over F_2 as integers
def pdeg(a):
    return a.bit_length() - 1


def pmod(a, m):
    dm = pdeg(m)
    while a.bit_length() - 1 >= dm:
        a ^= m << (pdeg(a) - dm)
    return a


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a, b):
    q, db = 0, pdeg(b)
    while a.bit_length() - 1 >= db:
        s = pdeg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def pderiv(a):
    r, i = 0, 1
    while a >> i:
        if (a >> i) & 1 and i % 2 == 1:
            r |= 1 << (i - 1)
        i += 1
    return r


def shift1(a):                     # the substitution x -> x + 1
    r = 0
    for i in range(pdeg(a), -1, -1):
        r = (r << 1) ^ r ^ ((a >> i) & 1)
    return r


PI = [0, 1]                        # pi_n as integers


def pi_poly(n):
    while len(PI) <= n:
        PI.append((PI[-1] << 1) ^ PI[-2])
    return PI[n]


# ---------------------------------------------------------------- rings
class PolyRing:                    # F_2[x]/(mu); the element S is x
    def __init__(self, mu):
        self.mu = mu
        self.one = pmod(1, mu)
        self.zero = 0

    def mulS(self, a):
        return pmod(a << 1, self.mu)

    def sqr(self, a):
        return pmod(pmul(a, a), self.mu)


class CycleRing:                   # F_2[u]/(u^m - 1); the element S is given by its exponents
    def __init__(self, m, plus):
        self.m = m
        self.mask = (1 << m) - 1
        self.plus = plus           # True: S = 1 + u + 1/u;  False: S = u + 1/u
        self.one = 1
        self.zero = 0

    def rot(self, a, s):
        s %= self.m
        return ((a << s) | (a >> (self.m - s))) & self.mask

    def mulS(self, a):
        r = self.rot(a, 1) ^ self.rot(a, self.m - 1)
        return r ^ a if self.plus else r

    def sqr(self, a):
        r, i = 0, 0
        while a:
            if a & 1:
                r ^= 1 << ((2 * i) % self.m)
            a >>= 1
            i += 1
        return r


def pi_pair(ring, n):              # (pi_n(S), pi_{n+1}(S)) in the ring
    a, b = ring.zero, ring.one
    for bit in bin(n)[2:]:
        a2, b2 = ring.sqr(a), ring.sqr(b)
        c0 = ring.mulS(a2)                     # pi_{2k}
        c1 = a2 ^ b2                           # pi_{2k+1}
        if bit == '1':
            a, b = c1, ring.mulS(c1) ^ c0      # pi_{2k+1}, pi_{2k+2}
        else:
            a, b = c0, c1
    return a, b


def mat_is_one(ring, n):
    a, b = pi_pair(ring, n)
    return a == ring.zero and b == ring.one


def is_order(ring, n):
    if n < 1 or not mat_is_one(ring, n):
        return False
    return all(not mat_is_one(ring, n // r) for r in primes_of(n))


def is_wper(ring, w):
    if w < 1 or pi_pair(ring, w)[0] != ring.zero:
        return False
    return all(pi_pair(ring, w // r)[0] != ring.zero for r in primes_of(w))


def wper_from_per(ring, per):      # wper+ is per or per/2; the value is then verified by is_wper
    if per % 2 == 0 and pi_pair(ring, per // 2)[0] == ring.zero:
        return per // 2
    return per


# ---------------------------------------------------------------- vectors (brute force)
def path_apply(v, N, plus):
    r = ((v << 1) ^ (v >> 1)) & ((1 << N) - 1)
    return r ^ v if plus else r


def brute(apply, e1, limit):
    """least n with w_n = 0, and least n with (w_n, w_{n+1}) = (0, e1); w_0 = 0, w_1 = e1."""
    a, b, n, wper = 0, e1, 0, None
    while n < limit:
        a, b = b, apply(b) ^ a
        n += 1
        if a == 0:
            if wper is None:
                wper = n
            if b == e1:
                return wper, n
    return wper, None


# ---------------------------------------------------------------- Sutner's formulas as printed
def br(cond):
    return 1 if cond else 0


def sutner6(m, D):                 # formula (6): wper+(P_m), m + 1 = 2^k p
    k, p = split2(m + 1)
    if p == 1:
        return 2 ** k * 3
    return 2 ** (k + 2 * br((m + 1) % 3 == 0)) * lcm(D, 3 ** br((m + 1) % 2 == 0))


def sutner7(m, D):                 # formula (7): wper+(C_m), m = 2^k p
    k, p = split2(m)
    if k == 0:
        return 2 ** br(m % 3 == 0) * lcm(3, D)
    return 2 ** (k - 1 + 2 * br(m % 3 == 0)) * lcm(3, D)


# ---------------------------------------------------------------- PDF text
TABLE = [(0x2019, "'"), (0x2018, "'"), (0x201C, '"'), (0x201D, '"'), (0x2013, '-'), (0x2014, '-'),
         (0x2212, '-'), (0xFB01, 'fi'), (0xFB02, 'fl'), (0xFB00, 'ff'), (0xFB03, 'ffi'),
         (0x00D7, 'x'), (0x00B7, '.'),
         # the text layer of Sutner's PDF gives three Greek letters as control characters
         (0x19, 'pi'), (0x1B, 'sigma'), (0x1A, 'rho'), (0x0E, 'ffi')]


def pdf_text(path, first=None, last=None):
    cmd = ['pdftotext', '-raw']
    if first is not None:
        cmd += ['-f', str(first), '-l', str(last)]
    raw = subprocess.run(cmd + [path, '-'], capture_output=True, check=True).stdout
    t = raw.decode('utf-8', 'replace')
    for cp, rep in TABLE:
        t = t.replace(chr(cp), rep)
    t = re.sub(r'-\n(?=[a-z])', '', t)          # a word divided at the end of a line
    return re.sub(r'\s+', ' ', t)


def count(text, needle):
    return text.count(re.sub(r'\s+', ' ', needle))


def pages(path):
    out = subprocess.run(['pdfinfo', path], capture_output=True, check=True).stdout.decode()
    return int(re.search(r'Pages:\s+(\d+)', out).group(1))


# ================================================================ main
if len(sys.argv) != 16:
    print('usage: python3 -I facts3r_sutner_gate.py TABLE.json RING_OUT.txt SUTNER.pdf G.pdf GUWZ.pdf '
          'SVW.pdf CA86.pdf AVG.pdf SNBER.pdf SHG.pdf VT.pdf RCB.pdf VK_arXiv_v1.pdf AVDG.pdf VK_PRX.pdf')
    sys.exit(2)
print('facts3r_sutner_gate.py   python %s   NMAX = %d  CMAX = %d  BF_MAX = %d'
      % (sys.version.split()[0], NMAX, CMAX, BF_MAX))
print()

with open(sys.argv[1]) as fh:
    TAB = json.load(fh)
P_ST = {int(k): v['P'] for k, v in TAB.items()}
T_ST = {int(k): v['T'] for k, v in TAB.items()}
L_ST = {}
with open(sys.argv[2]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
NS = list(range(2, NMAX + 1))
CS = list(range(3, CMAX + 1))

print('N0  stored tables, and the identity Mat^n = [[pi_{n+1}, pi_n], [pi_n, pi_{n-1}]] on explicit matrices')
check('N0a stored tables cover N = 2..128 (P and T) and C = 3..130 (L)',
      (sorted(P_ST) == NS, sorted(T_ST) == NS, all(c in L_ST for c in CS)), (True, True, True))


def mat_mul(X, Y, n):              # X, Y: lists of row integers, n columns
    cols = [0] * n
    for i, row in enumerate(Y):
        for j in range(n):
            if (row >> j) & 1:
                cols[j] |= 1 << i
    return [sum((bin(row & cols[j]).count('1') & 1) << j for j in range(n)) for row in X]


def explicit_orders(nmax):
    bad, bad_inv, orders = 0, 0, {}
    for N in range(2, nmax + 1):
        Sp = [((1 << j) | ((1 << (j - 1)) if j > 0 else 0) | ((1 << (j + 1)) if j < N - 1 else 0))
              for j in range(N)]
        ident = [1 << j for j in range(N)]
        zero = [0] * N
        Mat = [Sp[i] | (1 << (N + i)) for i in range(N)] + [1 << i for i in range(N)]
        I2 = [1 << j for j in range(2 * N)]
        pim, pin, pip = None, zero, ident          # pi_{n-1}, pi_n, pi_{n+1} at S+ (n = 0: pi_{-1} = pi_1)
        pim = ident
        Mn = I2
        order = None
        for n in range(0, 3 * P_ST[N] + 2):
            blocks = [pip[i] | (pin[i] << N) for i in range(N)] + [pin[i] | (pim[i] << N) for i in range(N)]
            if blocks != Mn:
                bad += 1
            corr = mat_mul(pin, Sp, N)                 # pi_n(S+) S+
            inv = [Mn[i] ^ corr[i] for i in range(N)] + [Mn[N + i] ^ (corr[i] << N) for i in range(N)]
            if mat_mul(Mn, inv, 2 * N) != I2:          # Mat^(-n) = Mat^n + pi_n(S+) S+ on both blocks
                bad_inv += 1
            if n >= 1 and order is None and Mn == I2:
                order = n
            Mn = mat_mul(Mn, Mat, 2 * N)
            nxt = [a ^ b for a, b in zip(mat_mul(Sp, pip, N), pin)]
            pim, pin, pip = pin, pip, nxt
        orders[N] = order
    return bad, bad_inv, orders


bad, bad_inv, orders = explicit_orders(12)
check('N0b the identity for N = 2..12 and every n from 0 to 3 P(N) + 1 (number of violations)', bad, 0)
check('N0c the order of the explicit matrix Mat for N = 2..12 equals the stored P(N)',
      [orders[N] for N in range(2, 13)], [P_ST[N] for N in range(2, 13)])
check('N0d the identity Mat^(-n) = Mat^n + pi_n(S+) S+ (on both blocks), same range (number of violations)',
      bad_inv, 0)
print()

# ---------------------------------------------------------------- N1 paths
print('N1  paths P_N, N = 2..128, rule sigma+')
rings, mu_ok, krylov_ok = {}, 0, 0
for N in NS:
    mu = shift1(pi_poly(N + 1))                    # candidate: pi_{N+1}(x + 1)
    e1, v = 1, 0
    for i in range(pdeg(mu), -1, -1):              # mu(S+) e_1 by Horner, on vectors
        v = path_apply(v, N, True) ^ (e1 if (mu >> i) & 1 else 0)
    mu_ok += (v == 0 and pdeg(mu) == N)
    w, tri = e1, True
    for k in range(N):                             # (S+)^k e_1 has its highest site at k + 1
        tri = tri and (w.bit_length() == k + 1)
        w = path_apply(w, N, True)
    krylov_ok += tri
    rings[N] = PolyRing(mu)
check('N1a pi_{N+1}(1 + x) annihilates e_1 under S+, has degree N, and e_1 is cyclic (number of N)',
      (mu_ok, krylov_ok), (len(NS), len(NS)))
per_ok = [N for N in NS if is_order(rings[N], P_ST[N])]
check('N1b [P1] the order of Mat in F_2[S+], that is per+(P_N), equals the stored P(N) (number of N)',
      len(per_ok), len(NS))
WP = {N: wper_from_per(rings[N], P_ST[N]) for N in NS}
check('N1c wper+(P_N): pi_w(S+) = 0 and pi_(w/r)(S+) != 0 for every prime r of w (number of N)',
      sum(is_wper(rings[N], WP[N]) for N in NS), len(NS))
bf = {}
for N in NS:
    if P_ST[N] <= BF_MAX:
        bf[N] = brute(lambda x, N=N: path_apply(x, N, True), 1, P_ST[N] + 2)
check('N1d brute force on vectors where P(N) <= BF_MAX: (wper+, per+) as found in N1b, N1c (sizes, agreeing)',
      (len(bf), sum(bf[N] == (WP[N], P_ST[N]) for N in bf)), (len(bf), len(bf)))
print('      sizes iterated: %d of %d; the largest period iterated: %d (N = %d)'
      % (len(bf), len(NS), max(P_ST[N] for N in bf), max(bf, key=lambda N: P_ST[N])))
rule_ok = [N for N in NS if (P_ST[N] == WP[N]) == ((N + 1) % 3 == 0) and P_ST[N] in (WP[N], 2 * WP[N])]
check('N1e [P3] per+ = wper+ if 3 | N + 1, per+ = 2 wper+ otherwise (number of N)', len(rule_ok), len(NS))
check('N1f [P4] the stored recurrence time T_rec(N) equals 2 wper+(P_N) (number of N)',
      sum(T_ST[N] == 2 * WP[N] for N in NS), len(NS))
check('N1g the nine published values 8, 12, 10, 48, 18, 24, 56, 60, 62 as 2 wper+(P_N), N = 2..10',
      [2 * WP[N] for N in range(2, 11)], [8, 12, 10, 48, 18, 24, 56, 60, 62])
ker_ok = 0
for N in NS:
    z = sum(1 << (j - 1) for j in range(1, N + 1) if j % 3 != 0)
    rows = [((1 << j) | ((1 << (j - 1)) if j > 0 else 0) | ((1 << (j + 1)) if j < N - 1 else 0))
            for j in range(N)]
    rank, basis = 0, {}
    for row in rows:
        while row:
            h = row.bit_length() - 1
            if h in basis:
                row ^= basis[h]
            else:
                basis[h] = row
                rank += 1
                break
    three = (N + 1) % 3 == 0
    ker_ok += (N - rank == (1 if three else 0)) and ((path_apply(z, N, True) == 0) == three)
check('N1h the kernel of S+ is spanned by the pattern on the sites not divisible by 3 if 3 | N + 1, '
      'and is zero otherwise (number of N)', ker_ok, len(NS))
print()

# ---------------------------------------------------------------- N2 the number D
print('N2  the number D of Theorem 5.2, for odd p from 1 to 129')
DVAL = {1: 1, 3: 1}
sq_ok, d_ok, d_bf, odd_ps = 0, 0, 0, list(range(5, 130, 2))
for p in odd_ps:
    pp = pi_poly(p)
    evens = all(((pp >> i) & 1) == 0 for i in range(1, pdeg(pp) + 1, 2))
    s = sum(((pp >> (2 * i)) & 1) << i for i in range(pdeg(pp) // 2 + 1))     # square root
    sqfree = pgcd(s, pderiv(s)) == 1
    sq_ok += evens and pmul(s, s) == pp and sqfree
    if p % 3 == 0:
        s, rem = pdivmod(s, 0b11)
        assert rem == 0 and pmod(s, 0b11) != 0
    else:
        assert pmod(s, 0b11) != 0
    assert s & 1                                    # x does not divide pi_p for odd p
    ring = PolyRing(shift1(s))
    cand = P_ST[p - 1] // 2 ** (1 + br(p % 3 == 0))
    d_ok += is_wper(ring, cand)
    DVAL[p] = cand
    if cand <= BF_MAX:
        a, b, n = 0, 1, 0
        while True:
            a, b = b, ring.mulS(b) ^ a
            n += 1
            if a == 0:
                break
        d_bf += (n == cand)
check('N2a pi_p is the square of a squarefree polynomial, for odd p = 5..129 (number of p)', sq_ok, len(odd_ps))
check('N2b [P8] D(p), the least n with rho\'(1 + x) | pi_n, equals P(p - 1) / 2^(1 + [3 | p]) (number of p)',
      d_ok, len(odd_ps))
check('N2c the same by iteration where the value is at most BF_MAX (number agreeing of number iterated)',
      d_bf, sum(DVAL[p] <= BF_MAX for p in odd_ps))
check('N2d D(5), D(7), D(9), D(11), D(13), D(15): the orders o(5), o(7), o(9), o(11), o(13), lcm(o(5), o(15))',
      [DVAL[p] for p in (5, 7, 9, 11, 13, 15)], [5, 9, 7, 31, 63, 85])
print()

# ---------------------------------------------------------------- N3 formula (6)
print('N3  formula (6) of Sutner as printed, against wper+(P_N)')
S6 = {N: sutner6(N, DVAL[split2(N + 1)[1]]) for N in NS}
diff6 = [N for N in NS if S6[N] != WP[N]]
check('N3a [P2] sizes N at which the printed formula (6) differs from wper+(P_N)',
      diff6, [3, 7, 15, 31, 63, 127])
check('N3b at these sizes (N + 1 a power of two) the printed value is twice wper+(P_N)',
      [S6[N] == 2 * WP[N] for N in diff6], [True] * len(diff6))
check('N3c with 3 . 2^(k-1) in the first case, as in the introduction of the paper, (6) holds at every N',
      sum((3 * 2 ** (split2(N + 1)[0] - 1) if split2(N + 1)[1] == 1 else S6[N]) == WP[N] for N in NS), len(NS))
check('N3d Corollary 5.3, per+(P_(2^k - 1)) = 3 . 2^k, against the stored P at N = 3, 7, 15, 31, 63, 127',
      [P_ST[2 ** k - 1] for k in range(2, 8)], [3 * 2 ** k for k in range(2, 8)])
check('N3e at N = 1 (not a size of the paper): per+ = wper+ = 3 by iteration',
      brute(lambda x: path_apply(x, 1, True), 1, 20), (3, 3))
print()

# ---------------------------------------------------------------- N4 cycles
print('N4  cycles C_m, m = 3..130, rule sigma+')
crings = {m: CycleRing(m, True) for m in CS}
check('N4a [P5] the order of the matrix M_C, that is per+(C_m), equals the stored L(m) (number of m)',
      sum(is_order(crings[m], L_ST[m]) for m in CS), len(CS))
WC = {m: wper_from_per(crings[m], L_ST[m]) for m in CS}
check('N4b wper+(C_m): pi_w(S+) = 0 and pi_(w/r)(S+) != 0 for every prime r of w (number of m)',
      sum(is_wper(crings[m], WC[m]) for m in CS), len(CS))
cbf = {}
for m in CS:
    if L_ST[m] <= BF_MAX:
        cbf[m] = brute(crings[m].mulS, 1, L_ST[m] + 2)
check('N4c brute force where L(m) <= BF_MAX: (wper+, per+) as found in N4a, N4b (sizes, agreeing)',
      (len(cbf), sum(cbf[m] == (WC[m], L_ST[m]) for m in cbf)), (len(cbf), len(cbf)))
S7 = {m: sutner7(m, DVAL[split2(m)[1]]) for m in CS}
diff7 = [m for m in CS if S7[m] != WC[m]]
check('N4d [P6] sizes m at which the printed formula (7) differs from wper+(C_m)',
      diff7, [4, 8, 16, 32, 64, 128])
check('N4e at these sizes (m a power of two) the printed value is twice wper+(C_m)',
      [S7[m] == 2 * WC[m] for m in diff7], [True] * len(diff7))
check('N4f wper+(C_m) at m = 4, 8, 16, 32, 64, 128 is 3 . 2^(k-2), and per+ is 3 m / 2',
      [(WC[2 ** k], L_ST[2 ** k]) for k in range(2, 8)], [(3 * 2 ** (k - 2), 3 * 2 ** (k - 1)) for k in range(2, 8)])
rule7 = [m for m in CS if (L_ST[m] == 2 * WC[m]) == (m % 6 in (2, 4)) and L_ST[m] in (WC[m], 2 * WC[m])]
check('N4g [P7] per+(C_m) = 2 wper+(C_m) exactly when m is 2 or 4 modulo 6 (number of m)', len(rule7), len(CS))
print()

# ---------------------------------------------------------------- N5 rule sigma
print('N5  rule sigma (no field): paths and cycles')
sig_path = 0
for N in NS:
    mu = pi_poly(N + 1)
    v = 0
    for i in range(pdeg(mu), -1, -1):
        v = path_apply(v, N, False) ^ (1 if (mu >> i) & 1 else 0)
    sig_path += (v == 0 and is_order(PolyRing(mu), 2 * (N + 1)))
check('N5a the order of [[A, 1], [1, 0]] on the path is 2 (N + 1), N = 2..128 (number of N)', sig_path, len(NS))
check('N5b [P9] the order of [[u + 1/u, 1], [1, 0]] on the cycle is m for m even and 2 m for m odd (number of m)',
      sum(is_order(CycleRing(m, False), m if m % 2 == 0 else 2 * m) for m in CS), len(CS))
print()

# ================================================================ Q quotes
sut, gue, guwz, svw = (pdf_text(sys.argv[i]) for i in (3, 4, 5, 6))
ca86_path = sys.argv[7]
others = {'AVG': 8, 'SNBER': 9, 'SHG': 10, 'VT': 11, 'RCB': 12, 'VK_arXiv_v1': 13, 'AVDG': 14, 'VK_PRX': 15}

print('Q1  K. Sutner, Theor. Comput. Sci. 230 (2000) 49-73')
check('Q1a journal line, title and author at the head of the paper',
      [w in sut[:260] for w in ('Theoretical Computer Science 230 (2000) 49-73',
                                'sigma-Automata and Chebyshev-polynomials', 'Klaus Sutner')], [True] * 3)
check('Q1b the recurrence of the polynomials pi_n',
      count(sut, 'pin+2 = x . pin+1 + pin with initial conditions pi0 = 0, pi1 = 1.'), 1)
check('Q1c per+ as the maximal period, and as the period of the sequence pi_i(S+)',
      (count(sut, 'Denote the maximal period of the sigma+ -automaton G by per+ (H).'),
       count(sut, 'Note that per+ (H) is the least n'),
       count(sut, 'such that pii(S+ m ) = pii+n(S+ m ) for all i')), (1, 1, 1))
check('Q1d the weak period, and its form for a path',
      (count(sut, 'This suggests to de ne the weak period of H under sigma+ , in symbols wper+ (H), to be the least p'),
       count(sut, 'Speci cally, if H is a path, we have wper+ (Pm) = min(n | pi+ m+1 divides pin):')), (1, 1))
check('Q1e Proposition 5.2: per+ is wper+ or twice wper+',
      count(sut, 'per+ (H) = wper+ (H) or per+ (H) = 2 wper+ (H).'), 1)
check('Q1f Theorem 5.2: the setting, the number D, and the two cases of formula (6) as in the text layer',
      (count(sut, 'Theorem 5.2. Let m + 1 = 2k p where p is odd and set D := lcm (dep+'),
       count(sut, 'Here we assume D = 1 if no such factor exists. Then wper+ (Pm) ='),
       count(sut, '2k . 3 if p = 1, 2k+2[3|m+1] lcm(D; 3[2|m+1] ) otherwise. (6)')), (1, 1, 1))
check('Q1g Theorem 5.2: the relation of period and weak period on paths',
      count(sut, 'Moreover, per+ (Pm) = wper+ (Pm) i 3 | m+1, and per+ (Pm) = 2wper+ (Pm) otherwise.'), 1)
check('Q1h Corollary 5.3 and the credit for the weak period',
      (count(sut, 'per+ (2k - 1) = 3 . 2k .'),
       count(sut, 'The analogue of the following corollary for weak periods was conjectured in [15] and rst proved in [2].')),
      (1, 1))
check('Q1i the introduction: the weak period at 2^k - 1 is 3 . 2^(k-1), the period 3 . 2^k',
      count(sut, 'Barua and Ramakrishnan verify a conjecture from [15] which states that wper + (P2k -1) = 3 . 2k-1 '
                 'for all k. We will show that per+ (P2k -1) = 3 .2k .'), 1)
check('Q1j rule sigma on a path: the period is 2m + 2',
      count(sut, 'Computing the period of a sigma-automaton with H = Pm is easy: it is always equal to 2m + 2.'), 1)
check('Q1k the kernel of S+ named in the proof of Theorem 5.2',
      count(sut, 'Now the kernel of S+ m is Z := 1+2+4+5+. . .+(m-1)+m'), 1)
check('Q1l Section 6: announced as brief; rule sigma on C_m; formula (7) as in the text layer; the relation on cycles',
      (count(sut, 'In this section we will brie y show how to adapt our results'),
       count(sut, 'The weak period as well as the full period of rule sigma on Cm is m for m even, and 2m for m odd.'),
       count(sut, 'Using the same notation as in Theorem 5.2, we have for m = 2k p, p odd, wper+ (Cm) ='),
       count(sut, '2[3|m] lcm(3; D) if k=0, 2k-1+2[3|m] lcm(3; D) otherwise. (7)'),
       count(sut, 'Also, for cylinders the periods are determined thus: per+ (Cm) = 2wper+ (Cm) i m'),
       count(sut, '2; 4 (mod 6), and per+ (Cm) = wper+ (Cm) otherwise.')), (1, 1, 1, 1, 1, 1))
check('Q1m open problem 7.2: no algorithm for the depth beyond brute force; the periods per+ named',
      (count(sut, 'is whether there is an algorithm to compute the depth of an irreducible polynomial'),
       count(sut, 'other than the obvious brute-force approach'),
       count(sut, 'An obviously related problem is the computation of periods per+')), (1, 1, 1))
check('Q1n the two references named: Barua and Ramakrishnan (1996), Sutner (1988)',
      (count(sut, '[2] R. Barua, S. Ramakrishnan, sigma-game, sigma+-game, and two-dimensional cellular automata, '
                  'Theoret. Comput. Sci. 154(2) (1996) 349-366.'),
       count(sut, '[15] K. Sutner, On sigma-automata, Complex Systems 2(1) (1988) 1-28.')), (1, 1))
check('Q1p the minimal polynomial of the path, and the doubling rules of Proposition 2.1 for the binary case',
      (count(sut, 'Moreover, it can be seen that pim+1 is the minimal polynomial of the linear map sigma(Pm).'),
       count(sut, 'so that the last two equations can also be written as pi2k n = x2k -1 pi2k n ; '
                  'pi2n+1 = pi2 n+1 + pi2 n')), (1, 1))
check('Q1q the rule: an additive binary automaton on a graph; sigma sums over the neighbours, sigma+ over the '
      'closed neighbourhood',
      (count(sut, 'A sigma-automaton is an additive, binary cellular automaton on a graph.'),
       count(sut, 'X (u) mod 2:'), count(sut, 'closed neighborhood N+ (v) = N(v)')), (1, 1, 1))
check('Q1r the depth dep+ is introduced as the analogue of the depth, through divisibility of the polynomials pi+',
      (count(sut, 'ne the following analogue to the depth function dep+'),
       count(sut, 'divides pi+ i );')), (1, 1))
low = sut.lower()
check('Q1o words that do not occur in the paper: clifford, pauli, quantum, unitary, stabilizer, ising',
      [low.count(w) for w in ('clifford', 'pauli', 'quantum', 'unitary', 'stabilizer', 'ising')], [0] * 6)
print()

print('Q2  J. Guetschow, arXiv:1001.1062v1')
check('Q2a arXiv stamp, title, and the DOI of the journal version',
      [w in gue for w in ('arXiv:1001.1062v1 [quant-ph] 7 Jan 2010',
                          'Entanglement Generation of Clifford Quantum Cellular Automata',
                          'The original publication is available at www.springerlink.com (DOI: 10.1007/s00340- 009-3840-1).')],
      [True] * 3)
check('Q2b Eq. (9): the fractal automaton, its matrix as in the text layer, and its trace',
      count(gue, 'The following CQCA exhibits fractal behavior: tF = u-1 + 1 + u 1 1 0 ! . (9) '
                 'Its trace is tr tF = u-1 + 1 + u.'), 1)
check('Q2c the three classes by the trace',
      (count(gue, 'If the trace is a constant tr t = c, c ∈ Z2, the automaton is periodic.'),
       count(gue, 'the CQCA has gliders that move n steps on the lattice every time step. All other cases show '
                  'fractal behavior [2].')), (1, 1))
check('Q2d finite chains: no general theory for the ends; the glider automaton mirrors',
      (count(gue, 'There is no general theory yet of how to adapt the CQCAs at the ends of the spin chain.'),
       count(gue, 'we see that on a finite chain the glider CQCA mirrors the position of single-site Pauli matrices')),
      (1, 1))
check('Q2e the conclusion: periodic boundary conditions done in its Ref. [1]; other boundaries open',
      count(gue, 'This was already done for periodic boundary conditions [1], but the case of non-periodic '
                 'boundaries is still an open question.'), 1)
stems = [gue[max(0, m.start() - 6):m.end() + 14] for m in re.finditer(r'[Pp]eriod', gue)]   # 6: room for "time "
check('Q2g the word stem "period" occurs 11 times: 8 on periodic automata, "time periods", and twice on periodic '
      'boundaries in the conclusion (no period on a ring)',
      (len(stems), sum('periodic bo' in s for s in stems), sum('time periods' in s for s in stems)), (11, 2, 1))
check('Q2f its Ref. [1] is Schlingemann, Vogts, Werner',
      count(gue, '[1] Dirk M. Schlingemann, Holger Vogts, and Reinhard F. Werner. On the structure of clifford '
                 'quantum celluar automata. Journal of Mathematical Physics, 49, 2008'), 1)
print()

print('Q3  J. Guetschow, S. Uphoff, R. F. Werner, Z. Zimboras, arXiv:0906.3195v2')
check('Q3a arXiv stamp and title',
      [w in guwz[:200] for w in ('arXiv:0906.3195v2 [quant-ph] 1 Feb 2010',
                                 'Time Asymptotics and Entanglement Generation of Clifford Quantum Cellular Automata')],
      [True] * 2)
check('Q3b Theorem II.5: the automata as 2 x 2 matrices of Laurent polynomials',
      count(guwz, 'Theorem II.5. Every CQCA T is represented up to a phase by a unique 2 x 2-matrix t with entries from P.'), 1)
check('Q3c Proposition II.13: constant trace c gives the period c + 2',
      count(guwz, 'Proposition II.13. A CSCA t is periodic with period c + 2 if tr t = c for c ∈ Z2.'), 1)
check('Q3d the fractal automata are left to a later publication; Eq. (17) is the matrix of the fractal example',
      (count(guwz, 'We will cover this type of CSCAs in detail in a future publication [15].'),
       count(guwz, 'The evolution of the automaton f = u-1 + 1 + u 1 1 0 ! (17) is shown in Figure 2.')), (1, 1))
check('Q3e the phrases "periodic boundary" and "torus" do not occur; the word "finite" (not "infinite") occurs '
      'next to "chain" only in the passage on the Jordan-Wigner transformation',
      (len(re.findall(r'periodic boundar', guwz)), len(re.findall(r'\btorus\b', guwz)),
       [m.start() for m in re.finditer(r'\bfinite (?:spin-|spin |fermion )?chain', guwz)]
       == [m.start() for m in re.finditer(r'\bfinite (?:spin-|spin |fermion )?chain',
                                          guwz[:guwz.find('This method has been extensively')])]
       and 'The Jordan-Wigner transformation is a way to map a finite spin-chain algebra' in guwz),
      (0, 0, True))
print()

print('Q4  D.-M. Schlingemann, H. Vogts, R. F. Werner, arXiv:0804.4447v1')
check('Q4a arXiv stamp and title',
      [w in svw[:200] for w in ('arXiv:0804.4447v1 [quant-ph] 28 Apr 2008',
                                'On the structure of Clifford quantum cellular automata')], [True] * 2)
check('Q4b Section 4 treats periodic boundary conditions on tori',
      count(svw, '4 Periodic boundary conditions In this chapter we are looking for translationally invariant '
                 'Clifford operations with periodic boundary conditions on an s-dimensional lattice.'), 1)
n_per = len(re.findall(r'[Pp]eriod', svw))
n_pbc = len(re.findall(r'[Pp]eriodic boundary', svw))
check('Q4c every occurrence of the word stem "period" is in "periodic boundary" (stem, phrase)',
      (n_per > 0, n_per == n_pbc), (True, True))
print('      occurrences: %d' % n_per)
print()

print('Q5  the booklet of Cellular Automata \'86 (MIT, 16-18 June 1986), page 27')
p27 = pdf_text(ca86_path, 27, 27)
check('Q5a the booklet: 84 pages; the head names the conference',
      (pages(ca86_path), count(pdf_text(ca86_path, 1, 3), 'MIT, 16-18 June 1986') >= 1), (84, True))
check('Q5b page 27: the two titles and the authors',
      count(p27, 'Bound of Short Cycles of Border Decisive Automata and Exact Results for Automata with Additive '
                 'Rules Puhua Guan and Yu He'), 1)
check('Q5c page 27: the sentences on additive rules, the last being on cycle lengths',
      (count(p27, 'A cellular automata rule is additive if the rule is linear in each variable.'),
       count(p27, 'The state transition diagrams consist entirely of identical trees rooted on cycles.'),
       count(p27, 'Conditions on the rules which make them reversible are obtained.'),
       p27.rstrip().endswith('General formulae for cycle lengths and multiplicities are given.')), (1, 1, 1, True))
print()

print('Q6  the word "Sutner" in the PDFs of the other papers held')
cnt = {}
for name, idx in others.items():
    cnt[name] = pdf_text(sys.argv[idx]).count('Sutner')
check('Q6a occurrences in AVG, SNBER, SHG, RCB, VK (arXiv v1), AVDG, VK (Phys. Rev. X), and in the three of Q2 to Q4',
      [cnt[k] for k in ('AVG', 'SNBER', 'SHG', 'RCB', 'VK_arXiv_v1', 'AVDG', 'VK_PRX')]
      + [t.count('Sutner') for t in (gue, guwz, svw)], [0] * 10)
check('Q6b it occurs in Vadali and Turner (at least once)', cnt['VT'] >= 1, True)
check('Q6c the journal data of the three papers of Q2 to Q4, as printed in the reference list of VK (Phys. Rev. X)',
      (count(pdf_text(sys.argv[15]), '[59] D.-M. Schlingemann, H. Vogts, and R. F. Werner, On the Structure of Clifford '
                                     'Quantum Cellular Automata, J. Math. Phys. (N.Y.) 49, 112104 (2008).'),
       count(pdf_text(sys.argv[15]), 'Entanglement Generation of Clifford Quantum Cellular Automata, Appl. Phys. B 98, 623 (2010).'),
       count(pdf_text(sys.argv[15]), 'Time Asymptotics and Entanglement Generation of Clifford Quantum Cellular Automata, '
                                     'J. Math. Phys. (N.Y.) 51, 015203 (2010).')), (1, 1, 1))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
