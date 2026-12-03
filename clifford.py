#!/usr/bin/env python3
"""
clifford.py  -  shared exact tools for the survey gates (2026-11-24).

Pauli operators on n sites are stored as triples (x, z, k):
    P = i^k * prod_j X_j^{x_j} Z_j^{z_j}        (x, z Python ints used as bit sets, k mod 4)
so that X = (1,0,0), Z = (0,1,0), Y = i X Z = (1,1,1) on one site.
Site j is bit j of the integers. All arithmetic is exact (integers only).

A Clifford map C (conjugation A -> U A U^dagger) is stored by the images of the
generators: C.imgX[j] = U X_j U^dagger, C.imgZ[j] = U Z_j U^dagger.
"""

from __future__ import annotations


def pmul(p, q):
    """Product p*q of two Paulis with exact phase."""
    x1, z1, k1 = p
    x2, z2, k2 = q
    return (x1 ^ x2, z1 ^ z2, (k1 + k2 + 2 * ((z1 & x2).bit_count() & 1)) % 4)


def commute(p, q):
    """True if the two Paulis commute."""
    x1, z1, _ = p
    x2, z2, _ = q
    return (((x1 & z2).bit_count() + (z1 & x2).bit_count()) & 1) == 0


class Clifford:
    __slots__ = ("n", "imgX", "imgZ")

    def __init__(self, n, imgX=None, imgZ=None):
        self.n = n
        self.imgX = imgX if imgX is not None else [(1 << j, 0, 0) for j in range(n)]
        self.imgZ = imgZ if imgZ is not None else [(0, 1 << j, 0) for j in range(n)]

    def apply(self, p):
        """Image of the Pauli p under the map."""
        x, z, k = p
        r = (0, 0, k)
        j = 0
        m = x | z
        while m >> j:
            if (x >> j) & 1:
                r = pmul(r, self.imgX[j])
            if (z >> j) & 1:
                r = pmul(r, self.imgZ[j])
            j += 1
        return r

    def after(self, first):
        """Return the map  self o first  (first is applied first)."""
        return Clifford(
            self.n,
            [self.apply(p) for p in first.imgX],
            [self.apply(p) for p in first.imgZ],
        )

    def power(self, e):
        result = Clifford(self.n)
        base = self
        while e:
            if e & 1:
                result = base.after(result)
            e >>= 1
            if e:
                base = base.after(base)
        return result

    def is_identity_bits(self):
        return all(self.imgX[j][:2] == (1 << j, 0) for j in range(self.n)) and all(
            self.imgZ[j][:2] == (0, 1 << j) for j in range(self.n)
        )

    def is_identity(self):
        return all(self.imgX[j] == (1 << j, 0, 0) for j in range(self.n)) and all(
            self.imgZ[j] == (0, 1 << j, 0) for j in range(self.n)
        )

    def check_symplectic(self):
        """Images must be Hermitian (k parity matches x.z overlap) and preserve commutation."""
        n = self.n
        gens = self.imgX + self.imgZ
        for (x, z, k) in gens:
            # Hermitian iff k = popcount(x&z) mod 2
            if (k - (x & z).bit_count()) % 2 != 0:
                return False
        for a in range(2 * n):
            for b in range(a + 1, 2 * n):
                should_commute = not (b == a + n)
                if commute(gens[a], gens[b]) != should_commute:
                    return False
        return True


# ---------- elementary conjugations (each is checked against dense matrices in facts1) ----------

def conj_exp_Z(n, j):
    """Conjugation by exp(-i pi/4 Z_j):  X_j -> Y_j = i X_j Z_j,  Z_j -> Z_j."""
    c = Clifford(n)
    c.imgX[j] = (1 << j, 1 << j, 1)
    return c


def conj_exp_ZZ(n, a, b):
    """Conjugation by exp(-i pi/4 Z_a Z_b):  X_a -> i X_a Z_a Z_b,  X_b -> i X_b Z_a Z_b."""
    c = Clifford(n)
    zz = (1 << a) | (1 << b)
    c.imgX[a] = (1 << a, zz, 1)
    c.imgX[b] = (1 << b, zz, 1)
    return c


def conj_exp_Y(n, j):
    """Conjugation by exp(-i pi/4 Y_j):  Z_j -> X_j,  X_j -> -Z_j."""
    c = Clifford(n)
    c.imgX[j] = (0, 1 << j, 2)
    c.imgZ[j] = (1 << j, 0, 0)
    return c


def conj_H(n, j):
    """Conjugation by the Hadamard gate on site j:  X <-> Z."""
    c = Clifford(n)
    c.imgX[j] = (0, 1 << j, 0)
    c.imgZ[j] = (1 << j, 0, 0)
    return c


def conj_S(n, j):
    """Conjugation by S = diag(1, i):  X -> Y = i X Z,  Z -> Z."""
    return conj_exp_Z(n, j)


def conj_CZ(n, a, b):
    """Conjugation by CZ on sites a, b:  X_a -> X_a Z_b,  X_b -> Z_a X_b."""
    c = Clifford(n)
    c.imgX[a] = (1 << a, 1 << b, 0)
    c.imgX[b] = (1 << b, 1 << a, 0)
    return c


def conj_pauli(n, q):
    """Conjugation by the Pauli q: generators pick up signs."""
    c = Clifford(n)
    for j in range(n):
        if not commute(q, (1 << j, 0, 0)):
            c.imgX[j] = (1 << j, 0, 2)
        if not commute(q, (0, 1 << j, 0)):
            c.imgZ[j] = (0, 1 << j, 2)
    return c


def compose_all(maps):
    """maps[0] is applied first, maps[-1] last."""
    out = maps[0]
    for m in maps[1:]:
        out = m.after(out)
    return out


# ---------- integer factorisation (exact; Miller-Rabin is deterministic below 3.3e24, else 24 bases) ----------

def is_probable_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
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


def _pollard_brent(n, seed):
    from math import gcd
    if n % 2 == 0:
        return 2
    y, c, m = seed, seed + 1, 256
    g, r, q = 1, 1, 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r *= 2
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
    return g


def factorint(n):
    """Return {prime: exponent}. Trial division to 10^5, then Pollard-Brent."""
    f = {}
    for p in range(2, 100000):
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            f[m] = f.get(m, 0) + 1
            continue
        seed = 2
        while True:
            d = _pollard_brent(m, seed)
            if d != m:
                break
            seed += 1
        stack.append(d)
        stack.append(m // d)
    return f


def cyclotomic_values_at_2(n, _cache={}):
    """Phi_d(2) for all d | n, by Phi_n(2) = (2^n - 1) / prod_{d|n, d<n} Phi_d(2)."""
    def phi2(m):
        if m not in _cache:
            v = (1 << m) - 1
            for d in range(1, m):
                if m % d == 0:
                    v //= phi2(d)
            _cache[m] = v
        return _cache[m]
    return {d: phi2(d) for d in range(1, n + 1) if n % d == 0}


def factor_2pow_minus_1(n):
    """Exact factorisation of 2^n - 1 through its cyclotomic parts."""
    f = {}
    for d, v in cyclotomic_values_at_2(n).items():
        for p, e in factorint(v).items():
            f[p] = f.get(p, 0) + e
    chk = 1
    for p, e in f.items():
        chk *= p ** e
    assert chk == (1 << n) - 1
    return f


def mult_order(a, m):
    """Multiplicative order of a modulo m (gcd(a, m) = 1), m >= 1."""
    if m == 1:
        return 1
    k, x = 1, a % m
    while x != 1:
        x = x * a % m
        k += 1
    return k
