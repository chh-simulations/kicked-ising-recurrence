#!/usr/bin/env python3
# facts3s_partners_gate.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The numbers o(d) of the paper against the "partnership graph" of M. Zaidenberg, arXiv:0706.2228v2
# (Section 1.5, following D. Zagier), the fractal automaton of H. Poulsen Nautrup and H. J. Briegel,
# arXiv:2312.13185v2, and the statements quoted from seven further sources.
#
#   N1  for odd d: the polynomial G_d whose roots are the lambda with
#       lambda + 1/lambda = 1 + eta + 1/eta, eta a root of unity of exact order d; its order o(d);
#       the orders of its roots (the "partners" of d) with their multiplicities
#   N2  the suborder of 2 on partners (Zaidenberg, Proposition 1.15)
#   N3  the level sets V_1 to V_8 and the labels of the edges, against the text layer of his Figure 1
#   N4  the matrix of the fractal example of Poulsen Nautrup and Briegel (their Eq. (3))
#   Q   quoted statements as needles: Q1 Zaidenberg; Q2 Sutner, Complex Systems 13 (2001) 245;
#       Q3 Barua and Ramakrishnan, Theor. Comput. Sci. 154 (1996) 349; Q4 Poulsen Nautrup and
#       Briegel; Q5 Bojic, arXiv:2611.33216v1; Q6 Kantic et al., arXiv:2604.01548v1; Q7 Boyles,
#       arXiv:2201.03452v5
#
# Definitions.  pi_0 = 0, pi_1 = 1, pi_{n+1} = x pi_n + pi_{n-1} over F_2; for odd k, pi_k is the
# square of theta_k, whose roots are the eta + 1/eta with eta^k = 1, eta != 1.  The roots with eta of
# exact order d are those of E_d = prod_{k | d} theta_k^{mu(d/k)} (E_1 = x, for eta = 1), and
# G_d(l) = l^deg(E_d) E_d(l + 1 + 1/l).  A pair (m, n) of odd numbers is a pair of partners
# (Zaidenberg, Definition 1.14) if xi + 1/xi = 1 + eta + 1/eta has a solution with xi of exact order
# m and eta of exact order n; the label of the edge is half the number of solutions, which for
# d >= 5 is the number of roots of G_d of exact order m.
#
# Usage:  python3 -I facts3s_partners_gate.py TABLE.json RING_OUT.txt ZAID.pdf SUTNER2001.pdf BR.pdf
#                 PNB.pdf BOJIC.pdf KANTIC.pdf BOYLES.pdf
# Standard library only; needs pdftotext (poppler).  The PDFs are data: they are read through
# pdftotext, nothing in them is executed, and the script is kept outside their folder.
#
# The predictions P1 to P5 were written on the board (BOARD_T3_paper.md, Entry 5, section 5) at
# 19:41 on 1 December 2026, before this script existed.

import functools
import itertools
import json
import math
import random
import re
import subprocess
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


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
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def factorint(n):
    out = {}
    stack = [n]
    while stack:
        k = stack.pop()
        if k == 1:
            continue
        for p in (2, 3, 5, 7, 11, 13):
            while k % p == 0:
                out[p] = out.get(p, 0) + 1
                k //= p
        if k == 1:
            continue
        if is_prime(k):
            out[k] = out.get(k, 0) + 1
        else:
            d = rho(k)
            stack += [d, k // d]
    return out


def divisors(n):
    ds = [1]
    for p, e in factorint(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def mobius(n):
    f = factorint(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def phi(n):
    r = n
    for p in factorint(n):
        r = r // p * (p - 1)
    return r


def lcm(a, b):
    return a * b // math.gcd(a, b)


def lcm_all(xs):
    return functools.reduce(lcm, xs, 1)


def suborder(n):                   # least j >= 1 with 2^j = +1 or -1 modulo n
    if n == 1:
        return 1
    j, x = 1, 2 % n
    while x not in (1, n - 1):
        x = 2 * x % n
        j += 1
    return j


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


PI = [0, 1]


def pi_poly(n):
    while len(PI) <= n:
        PI.append((PI[-1] << 1) ^ PI[-2])
    return PI[n]


def theta(k):                      # the square root of pi_k, k odd
    pp = pi_poly(k)
    s = sum(((pp >> (2 * i)) & 1) << i for i in range(pdeg(pp) // 2 + 1))
    assert pmul(s, s) == pp
    return s


def exact_factor(d):               # E_d
    if d == 1:
        return 0b10
    num, den = 1, 1
    for k in divisors(d):
        mu = mobius(d // k)
        if mu == 1:
            num = pmul(num, theta(k))
        elif mu == -1:
            den = pmul(den, theta(k))
    q, r = pdivmod(num, den)
    assert r == 0
    return q


def G_poly(d):                     # l^m E_d(l + 1 + 1/l), m = deg E_d
    E = exact_factor(d)
    m = pdeg(E)
    out, power = 0, 1              # power = (l^2 + l + 1)^i
    for i in range(m + 1):
        if (E >> i) & 1:
            out ^= power << (m - i)
        power = pmul(power, 0b111)
    return out


def lpow(n, g):                    # l^n modulo g
    r = pmod(1, g)
    for bit in bin(n)[2:]:
        r = pmod(pmul(r, r), g)
        if bit == '1':
            r = pmod(r << 1, g)
    return r


def order_of_l(g, multiple):       # the order of l modulo g, given a multiple of it
    if lpow(multiple, g) != pmod(1, g):
        return None
    n = multiple
    for p in factorint(multiple):
        while n % p == 0 and lpow(n // p, g) == pmod(1, g):
            n //= p
    return n


def roots_dividing(g, n):          # number of roots of the squarefree g whose order divides n
    x = lpow(n, g) ^ 1
    return pdeg(g) if x == 0 else pdeg(pgcd(g, x))


def exact_counts(g, N):            # {n : number of roots of exact order n}, n | N; Moebius inversion
    f = factorint(N)
    ds = divisors(N)
    below = {n: roots_dividing(g, n) for n in ds}
    out = {}
    for n in ds:
        ps = [p for p in f if n % p == 0]
        c = 0
        for k in range(len(ps) + 1):
            for sub in itertools.combinations(ps, k):
                c += (-1) ** k * below[n // math.prod(sub)]
        if c:
            out[n] = c
    return out


# ---------------------------------------------------------------- the ring F_2[u]/(u^C - 1)
def cmul(a, b, C):
    mask = (1 << C) - 1
    r, i = 0, 0
    while b:
        if b & 1:
            r ^= ((a << i) | (a >> (C - i))) & mask if i else a
        b >>= 1
        i += 1
    return r


def m2mul(X, Y, C):
    return [[cmul(X[i][0], Y[0][j], C) ^ cmul(X[i][1], Y[1][j], C) for j in range(2)] for i in range(2)]


def m2pow(X, n, C):
    R = [[1, 0], [0, 1]]
    for bit in bin(n)[2:]:
        R = m2mul(R, R, C)
        if bit == '1':
            R = m2mul(R, X, C)
    return R


# ---------------------------------------------------------------- PDF text
TABLE = [(0x2019, "'"), (0x2018, "'"), (0x201C, '"'), (0x201D, '"'), (0x2013, '-'), (0x2014, '-'),
         (0x2212, '-'), (0xFB01, 'fi'), (0xFB02, 'fl'), (0xFB00, 'ff'), (0xFB03, 'ffi'),
         (0x00D7, 'x'), (0x00B7, '.')]


def pdf_text(path):
    raw = subprocess.run(['pdftotext', '-raw', path, '-'], capture_output=True, check=True).stdout
    t = raw.decode('utf-8', 'replace')
    for cp, rep in TABLE:
        t = t.replace(chr(cp), rep)
    t = re.sub(r'-\n(?=[a-z])', '', t)
    return re.sub(r'\s+', ' ', t)


def count(text, needle):
    return text.count(re.sub(r'\s+', ' ', needle))


# ================================================================ main
if len(sys.argv) != 10:
    print('usage: python3 -I facts3s_partners_gate.py TABLE.json RING_OUT.txt ZAID.pdf SUTNER2001.pdf BR.pdf '
          'PNB.pdf BOJIC.pdf KANTIC.pdf BOYLES.pdf')
    sys.exit(2)
print('facts3s_partners_gate.py   python %s' % sys.version.split()[0])
print()
with open(sys.argv[1]) as fh:
    P_ST = {int(k): v['P'] for k, v in json.load(fh).items()}
L_ST = {}
with open(sys.argv[2]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
zai, sut2, br, pnb, boj, kan, boy = (pdf_text(sys.argv[i]) for i in range(3, 10))


def D_stored(p):                   # the number D(p) of facts3r, from the stored order of the chain
    return 1 if p in (1, 3) else P_ST[p - 1] // 2 ** (1 + (1 if p % 3 == 0 else 0))


# ---------------------------------------------------------------- N1
print('N1  the polynomials G_d, the orders o(d) and the partners, odd d from 5 to 129')
ODD = list(range(5, 130, 2))
G, O, PART = {}, {}, {}
shape_ok = 0
for d in ODD:
    g = G_poly(d)
    G[d] = g
    shape_ok += (pdeg(g) == phi(d) and pgcd(g, pderiv(g)) == 1 and (g & 1) == 1)
check('N1a G_d has degree phi(d), is squarefree and has no root 0 (number of d)', shape_ok, len(ODD))
for d in ODD:
    O[d] = order_of_l(G[d], D_stored(d))
check('N1b l^D(d) = 1 modulo G_d, D(d) from the stored table, so that the order o(d) divides D(d) (number of d)',
      sum(O[d] is not None for d in ODD), len(ODD))
check('N1c [P1] for odd p = 5..129 the least common multiple of o(d) over the divisors d > 3 of p is D(p) (number of p)',
      sum(lcm_all([O[d] for d in divisors(p) if d > 3]) == D_stored(p) for p in ODD), len(ODD))
check('N1d o(d) for d = 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33 (the values printed by facts3b)',
      [O[d] for d in range(5, 34, 2)],
      [5, 9, 7, 31, 63, 17, 255, 513, 65, 2047, 1025, 511, 3277, 341, 33])
sum_ok, lcm_ok = 0, 0
for d in ODD:
    PART[d] = exact_counts(G[d], O[d])
    sum_ok += (sum(PART[d].values()) == phi(d))
    lcm_ok += (lcm_all(PART[d]) == O[d])
check('N1e the roots of G_d by their exact orders: the multiplicities add up to phi(d), and the least common '
      'multiple of the orders is o(d) (number of d)', (sum_ok, lcm_ok), (len(ODD), len(ODD)))
print('      partners of 5, 7, 9, 15, 17, 31, 33: %s'
      % ', '.join('%d: %s' % (d, sorted(PART[d].items())) for d in (5, 7, 9, 15, 17, 31, 33)))
print('      largest number of partners of one d: %d (d = %d); largest o(d): %d (d = %d)'
      % (max(len(PART[d]) for d in ODD), max(ODD, key=lambda d: len(PART[d])),
         max(O.values()), max(ODD, key=lambda d: O[d])))
print()

# ---------------------------------------------------------------- N2
print('N2  the suborder of 2 on partners')
bad = [(d, n) for d in ODD for n in PART[d] if suborder(n) != suborder(d)]
check('N2a [P2] every partner n of d has the suborder of d, for odd d = 5..129 (pairs with another suborder)', bad, [])
check('N2b hence every partner divides 2^(2r) - 1, r the suborder of d (pairs that do not)',
      [(d, n) for d in ODD for n in PART[d] if (2 ** (2 * suborder(d)) - 1) % n], [])
check('N2c Remark 1 of the paper: o(d) divides 2^(2r) - 1 (number of d)',
      sum((2 ** (2 * suborder(d)) - 1) % O[d] == 0 for d in ODD), len(ODD))
print('      note: P2 was written for odd d up to 257; the stored table ends at 129, so the test covers 5..129 here '
      'and the vertices 255 and 257 in N3')
print()

# ---------------------------------------------------------------- N3
print('N3  the level sets V_1 to V_8 and the labels, against the text layer of Figure 1 of Zaidenberg')
fig = zai[zai.find('(V1)'):zai.find('Figure 1.')]
check('N3a the text layer of Figure 1 is found between "(V1)" and "Figure 1."',
      (zai.count('(V1)'), zai.count('Figure 1.') >= 1, len(fig) > 100), (1, True, True))
FIGV, FIGL = {}, {}
for r in range(1, 9):
    seg = fig[fig.find('(V%d)' % r) + 4:]
    nxt = seg.find('(V')
    toks = (seg if nxt < 0 else seg[:nxt]).split()
    vs, ls, i = [], [], 0
    while i < len(toks):
        if toks[i].endswith(('89:;', '@ABC', 'HIJK')) and i + 1 < len(toks) and toks[i + 1].isdigit():
            vs.append(int(toks[i + 1]))
            i += 2
            continue
        if toks[i].isdigit():
            ls.append(int(toks[i]))
        i += 1
    FIGV[r], FIGL[r] = sorted(vs), sorted(ls)
VR = {r: [n for n in divisors(2 ** (2 * r) - 1) if suborder(n) == r] for r in range(1, 9)}
check('N3b [P3] the odd n with suborder r, r = 1..8, are the vertices of V_r in the text layer of the figure',
      [VR[r] for r in range(1, 9)], [FIGV[r] for r in range(1, 9)])
check('N3c these sets, as predicted on the board',
      [VR[r] for r in range(1, 9)],
      [[1, 3], [5], [7, 9], [15, 17], [11, 31, 33], [13, 21, 63, 65], [43, 127, 129], [51, 85, 255, 257]])
LAB, EDGE, sym_bad, phi_bad, out_bad = {}, {}, [], [], []
for r in range(2, 9):
    full = 2 ** (2 * r) - 1
    cnt = {}
    for d in VR[r]:
        g = G_poly(d)
        assert order_of_l(g, full) is not None
        cnt[d] = exact_counts(g, full)
        if sum(cnt[d].values()) != phi(d):
            phi_bad.append(d)
        out_bad += [(d, n) for n in cnt[d] if n not in VR[r]]
    labels = []
    for d in VR[r]:
        for n, c in cnt[d].items():
            if n in cnt and cnt[n].get(d) != c:
                sym_bad.append((d, n))
            if n >= d:
                labels.append(c)
                EDGE[(d, n)] = c
    LAB[r] = sorted(labels)
check('N3d [P3] the labels of the computed edges of V_2 to V_8 (loops once) are the labels in the text layer',
      [LAB[r] for r in range(2, 9)], [FIGL[r] for r in range(2, 9)])
check('N3e [P4] at every vertex n of V_2 to V_8 the labels add up to phi(n); the labels are symmetric; no partner '
      'lies outside the level set (exceptions)', (phi_bad, sym_bad, out_bad), ([], [], []))
IMAGE = {(5, 5): 4, (7, 9): 6, (15, 17): 8, (17, 17): 8, (11, 31): 10, (31, 31): 20, (33, 33): 20,
         (13, 63): 12, (63, 63): 12, (63, 65): 12, (65, 65): 24, (21, 65): 12,
         (127, 127): 56, (127, 129): 42, (43, 127): 28, (129, 129): 28, (43, 129): 14,
         (255, 255): 48, (255, 257): 64, (257, 257): 144, (85, 255): 16, (85, 257): 32, (51, 257): 16, (51, 85): 16}
check('N3g the computed edges with their labels are the 24 edges of V_2 to V_8 as read on the page image of Figure 1 '
      '(page 9 of the PDF; the image, not the text layer, shows which vertices an edge joins)', EDGE, IMAGE)
check('N3f the vertices 1 and 3: G_1 = l^2 + l + 1 with two roots of order 3, and G_3 = (l + 1)^2',
      (G_poly(1), G_poly(3)), (0b111, 0b101))
print('      labels of V_7 and V_8: %s  %s' % (LAB[7], LAB[8]))
print()

# ---------------------------------------------------------------- N4
print('N4  the fractal example of Poulsen Nautrup and Briegel: X_i -> X_(i-1) Z_i X_(i+1), Z_i -> X_(i-1) Y_i X_(i+1)')
conj_ok, ord_ok, CS = 0, 0, list(range(3, 131))
for C in CS:
    T = 1 | 2 | (1 << (C - 1))                       # 1 + u + 1/u
    MC = [[T, 1], [1, 0]]
    MP = [[T ^ 1, T], [1, 1]]                        # columns: the images of X (u + 1/u | 1) and of Z (1 + u + 1/u | 1)
    cc = [[1, 1], [0, 1]]
    conj_ok += (m2mul(MP, cc, C) == m2mul(cc, MC, C))
    L = L_ST[C]
    one = [[1, 0], [0, 1]]
    ord_ok += (m2pow(MP, L, C) == one and all(m2pow(MP, L // p, C) != one for p in factorint(L)))
check('N4a [P5] M\' c = c M_C with c = [[1, 1], [0, 1]], C = 3..130 (number of C)', conj_ok, len(CS))
check('N4b [P5] the order of M\' is the stored L(C), C = 3..130 (number of C)', ord_ok, len(CS))
check('N4c L(C) exceeds 12 C at 94 of the 128 sizes, and L(2^k) = 3 . 2^(k-1) for k = 2..7',
      (sum(L_ST[C] > 12 * C for C in CS), [L_ST[2 ** k] for k in range(2, 8)]), (94, [3 * 2 ** (k - 1) for k in range(2, 8)]))
print()

# ================================================================ Q
print('Q1  M. Zaidenberg, arXiv:0706.2228v2')
check('Q1a arXiv stamp, title and author',
      count(zai[:200], 'arXiv:0706.2228v2 [math.AG] 3 Dec 2007 PERIODIC HARMONIC FUNCTIONS ON LATTICES AND POINTS COUNT '
                       'IN POSITIVE CHARACTERISTIC MIKHAIL ZAIDENBERG'), 1)
check('Q1b Definition 1.14 (partners) and the graph, after a suggestion of D. Zagier',
      (count(zai, 'Definition 1.14. A pair (m, n) ∈ N2 is called a pair of partners if there exists a solution'),
       count(zai, 'Following a suggestion by Don Zagier, we can represent the above partnership relation on a '
                  '"partnership graph".'),
       count(zai, 'We label P by attributing to an edge [m, n] the number of solutions of (∗) divided by 2.')), (1, 1, 1))
check('Q1c the equation of partners',
      count(zai, 'a pair (m, n) of odd naturals is a pair of partners (that is, [m, n] is an edge of P) if and only if '
                 'ξ + ξ-1 = 1 + η + η-1 for some primitive roots ξ ∈ µm and η ∈ µn'), 1)
check('Q1d Proposition 1.15, credited to Zagier; the suborder is constant on components; the level sets divide 2^(2r) - 1',
      (count(zai, 'The following simple observation is also due to Don Zagier. Proposition 1.15. All connected '
                  'components of the partnership graph P are finite.'),
       count(zai, 'Hence the suborder function f0 is constant on each connected component of P.'),
       count(zai, 'a level set Vr is contained in the set of all divisors of 22r - 1.')), (1, 1, 1))
check('Q1e the figures were computed by Zagier; twelve level sets',
      (count(zai, 'they were computed by Don Zagier with PARI.'), count(zai, '(V12)')), (1, 1))
check('Q1f the curve',
      count(zai, 'The corresponding symbolic variety is the elliptic cubic curve Σa0 = {x + 1/x + y + 1/y = 1}'), 1)
check('Q1g what it says of Hunziker, Machiavelo and Park, and the two reference entries',
      (count(zai, 'The following results were elaborated in Hunziker-Machiavelo-Park [HMP]. We formulate them in terms '
                  'of existence of a nonzero harmonic function on a toric square board'),
       count(zai, '[HMP] M. Hunziker, A. Machiavelo, J. Park, Chebyshev polynomials over finite fields and '
                  'reversibility of σ-automata on square grids, Theoret. Comput. Sci. 320 (2004), 465-483.'),
       count(zai, '[BR] R. Barua, S. Ramakrishnan, σ-game, σ+ -game and two-dimensional additive cellular automata, '
                  'Theoret. Comput. Sci. 154 (1996), 349-366.')), (1, 1, 1))
check('Q1h words that do not occur: clifford, pauli, quantum, unitary',
      [zai.lower().count(w) for w in ('clifford', 'pauli', 'quantum', 'unitary')], [0] * 4)
print()

print('Q2  K. Sutner, Complex Systems 13 (2001) 245-270')
check('Q2a title, author, journal line',
      (count(sut2[:120], 'Decomposition of Additive Cellular Automata Klaus Sutner'),
       count(sut2, 'Complex Systems, 13 (2001) 245-270') >= 1), (1, True))
check('Q2b the subject: fixed and periodic boundary conditions; rules 150 and 90; four systems; the same polynomials',
      (count(sut2, 'Finite additive cellular automata with fixed and periodic boundary conditions are considered as '
                   'endomorphisms over pattern spaces.'),
       count(sut2, 'corresponding to rules 150 and 90, respectively.'),
       count(sut2, 'The common tool used to handle these four types of systems is a version of binary Fibonacci or '
                   'Chebyshev polynomials')), (1, 1, 1))
i2c = sut2.find('be the least power of 2 larger or equal to e and let')
check('Q2c the order on a generalised eigenspace: the least power of two not below the exponent, times the period '
      '(the sentence, and the two phrases that follow within 120 characters)',
      (count(sut2, 'be the least power of 2 larger or equal to e and let'),
       'Then the order of' in sut2[i2c:i2c + 120], 'where p is the period of' in sut2[i2c:i2c + 120]), (1, True, True))
check('Q2d Theorem 4: the nilpotency index and the order of the regular part',
      count(sut2, 'has nilpotency index a, and the order of the regular part is the least common multiple of the '
                  'periods of'), 1)
check('Q2e words that do not occur: clifford, pauli, quantum, unitary',
      [sut2.lower().count(w) for w in ('clifford', 'pauli', 'quantum', 'unitary')], [0] * 4)
print()

print('Q3  R. Barua, S. Ramakrishnan, Theor. Comput. Sci. 154 (1996) 349-366 (a scan; its text layer has reading errors)')
check('Q3a journal line and authors',
      (count(br[:200], 'Theoretical Computer Science 154 (1996) 349-366'), count(br[:300], 'Rana Barua'),
       count(br[:300], 'S. Ramakrishnan')), (1, 1, 1))
check('Q3b Corollary 4.7, as the text layer has it (the page image has "n >= m" and "kernel of sigma+ on P_{m,n}")',
      (count(br, 'Corollary 4.7. For every m of the'),
       count(br, 'm + (m + 1)/2 is the least positive integer n >m such that the dimension of the')), (1, 1))
check('Q3c words that do not occur: clifford, pauli, quantum, unitary',
      [br.lower().count(w) for w in ('clifford', 'pauli', 'quantum', 'unitary')], [0] * 4)
print()

print('Q4  H. Poulsen Nautrup, H. J. Briegel, arXiv:2312.13185v2')
check('Q4a title, authors, arXiv stamp',
      (count(pnb[:200], 'Measurement-based quantum computation from Clifford quantum cellular automata Hendrik Poulsen '
                        'Nautrup* and Hans J. Briegel'),
       count(pnb, 'arXiv:2312.13185v2 [quant-ph] 24 Dec 2024')), (1, 1))
check('Q4b Lemma 1 in full',
      count(pnb, 'Lemma 1. For any glider and periodic CQCA T defined on a ring of size N, there exists L = O(N) and '
                 'L = O(1), respectively, such that TL = id. For any fractal CQCA T defined on a ring of size N = 2k '
                 'with k ∈ N, there exists L = O(N) such that TL = id. That is, any CQCA has a period that scales at '
                 'most linear with the system size N.'), 1)
check('Q4c the fractal example, Eq. (3)',
      (count(pnb, 'c(Xi) = Xi-1ZiXi+1'), count(pnb, 'c(Zi) = Xi-1YiXi+1. (3)'),
       count(pnb, 'This CQCA is neither a glider nor a periodic CQCA and therefore, a so-called fractal CQCA.')), (2, 1, 1))
check('Q4d ring and boundaries; phases set aside',
      (count(pnb, 'we will assume that qubits are arranged on a ring, i.e., a chain with periodic boundary conditions, '
                  'but the results in this work extend to chains with boundaries too.'),
       count(pnb, 'ignore the phases'), count(pnb, 'up to potential phases')), (1, 1, 2))
check('Q4e the word "Sutner" does not occur', pnb.count('Sutner'), 0)
print()

print('Q5  A. Bojic, arXiv:2611.33216v1')
check('Q5a arXiv stamp; the subject is the first-order rule on a cycle; the order found',
      (count(boj, 'arXiv:2611.33216v1 [nlin.CG] 23 Nov 2026'),
       count(boj, 'We study the linear cellular automaton on the cyclic graph Cn over F2 defined by the local rule'),
       count(boj, 'We determine the exact local unipotent orders and obtain a closed-form global order r(A): '
                  'r(A) = 2m-1 for n = 2m with m ≥ 2')), (1, 1, 1))
check('Q5b words that do not occur: Sutner, second-order, Clifford, Pauli',
      [len(re.findall(w, boj, flags=re.I)) for w in ('sutner', 'second.order', 'clifford', 'pauli')], [0] * 4)
print()

print('Q6  J. Kantic, C. Qureshi, D. Panario, F. C. Legl, arXiv:2604.01548v1')
check('Q6a arXiv stamp, title, the subject',
      (count(kan, 'arXiv:2604.01548v1 [math.DS] 2 Apr 2026'),
       count(kan[:120], 'On the Dynamics of Linear Finite Dynamical Systems Over Galois Rings'),
       count(kan, 'In this paper, we extend the analysis of the dynamics of linear finite dynamical systems that act '
                  'over cyclic modules to Galois rings.')), (1, 1, 1))
check('Q6b words that do not occur: Sutner, Clifford, Pauli, Chebyshev',
      [len(re.findall(w, kan, flags=re.I)) for w in ('sutner', 'clifford', 'pauli', 'chebyshev')], [0] * 4)
print()

print('Q7  W. Boyles, arXiv:2201.03452v5')
check('Q7a arXiv stamp; the word "period" does not occur; the reference to Hunziker, Machiavelo and Park',
      (count(boy, 'arXiv:2201.03452v5 [math.CO] 4 Jul 2022'), len(re.findall('period', boy, flags=re.I)),
       count(boy, 'Chebyshev polynomials over finite fields and reversibility of σ-automata on square grids, '
                  'Theoretical Computer Science 320 (2004), no. 2, 465-483.')), (1, 0, 1))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
