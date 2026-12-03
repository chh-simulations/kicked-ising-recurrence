"""Auditor's own library: Pauli tableaux with exact phases, F2 matrices, rings F2[u]/(u^C-1),
polynomials over F2 (as int bitmasks), factorisation of integers. Written independently of suite/."""
import math, random
import numpy as np

# ---------------- Paulis: (x, z, k) means i^k X^x Z^z ----------------
def pc(a):
    return bin(a).count("1")

def pmul(p, q):
    x1, z1, k1 = p; x2, z2, k2 = q
    return (x1 ^ x2, z1 ^ z2, (k1 + k2 + 2 * pc(z1 & x2)) % 4)

def anti(p, q):
    return (pc(p[0] & q[1]) + pc(p[1] & q[0])) & 1

def Xs(j): return (1 << j, 0, 0)
def Zs(j): return (0, 1 << j, 0)
def Ys(j): return (1 << j, 1 << j, 1)
ID = (0, 0, 0)

def rot(P, m, Q):
    """exp(-i m pi/4 P) Q exp(+i m pi/4 P)."""
    if not anti(P, Q):
        return Q
    m %= 4
    R = Q
    miP = (P[0], P[1], (P[2] + 3) % 4)  # -i P
    for _ in range(m):
        R = pmul(miP, R)
    return R

class Tab:
    """Conjugation map p -> U p U^-1 on n qubits, given by images of X_j, Z_j."""
    def __init__(self, n, ix=None, iz=None):
        self.n = n
        self.ix = ix if ix is not None else [Xs(j) for j in range(n)]
        self.iz = iz if iz is not None else [Zs(j) for j in range(n)]

    def apply(self, p):
        x, z, k = p
        r = (0, 0, k)
        j = 0
        while x:
            if x & 1: r = pmul(r, self.ix[j])
            x >>= 1; j += 1
        j = 0
        while z:
            if z & 1: r = pmul(r, self.iz[j])
            z >>= 1; j += 1
        return r

    def after(self, other):
        """self o other : first other then self."""
        return Tab(self.n, [self.apply(p) for p in other.ix], [self.apply(p) for p in other.iz])

    def is_identity(self):
        return all(self.ix[j] == Xs(j) for j in range(self.n)) and all(self.iz[j] == Zs(j) for j in range(self.n))

    def is_pauli_conj(self):
        """matrix part identity (images equal generators up to sign)"""
        return all(self.ix[j][:2] == Xs(j)[:2] for j in range(self.n)) and all(self.iz[j][:2] == Zs(j)[:2] for j in range(self.n))

    def residue(self):
        """if matrix part is identity, return the Pauli string R (vector) with U p U^-1 = R p R^-1 (up to phase)."""
        assert self.is_pauli_conj()
        # sign of X_j image (+/-1): -1 iff R anticommutes with X_j iff R has z_j=1
        rx = 0; rz = 0
        for j in range(self.n):
            if self.ix[j][2] == 2: rz |= 1 << j
            elif self.ix[j][2] != 0: raise ValueError
            if self.iz[j][2] == 2: rx |= 1 << j
            elif self.iz[j][2] != 0: raise ValueError
        return rx, rz

    def power(self, e):
        res = Tab(self.n); b = self
        while e:
            if e & 1: res = b.after(res)
            e >>= 1
            if e: b = b.after(b)
        return res

def gate_layer(n, terms):
    """Tableau of prod exp(-i m pi/4 P) for commuting terms [(P, m)]."""
    def f(Q):
        for P, m in terms:
            Q = rot(P, m, Q)
        return Q
    return Tab(n, [f(Xs(j)) for j in range(n)], [f(Zs(j)) for j in range(n)])

def chain_tab(N, J=1, g=1, h=1, b1=1, bN=1, gsites=None):
    """U_F = U_h exp(-iH); angles in units of pi/4. gsites: optional list of per-site g."""
    terms = []
    for j in range(N - 1):
        terms.append(((0, (1 << j) | (1 << (j + 1)), 0), J))
    for j in range(N):
        gj = g if gsites is None else gsites[j]
        m = gj + (b1 if j == 0 else 0) + (bN if j == N - 1 else 0)
        terms.append(((0, 1 << j, 0), m))
    E = gate_layer(N, terms)
    Uh = gate_layer(N, [((1 << j, 1 << j, 1), h) for j in range(N)])  # Y_j = i X Z
    return Uh.after(E)

def ring_tab(C, J=1, g=1, h=1, gsites=None):
    terms = []
    for j in range(C):
        terms.append(((0, (1 << j) | (1 << ((j + 1) % C)), 0), J))
    for j in range(C):
        gj = g if gsites is None else gsites[j]
        terms.append(((0, 1 << j, 0), gj))
    E = gate_layer(C, terms)
    Uh = gate_layer(C, [((1 << j, 1 << j, 1), h) for j in range(C)])
    return Uh.after(E)

# ---------------- F2 matrices via numpy ----------------
def matmul2(A, B):
    return (A.astype(np.int64) @ B.astype(np.int64)) & 1

def matpow2(A, e):
    n = A.shape[0]
    R = np.eye(n, dtype=np.int64); B = A.copy()
    while e:
        if e & 1: R = matmul2(R, B)
        e >>= 1
        if e: B = matmul2(B, B)
    return R

def tab_matrix(T):
    """2n x 2n matrix with v(UpU^-1) = M v(p), v = (x|z)."""
    n = T.n
    M = np.zeros((2 * n, 2 * n), dtype=np.int64)
    for j in range(n):
        for col, p in ((j, T.ix[j]), (n + j, T.iz[j])):
            x, z, _ = p
            for i in range(n):
                M[i, col] = (x >> i) & 1
                M[n + i, col] = (z >> i) & 1
    return M

# ---------------- ring R_C elements as C-bit ints ----------------
def rmul(a, b, C):
    r = 0; mask = (1 << C) - 1
    i = 0
    while b:
        if b & 1:
            r ^= ((a << i) | (a >> (C - i))) & mask
        b >>= 1; i += 1
    return r

def m2mul(A, B, C):
    (a, b), (c, d) = A; (e, f), (g, h) = B
    return ((rmul(a, e, C) ^ rmul(b, g, C), rmul(a, f, C) ^ rmul(b, h, C)),
            (rmul(c, e, C) ^ rmul(d, g, C), rmul(c, f, C) ^ rmul(d, h, C)))

def m2pow(A, e, C):
    R = ((1, 0), (0, 1)); B = A
    while e:
        if e & 1: R = m2mul(R, B, C)
        e >>= 1
        if e: B = m2mul(B, B, C)
    return R

# ---------------- polynomials over F2 as ints ----------------
def pdeg(a): return a.bit_length() - 1
def pmulp(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def pmod(a, m):
    dm = pdeg(m)
    while a and pdeg(a) >= dm:
        a ^= m << (pdeg(a) - dm)
    return a
def pdivmod(a, m):
    q = 0; dm = pdeg(m)
    while a and pdeg(a) >= dm:
        s = pdeg(a) - dm; q |= 1 << s; a ^= m << s
    return q, a
def pgcd(a, b):
    while b: a, b = b, pmod(a, b)
    return a
def pmulmod(a, b, m): return pmod(pmulp(a, b), m)
def ppowmod(a, e, m):
    r = 1; a = pmod(a, m)
    while e:
        if e & 1: r = pmulmod(r, a, m)
        e >>= 1
        if e: a = pmulmod(a, a, m)
    return r
def pderiv(a):
    r = 0; i = 1
    while (a >> i):
        if (a >> i) & 1 and i % 2 == 1: r |= 1 << (i - 1)
        i += 1
    return r
def ddf_degrees(f):
    """distinct-degree factorisation of squarefree f with f(0)!=0: return list of (degree, product)."""
    out = []; i = 1; h = 2  # x
    while pdeg(f) >= 2 * i:
        h = pmulmod(h, h, f)
        g = pgcd(f, h ^ 2)
        if pdeg(g) > 0:
            out.append((i, g)); f, _r = pdivmod(f, g); assert _r == 0
            h = pmod(h, f)
        i += 1
    if pdeg(f) > 0: out.append((pdeg(f), f))
    return out

# ---------------- integer factorisation ----------------
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    while True:
        y, c, m = random.randrange(1, n), random.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n; q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n; g = math.gcd(abs(x - ys), n)
        if g != n: return g

def factor(n, out=None):
    if out is None: out = {}
    if n == 1: return out
    for p in range(2, 1000):
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
    if n == 1: return out
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if is_prime(m): out[m] = out.get(m, 0) + 1; continue
        d = rho(m); stack += [d, m // d]
    return out

def primes_of(n): return sorted(factor(n).keys())

def poly_order(f):
    """least n with f | x^n - 1, for squarefree f with f(0)=1 (bitmask poly)."""
    assert f & 1 and pdeg(pgcd(f, pderiv(f))) == 0
    E = 1
    for dg, _ in ddf_degrees(f):
        E = E * (2 ** dg - 1) // math.gcd(E, 2 ** dg - 1)
    assert ppowmod(2, E, f) == 1
    n = E
    for p in primes_of(E):
        while n % p == 0 and ppowmod(2, n // p, f) == 1: n //= p
    return n

def mobius(n):
    f = factor(n); 
    if any(e > 1 for e in f.values()): return 0
    return -1 if len(f) % 2 else 1

def cyclo2(e):
    num = 1; den = 1
    for d in range(1, e + 1):
        if e % d == 0:
            mu = mobius(e // d)
            if mu == 1: num *= (2 ** d - 1)
            elif mu == -1: den *= (2 ** d - 1)
    return num // den

_mers = {}
def primes_mersenne(m):
    if m not in _mers:
        s = set()
        for e in range(1, m + 1):
            if m % e == 0:
                s |= set(factor(cyclo2(e)).keys())
        _mers[m] = s
    return _mers[m]

def poly_order(f):
    assert f & 1 and pdeg(pgcd(f, pderiv(f))) == 0
    E = 1; ps = set()
    for dg, _ in ddf_degrees(f):
        E = E * (2 ** dg - 1) // math.gcd(E, 2 ** dg - 1); ps |= primes_mersenne(dg)
    assert ppowmod(2, E, f) == 1
    n = E
    for p in sorted(ps):
        while n % p == 0 and ppowmod(2, n // p, f) == 1: n //= p
    return n
