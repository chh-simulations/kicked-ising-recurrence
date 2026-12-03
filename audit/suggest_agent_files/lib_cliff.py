"""
Small exact library for the review of "Exact recurrence of the Clifford kicked Ising chain and ring".

Pauli operators are triples (k, x, z) standing for  i^k * X^x * Z^z,
where x, z are Python ints used as bit vectors (bit j = site j, sites numbered from 0),
X^x = prod_j X_j^{x_j},  Z^z = prod_j Z_j^{z_j}.
Hermitian generators:  X = (0,1,0), Z = (0,0,1), Y = i X Z = (1,1,1).

A Clifford unitary (up to a global phase) is stored as the list of images of X_j and Z_j
under conjugation p -> U p U^{-1}, each a triple with exact phase.
"""
from math import gcd


def pc(a):
    return bin(a).count("1")


def pmul(p, q):
    """product p*q of two Paulis"""
    k1, x1, z1 = p
    k2, x2, z2 = q
    return ((k1 + k2 + 2 * pc(z1 & x2)) & 3, x1 ^ x2, z1 ^ z2)


def commute(p, q):
    return (pc(p[1] & q[2]) + pc(p[2] & q[1])) % 2 == 0


def conj_rot(P, Q):
    """exp(-i pi/4 P) Q exp(+i pi/4 P) for a Hermitian Pauli string P:
       Q if they commute, -i P Q otherwise."""
    if commute(P, Q):
        return Q
    k, x, z = pmul(P, Q)
    return ((k + 3) & 3, x, z)


class Tab:
    """Clifford tableau with exact signs: images of X_j and Z_j."""

    def __init__(self, n, X=None, Z=None):
        self.n = n
        self.X = X if X is not None else [(0, 1 << j, 0) for j in range(n)]
        self.Z = Z if Z is not None else [(0, 0, 1 << j) for j in range(n)]

    def copy(self):
        return Tab(self.n, list(self.X), list(self.Z))

    def apply_rot(self, P):
        """left-multiply the unitary by exp(-i pi/4 P)"""
        self.X = [conj_rot(P, q) for q in self.X]
        self.Z = [conj_rot(P, q) for q in self.Z]

    def apply_pauli(self, P):
        """left-multiply the unitary by the Pauli string P"""
        def f(q):
            return q if commute(P, q) else ((q[0] + 2) & 3, q[1], q[2])
        self.X = [f(q) for q in self.X]
        self.Z = [f(q) for q in self.Z]

    def image(self, p):
        """U p U^{-1}"""
        k, x, z = p
        r = (k & 3, 0, 0)
        j = 0
        xx = x
        while xx:
            if xx & 1:
                r = pmul(r, self.X[j])
            xx >>= 1
            j += 1
        j = 0
        zz = z
        while zz:
            if zz & 1:
                r = pmul(r, self.Z[j])
            zz >>= 1
            j += 1
        return r

    def compose(self, other):
        """return the tableau of self * other  (other acts first)"""
        return Tab(self.n, [self.image(q) for q in other.X], [self.image(q) for q in other.Z])

    def power(self, e):
        r = Tab(self.n)
        b = self.copy()
        while e:
            if e & 1:
                r = b.compose(r)
            e >>= 1
            if e:
                b = b.compose(b)
        return r

    def is_identity_up_to_signs(self):
        return all(self.X[j][1:] == (1 << j, 0) for j in range(self.n)) and \
               all(self.Z[j][1:] == (0, 1 << j) for j in range(self.n))

    def is_identity(self):
        return all(self.X[j] == (0, 1 << j, 0) for j in range(self.n)) and \
               all(self.Z[j] == (0, 0, 1 << j) for j in range(self.n))

    def residue(self):
        """if the matrix is the identity: return the vector (x,z) of the Pauli string R
           with U p U^{-1} = R p R^{-1} for all p."""
        assert self.is_identity_up_to_signs()
        rx = rz = 0
        for j in range(self.n):
            # X_j -> -X_j means R anticommutes with X_j : R has Z at j
            if self.X[j][0] == 2:
                rz |= 1 << j
            else:
                assert self.X[j][0] == 0
            if self.Z[j][0] == 2:
                rx |= 1 << j
            else:
                assert self.Z[j][0] == 0
        return rx, rz

    def matrix_cols(self):
        """columns of the 2n x 2n matrix over F2 as ints: bit layout  x | z<<n"""
        n = self.n
        cols = [q[1] | (q[2] << n) for q in self.X] + [q[1] | (q[2] << n) for q in self.Z]
        return cols


# ---------------------------------------------------------------------------
# models
# ---------------------------------------------------------------------------
def kicked_ising(n, edges, m, kick=True):
    """Tableau of U = exp(-i pi/4 sum_j Y_j) * exp(-i pi/4 [sum_edges Z_a Z_b + sum_j m_j Z_j]).
       m_j integers (longitudinal angle on site j is m_j*pi/4)."""
    t = Tab(n)
    for (a, b) in edges:
        t.apply_rot((0, 0, (1 << a) | (1 << b)))
    for j in range(n):
        for _ in range(m[j] % 8):
            t.apply_rot((0, 0, 1 << j))
    if kick:
        for j in range(n):
            t.apply_rot((1, 1 << j, 1 << j))
    return t


def chain_edges(n):
    return [(j, j + 1) for j in range(n - 1)]


def ring_edges(n):
    return [(j, (j + 1) % n) for j in range(n)]


def chain_paper(n):
    """the chain of the manuscript: J=g=h=b1=bN=pi/4"""
    m = [1] * n
    m[0] += 1
    m[n - 1] += 1
    return kicked_ising(n, chain_edges(n), m)


def ring_paper(n):
    return kicked_ising(n, ring_edges(n), [1] * n)


# ---------------------------------------------------------------------------
# F2 linear algebra with ints as bit vectors
# ---------------------------------------------------------------------------
def mat_mul_cols(A, B):
    """A, B lists of columns (ints). returns columns of A*B"""
    out = []
    for c in B:
        r = 0
        j = 0
        while c:
            if c & 1:
                r ^= A[j]
            c >>= 1
            j += 1
        out.append(r)
    return out


def mat_vec(A, v):
    r = 0
    j = 0
    while v:
        if v & 1:
            r ^= A[j]
        v >>= 1
        j += 1
    return r


def mat_identity(n):
    return [1 << j for j in range(n)]


def mat_pow_cols(A, e):
    n = len(A)
    r = mat_identity(n)
    b = list(A)
    while e:
        if e & 1:
            r = mat_mul_cols(b, r)
        e >>= 1
        if e:
            b = mat_mul_cols(b, b)
    return r


def rank_f2(vecs):
    basis = {}
    r = 0
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def nullspace_f2(cols, nrows):
    """nullspace of the matrix with the given columns (ints over nrows bits).
       returns list of ints over len(cols) bits"""
    ncols = len(cols)
    # row-reduce augmented columns: track combination
    basis = {}  # pivot bit -> (vec, comb)
    null = []
    for j, v in enumerate(cols):
        comb = 1 << j
        while v:
            h = v.bit_length() - 1
            if h in basis:
                bv, bc = basis[h]
                v ^= bv
                comb ^= bc
            else:
                basis[h] = (v, comb)
                break
        if v == 0:
            null.append(comb)
    return null


# ---------------------------------------------------------------------------
# F2[x] polynomials as ints
# ---------------------------------------------------------------------------
def pdeg(a):
    return a.bit_length() - 1


def pmulmod(a, b, m):
    r = 0
    dm = pdeg(m)
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> dm & 1:
            a ^= m
    return r


def pmulp(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def pdivmod(a, b):
    q = 0
    db = pdeg(b)
    while a and pdeg(a) >= db:
        s = pdeg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pmod(a, b):
    return pdivmod(a, b)[1]


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def ppowmod(a, e, m):
    r = 1
    a = pmod(a, m)
    while e:
        if e & 1:
            r = pmulmod(r, a, m)
        e >>= 1
        if e:
            a = pmulmod(a, a, m)
    return r


def pderiv(a):
    r = 0
    i = 1
    a >>= 1
    while a:
        if a & 1 and (i & 1):
            r |= 1 << (i - 1)
        a >>= 1
        i += 1
    return r


def pi_poly(n):
    """Sutner's pi_n over F2: pi_0=0, pi_1=1, pi_{n+1}=x pi_n + pi_{n-1}"""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (b << 1) ^ a
    return a


# ---------------------------------------------------------------------------
# integer factoring (Miller-Rabin + Pollard rho), enough for 2^n -+ 1 with n <= ~130
# ---------------------------------------------------------------------------
def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    import random
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        f = lambda v: (v * v + c) % n
        x0 = random.randrange(2, n)
        x = y = x0
        d = 1
        q = 1
        cnt = 0
        while d == 1:
            x = f(x)
            y = f(f(y))
            q = q * abs(x - y) % n
            cnt += 1
            if cnt % 128 == 0:
                d = gcd(q, n)
                q = 1
        if d == n:
            # the batch hid the factor: redo this walk with a gcd at every step
            x = y = x0
            d = 1
            while d == 1:
                x = f(x)
                y = f(f(y))
                d = gcd(abs(x - y), n)
        if d != n and d != 1:
            return d


_SMALL_PRIMES = [p for p in range(2, 5000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def factorint(n):
    f = {}
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p

    def rec(m):
        if m == 1:
            return
        if is_prime(m):
            f[m] = f.get(m, 0) + 1
            return
        d = _rho(m)
        rec(d)
        rec(m // d)
    rec(n)
    return f


def factor_2n_minus_1(n, _cache={}):
    """factor 2^n-1 using the algebraic factors 2^d-1, d|n"""
    if n in _cache:
        return _cache[n]
    N = (1 << n) - 1
    f = {}
    rem = N
    for d in range(1, n):
        if n % d == 0:
            for p in factor_2n_minus_1(d):
                while rem % p == 0:
                    rem //= p
                    f[p] = f.get(p, 0) + 1
    for p, e in factorint(rem).items():
        f[p] = f.get(p, 0) + e
    _cache[n] = f
    return f


def lcm(a, b):
    return a // gcd(a, b) * b


def mult_order(a, n):
    """multiplicative order of a mod n (gcd(a,n)=1), brute force for small n"""
    k, x = 1, a % n
    while x != 1:
        x = x * a % n
        k += 1
    return k


def suborder(d):
    """least k>=1 with 2^k = +-1 mod d"""
    k, x = 1, 2 % d
    while x != 1 and x != d - 1:
        x = x * 2 % d
        k += 1
    return k


def poly_order(f):
    """least n>=1 with f | x^n - 1, f in F2[x], f(0)=1. Uses squarefree-style reduction:
       n = 2^t * rho. Computed by: rho from distinct-degree structure, t by trial."""
    assert f & 1
    # multiplicities: find t with x^(2^t * odd) = 1.  First get the radical-order rho:
    # x^(2^deg ... ) : use the fact that x^(2^t * rho) = 1 mod f where rho = order mod rad(f).
    g = pgcd(f, pderiv(f))
    # radical
    rad = f
    while True:
        g = pgcd(rad, pderiv(rad))
        if g == 1:
            break
        # rad may contain squares; pull out
        q, _ = pdivmod(rad, g)
        # q is the product of distinct irreducibles with odd multiplicity; g may hide factors with even mult.
        # handle perfect squares in g
        h = g
        while True:
            gg = pgcd(h, q)
            if gg == 1:
                break
            h, _ = pdivmod(h, gg)
        # h is now a square (all exponents even) possibly 1: take square root and multiply in
        if h != 1:
            s = 0
            i = 0
            hh = h
            while hh:
                if hh & 1:
                    s |= 1 << (i // 2)
                hh >>= 2
                i += 2
            rad = pmulp(q, s)
        else:
            rad = q
    # order modulo the squarefree rad: distinct degree factorisation
    rho = 1
    rem = rad
    d = 0
    xp = 2  # x
    while pdeg(rem) > 0:
        d += 1
        xp = pmulmod(xp, xp, rad) if pdeg(rad) > 1 else pmod(pmulp(xp, xp), rad)
        g = pgcd(rem, xp ^ 2)
        if g != 1:
            # all irreducible factors of g have degree d: order divides 2^d - 1
            cand = (1 << d) - 1
            for p in factor_2n_minus_1(d):
                while cand % p == 0 and ppowmod(2, cand // p, g) == 1:
                    cand //= p
            rho = lcm(rho, cand)
            rem, _ = pdivmod(rem, g)
    t = 0
    n = rho
    while ppowmod(2, n, f) != 1:
        n *= 2
        t += 1
    return n
