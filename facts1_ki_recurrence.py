#!/usr/bin/env python3
"""
facts1_ki_recurrence.py   (survey gate for topic T3; written 2026-11-24)

System, quoted from Anand, Valluri, Ghose, arXiv:2610.17137v1 (12 Oct 2026), Eqs. (21)-(23),
as read through an automated page reader on 2026-11-24 (to be re-read from the PDF):
    U_F = U_h exp(-i H_Ising),   U_h = exp(-i h sum_j sigma_y^(j)),
    H_Ising = J sum_{j=1}^{N-1} sz_j sz_{j+1} + g sum_j sz_j + b_1 sz_1 + b_N sz_N     (open chain)
Clifford point:  J = g = h = b_1 = b_N = pi/4.
T_rec(N) = smallest n >= 1 with U_F^n = e^{i phi} I.
Quoted values (their Fig. 2) for N = 2..10:  8, 12, 10, 48, 18, 24, 56, 60, 62.

Sections
  S1  reference implementation: dense matrices from the definition, N = 2..10.
  S2  fast implementation: exact Pauli tableau with phases;
      S2a elementary conjugations against dense matrices;
      S2b one-step map against dense U_F, every generator, N = 2..6;
      S2c T_rec from the tableau against S1, N = 2..10.
  S3  symplectic period P(N) (order of the F_2 matrix) and T_rec(N) for N = 2..NMAX,
      by exact linear algebra over F_2 and exact integer factorisation; two code paths.
  S4  comparison with the candidate closed form derived from the spectrum (see board entry).

Usage: python3 facts1_ki_recurrence.py [NMAX]      (default 64)
Output is printed and also written to facts1_out.txt.
"""

import sys
import time
import numpy as np
from math import gcd, pi

from clifford import (
    Clifford, pmul, compose_all, conj_exp_Z, conj_exp_ZZ, conj_exp_Y,
    factorint, factor_2pow_minus_1, mult_order,
)

QUOTED = {2: 8, 3: 12, 4: 10, 5: 48, 6: 18, 7: 24, 8: 56, 9: 60, 10: 62}
LINES = []
NPASS = NFAIL = 0


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected):
    global NPASS, NFAIL
    ok = (got == expected)
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    out(f"[{'PASS' if ok else 'FAIL'}] {label}: got {got}, expected {expected} (tol 0, exact)")
    return ok


# ------------------------------------------------------------------ S1 reference (dense)

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)


def kron_all(mats):
    m = np.array([[1.0 + 0j]])
    for a in mats:
        m = np.kron(m, a)
    return m


def dense_UF(N, J=pi / 4, g=pi / 4, h=pi / 4, b1=pi / 4, bN=pi / 4):
    """U_F from the definition. Site j = tensor factor j (site 0 leftmost)."""
    dim = 2 ** N
    # sigma_z eigenvalues of every basis state
    s = np.empty((dim, N))
    for j in range(N):
        s[:, j] = 1 - 2 * ((np.arange(dim) >> (N - 1 - j)) & 1)
    E = J * np.sum(s[:, :-1] * s[:, 1:], axis=1) + g * np.sum(s, axis=1) + b1 * s[:, 0] + bN * s[:, -1]
    U_ising = np.diag(np.exp(-1j * E))
    ry = np.cos(h) * I2 - 1j * np.sin(h) * SY
    U_h = kron_all([ry] * N)
    return U_h @ U_ising


def dense_trec(U, nmax=2000, tol=1e-8):
    dim = U.shape[0]
    V = U.copy()
    for n in range(1, nmax + 1):
        if abs(abs(np.trace(V)) - dim) < tol * dim:
            return n
        V = V @ U
    return None


def dense_pauli(N, p):
    x, z, k = p
    mats = []
    for j in range(N):
        m = I2
        if (x >> j) & 1:
            m = m @ SX
        if (z >> j) & 1:
            m = m @ SZ
        mats.append(m)
    return (1j ** k) * kron_all(mats)


# ------------------------------------------------------------------ S2 fast (tableau)

def tableau_step(N):
    """One Floquet step at the Clifford point as an exact Clifford map."""
    ising = []
    for j in range(N - 1):
        ising.append(conj_exp_ZZ(N, j, j + 1))          # J = pi/4
    for j in range(N):
        ising.append(conj_exp_Z(N, j))                  # g = pi/4
    ising.append(conj_exp_Z(N, 0))                      # b_1 = pi/4
    ising.append(conj_exp_Z(N, N - 1))                  # b_N = pi/4
    kick = [conj_exp_Y(N, j) for j in range(N)]         # h = pi/4
    return compose_all(ising + kick)                    # Ising acts first, then the kick


def tableau_trec_bruteforce(C, nmax=10 ** 6):
    D = C
    for n in range(1, nmax + 1):
        if D.is_identity():
            return n
        D = C.after(D)
    return None


def symplectic_matrix(C):
    """2N x 2N matrix over F_2; column g = (x bits | z bits) of the image of generator g."""
    N = C.n
    M = np.zeros((2 * N, 2 * N), dtype=np.uint8)
    for g, (x, z, _) in enumerate(C.imgX + C.imgZ):
        for j in range(N):
            M[j, g] = (x >> j) & 1
            M[N + j, g] = (z >> j) & 1
    return M


def matmul2(A, B):
    return (A.astype(np.int64) @ B.astype(np.int64) & 1).astype(np.uint8)


def matpow2(M, e):
    R = np.eye(M.shape[0], dtype=np.uint8)
    B = M.copy()
    while e:
        if e & 1:
            R = matmul2(R, B)
        e >>= 1
        if e:
            B = matmul2(B, B)
    return R


def is_eye(M):
    return np.array_equal(M, np.eye(M.shape[0], dtype=np.uint8))


def symplectic_order(M, N):
    """Exact order of M in GL(2N, F_2).
    Search heuristic for a multiple E of the order: E = (2^(2k) - 1) * 2^s with k = ord_q(2),
    q the odd part of N+1.  The heuristic is only a starting point: M^E = I is verified, and the
    order is then obtained by removing prime factors, which is rigorous once E is fully factored."""
    q = N + 1
    while q % 2 == 0:
        q //= 2
    k = mult_order(2, q)
    odd = (1 << (2 * k)) - 1
    E = None
    for s in range(0, 2 * N.bit_length() + 6):
        if is_eye(matpow2(M, odd << s)):
            E = odd << s
            break
    if E is None:
        return None, None
    fac = dict(factor_2pow_minus_1(2 * k))
    if s:
        fac[2] = fac.get(2, 0) + s
    order = E
    for p in sorted(fac):
        while order % p == 0 and is_eye(matpow2(M, order // p)):
            order //= p
    return order, fac


# ------------------------------------------------------------------ S4 candidate closed form

def gf2_poly_mulmod(a, b, mod, deg):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> deg) & 1:
            a ^= mod
    return r


def find_irreducible(deg):
    """Smallest irreducible polynomial of the given degree over F_2 (bit i = coefficient of t^i)."""
    def is_irred(f):
        # t^(2^deg) = t mod f and gcd conditions via repeated squaring (Rabin test)
        def powmod_t(e_log2):
            x = 2  # t
            for _ in range(e_log2):
                x = gf2_poly_mulmod(x, x, f, deg)
            return x
        if powmod_t(deg) != 2:
            return False
        d = deg
        primes = [p for p in range(2, deg + 1) if deg % p == 0 and all(p % r for r in range(2, p))]
        for p in primes:
            y = powmod_t(deg // p) ^ 2          # t^(2^(deg/p)) - t
            # gcd(y, f) must be 1
            a, b = f, y
            while b:
                # polynomial remainder a mod b
                db = b.bit_length() - 1
                while a.bit_length() - 1 >= db and a:
                    a ^= b << (a.bit_length() - 1 - db)
                a, b = b, a
            if a != 1:
                return False
        return True
    f = (1 << deg) | 1
    while not is_irred(f):
        f += 2
    return f


class GF2m:
    """Field F_{2^m} as F_2[t]/(f)."""
    def __init__(self, m):
        self.m = m
        self.f = find_irreducible(m) if m > 1 else 0b11
        self.size_minus_1 = (1 << m) - 1
        self._tr1 = None

    def trace(self, a):
        t, x = 0, a
        for _ in range(self.m):
            t ^= x
            x = self.mul(x, x)
        assert t in (0, 1)
        return t

    def trace_one_element(self):
        """A basis element t^i with trace 1 (one exists because the trace is linear and not zero)."""
        if self._tr1 is None:
            for i in range(self.m):
                if self.trace(1 << i) == 1:
                    self._tr1 = 1 << i
                    break
        return self._tr1

    def mul(self, a, b):
        return gf2_poly_mulmod(a, b, self.f, self.m)

    def pow(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            e >>= 1
            if e:
                a = self.mul(a, a)
        return r

    def inv(self, a):
        return self.pow(a, self.size_minus_1 - 1)

    def order(self, a, fac):
        o = self.size_minus_1
        for p in fac:
            while o % p == 0 and self.pow(a, o // p) == 1:
                o //= p
        return o

    def solve_quadratic(self, y):
        """A root lam of lam^2 + y lam + 1 = 0 in this field, or None."""
        if y == 0:
            return 1
        # substitute lam = y*w :  w^2 + w = 1/y^2 ; solvable iff Tr(1/y^2) = 0
        c = self.inv(self.mul(y, y))
        tr, x = 0, c
        for _ in range(self.m):
            tr ^= x
            x = self.mul(x, x)
        if tr != 0:
            return None
        if self.m % 2 == 1:
            w, x = 0, c
            for i in range(self.m):
                if i % 2 == 0:
                    w ^= x          # half-trace: sum of c^(4^i), i = 0..(m-1)/2
                x = self.mul(x, x)
        else:
            # find u with Tr(u) = 1, then w = sum_{i} (sum_{j<i} ... ) standard formula
            u = self.trace_one_element()
            # w = sum_{i=0}^{m-2} ( sum_{j=i+1}^{m-1} u^(2^j) ) c^(2^i)
            upows = [u]
            for _ in range(self.m - 1):
                upows.append(self.mul(upows[-1], upows[-1]))
            cpows = [c]
            for _ in range(self.m - 1):
                cpows.append(self.mul(cpows[-1], cpows[-1]))
            w = 0
            for i in range(self.m - 1):
                su = 0
                for j in range(i + 1, self.m):
                    su ^= upows[j]
                w ^= self.mul(su, cpows[i])
        assert self.mul(w, w) ^ w == c
        lam = self.mul(y, w)
        assert self.mul(lam, lam) ^ self.mul(y, lam) ^ 1 == 0
        return lam


def lam_order_for_divisor(d):
    """Order of lam in the algebraic closure of F_2, where lam + 1/lam = 1 + zeta + 1/zeta
    and zeta is a primitive d-th root of unity (d odd, d > 1).  All primitive d-th roots are
    examined; the set of orders is returned."""
    k = mult_order(2, d)
    F = GF2m(2 * k)                           # contains zeta (in F_{2^k}) and lam (degree <= 2 over it)
    fac = factor_2pow_minus_1(2 * k)
    # an element of order d: g^((2^(2k)-1)/d) for a g for which this has exact order d
    g = 2
    while True:
        zeta = F.pow(g, F.size_minus_1 // d)
        if zeta != 1 and all(F.pow(zeta, d // p) != 1 for p in factorint(d)):
            break
        g += 1
    orders = set()
    for j in range(1, d):
        if gcd(j, d) != 1:
            continue
        zj = F.pow(zeta, j)
        y = 1 ^ zj ^ F.inv(zj)
        lam = F.solve_quadratic(y)
        assert lam is not None
        orders.add(F.order(lam, fac))
    return orders


def lcm(a, b):
    return a * b // gcd(a, b)


def candidate_P(N):
    """Candidate closed form for the symplectic period (derivation in the board entry).
    N + 1 = 2^v q, q odd."""
    q, v = N + 1, 0
    while q % 2 == 0:
        q //= 2
        v += 1
    odd_part = 1
    block = 1                                   # largest Jordan block of M
    if v >= 1:                                  # eigenvalue a = 0 of the path graph: lam^2 + lam + 1 = 0
        odd_part = lcm(odd_part, 3)
        block = max(block, 2 ** v - 1)
    for d in range(3, q + 1, 2):
        if q % d:
            continue
        if d == 3:
            block = max(block, 2 ** (v + 2))    # lam = 1, double preimage
        else:
            for o in lam_order_for_divisor(d):
                odd_part = lcm(odd_part, o)
            block = max(block, 2 ** (v + 1))
    two = 1
    while two < block:
        two *= 2
    return odd_part * two


# ------------------------------------------------------------------ main

def main():
    global NFAIL
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    t0 = time.time()
    out("facts1_ki_recurrence.py   numpy " + np.__version__ + "   NMAX = " + str(NMAX))
    out()
    out("S1  reference (dense), T_rec for N = 2..10 against the values quoted from arXiv:2610.17137v1")
    ref = {}
    for N in range(2, 11):
        U = dense_UF(N)
        # unitarity of the reference
        assert np.allclose(U.conj().T @ U, np.eye(2 ** N), atol=1e-10)
        ref[N] = dense_trec(U)
        check(f"S1 dense T_rec(N={N})", ref[N], QUOTED[N])

    out()
    out("S2a elementary conjugations against dense matrices (2 sites)")
    expm_pauli = lambda P: (np.eye(P.shape[0]) - 1j * P) / np.sqrt(2)   # exp(-i pi/4 P) for P^2 = 1
    G_Z0 = expm_pauli(np.kron(SZ, I2))
    G_ZZ = expm_pauli(np.kron(SZ, SZ))
    G_Y0 = expm_pauli(np.kron(SY, I2))
    for name, G, C in (("exp(-i pi/4 Z_0)", G_Z0, conj_exp_Z(2, 0)),
                       ("exp(-i pi/4 Z_0 Z_1)", G_ZZ, conj_exp_ZZ(2, 0, 1)),
                       ("exp(-i pi/4 Y_0)", G_Y0, conj_exp_Y(2, 0))):
        ok = True
        for j in range(2):
            for gen, img in (((1 << j, 0, 0), C.imgX[j]), ((0, 1 << j, 0), C.imgZ[j])):
                lhs = G @ dense_pauli(2, gen) @ G.conj().T
                ok &= bool(np.allclose(lhs, dense_pauli(2, img), atol=1e-12))
        check(f"S2a conjugation by {name}, all 4 generators", ok, True)

    out()
    out("S2b one-step tableau against dense U_F, every generator, N = 2..6")
    for N in range(2, 7):
        U = dense_UF(N)
        C = tableau_step(N)
        ok = C.check_symplectic()
        for j in range(N):
            for gen, img in (((1 << j, 0, 0), C.imgX[j]), ((0, 1 << j, 0), C.imgZ[j])):
                lhs = U @ dense_pauli(N, gen) @ U.conj().T
                ok &= bool(np.allclose(lhs, dense_pauli(N, img), atol=1e-10))
        check(f"S2b tableau step equals dense conjugation, N={N}, {2*N} generators", ok, True)

    out()
    out("S2c T_rec from the tableau (brute force with phases) against S1")
    for N in range(2, 11):
        check(f"S2c tableau T_rec(N={N})", tableau_trec_bruteforce(tableau_step(N)), ref[N])

    out()
    out("S3  symplectic period P(N) and T_rec(N), exact, N = 2.." + str(NMAX))
    out("    columns: N, v = v_2(N+1), q = odd part of N+1, k = ord_q(2), P, T_rec, T_rec/P, factorisation of P")
    table = {}
    for N in range(2, NMAX + 1):
        C = tableau_step(N)
        M = symplectic_matrix(C)
        P, fac = symplectic_order(M, N)
        if P is None:
            out(f"    N={N}: heuristic exponent failed; skipped")
            continue
        # second code path: tableau power must be the identity on bits, and minimal
        CP = C.power(P)
        ok_bits = CP.is_identity_bits()
        ok_min = all(not C.power(P // p).is_identity_bits() for p in factorint(P))
        T = P if CP.is_identity() else 2 * P
        if T == 2 * P:
            assert C.power(2 * P).is_identity()
        q, v = N + 1, 0
        while q % 2 == 0:
            q //= 2
            v += 1
        k = mult_order(2, q)
        table[N] = (v, q, k, P, T)
        fstr = " * ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(factorint(P).items()))
        flag = "" if (ok_bits and ok_min) else "   <-- two code paths DISAGREE"
        out(f"    {N:4d} {v:2d} {q:4d} {k:3d}  P = {P}  T_rec = {T}  ratio {T // P}   [{fstr}]{flag}")
        if not (ok_bits and ok_min):
            NFAIL += 1
    for N in range(2, 11):
        if N in table:
            check(f"S3 exact T_rec(N={N}) against S1", table[N][4], ref[N])
    small = [N for N in table if table[N][3] <= 20000]
    agree = all(tableau_trec_bruteforce(tableau_step(N), nmax=50000) == table[N][4] for N in small)
    check(f"S3 exact T_rec equals brute force for the {len(small)} sizes with P <= 20000", agree, True)

    out()
    out("S4  candidate closed form for P(N) against S3")
    bad = []
    for N in sorted(table):
        try:
            cand = candidate_P(N)
        except Exception as exc:                # noqa
            bad.append((N, "error " + repr(exc)))
            continue
        if cand != table[N][3]:
            bad.append((N, cand, table[N][3]))
    check(f"S4 candidate P(N) equals exact P(N) for all {len(table)} sizes N = 2..{NMAX}", len(bad), 0)
    if bad:
        out("    mismatches (N, candidate, exact): " + repr(bad[:20]))
    ratio2 = sorted(N for N in table if table[N][4] == 2 * table[N][3])
    out("    sizes with T_rec = 2 P: " + repr(ratio2))
    pred = sorted(N for N in table if (N + 1) % 3 == 0)
    check("S4 set {N : T_rec = 2P} equals {N : 3 | N+1} on the range", ratio2, pred)
    pow2 = [N for N in table if table[N][1] == 1]
    check("S4 for N+1 = 2^v (v >= 2): P = T_rec = 3(N+1)",
          all(table[N][3] == 3 * (N + 1) == table[N][4] for N in pow2 if N >= 3), True)
    out(f"    sizes N+1 = 2^v in range: {pow2}")

    out()
    out(f"SUMMARY: {NPASS} PASS, {NFAIL} FAIL, elapsed {time.time() - t0:.1f} s")
    with open("facts1_out.txt", "w") as fh:
        fh.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
