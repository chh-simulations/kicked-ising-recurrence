#!/usr/bin/env python3
"""
facts3j_clifford_family.py   (quantum-emergence session, topic T3, 1 December 2026)

Pred-13 of predictions_T3_entry3.md (written 1 December 2026, 00:19:47, before this file existed):
the other Clifford values of the longitudinal field, on the chain and on the ring.  Also three
gates on the reading of the papers checked by facts3i_quotes_check2.py.

Models.  Chain: U(N; g, b) = U_h exp(-i[(pi/4) sum Z_j Z_(j+1) + g sum Z_j + b (Z_1 + Z_N)]),
U_h = exp(-i (pi/4) sum Y_j); g = gm * pi/4 with gm = 0, 1, 2, 3; b = pi/4 or 0.  Ring: no boundary
fields, indices modulo C.  P is the order of the matrix over F_2, T_rec the least n with U^n a
multiple of the identity, R the Pauli string with U^P = phase * R, S = 1 + M + ... + M^(P-1).

  S0  Gates: tableau of one step against the dense unitary for every model, small sizes.
  S1  Reading of the papers.  (a) The matrix M_SDKI of Sommers et al., Eq. (59), is the ring matrix of
      this board in another on-site basis.  (b) The polynomials of the path of Vadali and Turner
      (their Eq. (3), Theorems 3.2 and 3.4) against the polynomials used here.  (c) The model of
      Romero, Chen, Ban (coupling zz, kick along x, b = -pi/4) is the model g = 0 of this board in
      another on-site basis.
  S2  Pred-13(a): source chain at g = 0 and pi/2.
  S3  Pred-13(b): source chain at g = 3 pi/4.
  S4  Pred-13(c): open chain without any field.
  S5  Pred-13(d): ring at g = 0.  The part of the prediction for C divisible by 4 is not met; the
      check lines state what is found, and the outcome of each part of the prediction is printed.

Usage:  python3 facts3j_clifford_family.py [NMAX] [WORKERS]     (defaults 128 and 2; reads facts3_table.json)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol Z).  Output also in facts3j_clifford_family_out.txt.

How a period is decided.  The order P of the matrix is fixed exactly: M^P = 1 and M^(P/p) is not 1
for every prime p dividing P.  The tableau of U^P with its phases is then the identity map (T_rec = P)
or the conjugation by a Pauli string R (T_rec = 2P).  The string is read from the signs: the image of
X_j or Z_j carries a minus sign exactly when R anticommutes with it.
"""
import json
import os
import sys
import time
from math import pi
from multiprocessing import Pool

import numpy as np

import facts1_ki_recurrence as f1
import facts3b_ring as fr
from clifford import compose_all, conj_exp_Z, conj_exp_ZZ, conj_exp_Y
from facts3_t3_pred import matmul2f, matpow2f, is_eye
from facts3c_structure import geometric_sum, rank2, fib_poly, pmul, pmod, pgcd, pderiv, poly_at_matrix
from facts3g_model_gate import tf_matrix_ring, tg_matrix_ring

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
NPASS = NFAIL = 0


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected, tol=0):
    global NPASS, NFAIL
    ok = (abs(got - expected) <= tol) if tol else (got == expected)
    NPASS += ok
    NFAIL += not ok
    out("[%s] %s: got %s, expected %s (tol %s)" % ("PASS" if ok else "FAIL", label, got, expected, tol))
    return ok


# ------------------------------------------------------------------ the models

def chain_step(N, gm, b):
    """Tableau of one step of the chain; gm conjugations by exp(-i pi/4 Z) per site give g = gm pi/4."""
    ising = [conj_exp_ZZ(N, j, j + 1) for j in range(N - 1)]
    for j in range(N):
        ising += [conj_exp_Z(N, j)] * gm
    if b:
        ising += [conj_exp_Z(N, 0), conj_exp_Z(N, N - 1)]
    return compose_all(ising + [conj_exp_Y(N, j) for j in range(N)])


def ring_step(C, gm):
    ising = [conj_exp_ZZ(C, j, (j + 1) % C) for j in range(C)]
    for j in range(C):
        ising += [conj_exp_Z(C, j)] * gm
    return compose_all(ising + [conj_exp_Y(C, j) for j in range(C)])


def dense_chain(N, gm, b):
    return f1.dense_UF(N, J=pi / 4, g=gm * pi / 4, h=pi / 4, b1=b * pi / 4, bN=b * pi / 4)


def spins(n):
    dim = 2 ** n
    s = np.empty((dim, n))
    for j in range(n):
        s[:, j] = 1 - 2 * ((np.arange(dim) >> (n - 1 - j)) & 1)
    return s


def dense_ring(C, gm):
    s = spins(C)
    E = (pi / 4) * (np.sum(s * np.roll(s, -1, axis=1), axis=1) + gm * np.sum(s, axis=1))
    ry = np.cos(pi / 4) * f1.I2 - 1j * np.sin(pi / 4) * f1.SY
    return f1.kron_all([ry] * C) @ np.diag(np.exp(-1j * E))


def dense_rcb(n, ring):
    """Second charger of Romero, Chen, Ban: U = exp(-i H_K) exp(-i H_I), H_I = (pi/4) sum ZZ, H_K = -(pi/4) sum X."""
    s = spins(n)
    bonds = np.sum(s[:, :-1] * s[:, 1:], axis=1) + (s[:, -1] * s[:, 0] if ring else 0)
    rx = np.cos(pi / 4) * f1.I2 + 1j * np.sin(pi / 4) * f1.SX
    return f1.kron_all([rx] * n) @ np.diag(np.exp(-1j * (pi / 4) * bonds))


def path_matrix(N, one, loops):
    """[[B, 1], [1, 0]] with B = A (+ 1 if one) (+ E_11 + E_NN if loops), A the path."""
    B = np.zeros((N, N), dtype=np.uint8)
    for i in range(N - 1):
        B[i, i + 1] = B[i + 1, i] = 1
    if one:
        B = (B + np.eye(N, dtype=np.uint8)) % 2
    if loops:
        B[0, 0] ^= 1
        B[N - 1, N - 1] ^= 1
    I = np.eye(N, dtype=np.uint8)
    return np.block([[B, I], [I, np.zeros((N, N), dtype=np.uint8)]])


def has_cyclic_vector(M):
    """True if some basis vector v has v, Mv, ..., M^(d-1) v of full rank d (then the minimal polynomial has degree d)."""
    d = M.shape[0]
    for start in range(d):
        v = np.zeros((d, 1), dtype=np.uint8)
        v[start, 0] = 1
        cols = [v]
        for _ in range(d - 1):
            cols.append(matmul2f(M, cols[-1]))
        if rank2(np.hstack(cols).T.copy()) == d:
            return True
    return False


def primes_of(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def order_is(M, n):
    """True if the order of M is exactly n."""
    return bool(is_eye(matpow2f(M, n))) and all(not is_eye(matpow2f(M, n // p)) for p in primes_of(n))


def residue(args):
    """(args, pattern) for U^P.  pattern is None if the bits of the tableau of U^P are not the identity or a
    phase is not a sign; otherwise the tuple of sites j (from 1) at which X_j and Z_j both change sign,
    preceded by the flag 'mixed' if the two patterns differ.  () is the identity map; all sites is the
    conjugation by the string of Y on all sites."""
    kind, n, gm, b, P = args
    T = chain_step(n, gm, b) if kind == "chain" else ring_step(n, gm)
    D = T.power(P)
    if not D.is_identity_bits():
        return args, None
    sx = [D.imgX[j][2] for j in range(n)]
    sz = [D.imgZ[j][2] for j in range(n)]
    if not all(k in (0, 2) for k in sx + sz):
        return args, None
    if sx != sz:
        return args, ("mixed",) + tuple(sx) + tuple(sz)
    return args, tuple(j + 1 for j in range(n) if sx[j] == 2)


def all_sites(n):
    return tuple(range(1, n + 1))


def q_sites(n):
    return tuple(j for j in range(1, n + 1) if j % 3)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    out("facts3j_clifford_family.py   NMAX = %d" % nmax)
    NS = list(range(2, nmax + 1))
    CS = list(range(3, nmax + 3))

    out("")
    out("S0. Gates")
    dev, n = 0.0, 0
    for N in (3, 4, 5):
        for (kind, gm, b) in (("chain", 0, 1), ("chain", 2, 1), ("chain", 3, 1), ("chain", 0, 0), ("ring", 0, 0)):
            U = dense_chain(N, gm, b) if kind == "chain" else dense_ring(N, gm)
            T = chain_step(N, gm, b) if kind == "chain" else ring_step(N, gm)
            gens = [(1 << j, 0, 0) for j in range(N)] + [(0, 1 << j, 0) for j in range(N)]
            for img, gen in zip(T.imgX + T.imgZ, gens):
                dev = max(dev, float(np.max(np.abs(U @ f1.dense_pauli(N, gen) @ U.conj().T - f1.dense_pauli(N, img)))))
                n += 1
    check("S0a dense U p U^-1 against the tableau image with its sign, five models, sizes 3, 4, 5 (%d generators), max deviation" % n, dev, 0.0, 1e-12)
    check("S0b the model gm = 1, b = pi/4 of this file is the step of facts1 (tableau maps equal), N = 2 to 12",
          all(chain_step(N, 1, 1).imgX == f1.tableau_step(N).imgX and chain_step(N, 1, 1).imgZ == f1.tableau_step(N).imgZ for N in range(2, 13)), True)
    rng = np.random.default_rng(20261201)
    okm, trials = 0, 0
    for N in range(2, 13):
        A = path_matrix(N, False, False)[:N, :N]
        for _ in range(8):
            m = [int(v) for v in rng.integers(0, 4, N)]
            ising = [conj_exp_ZZ(N, j, j + 1) for j in range(N - 1)]
            for j in range(N):
                ising += [conj_exp_Z(N, j)] * m[j]
            T = compose_all(ising + [conj_exp_Y(N, j) for j in range(N)])
            D = np.zeros((N, N), dtype=np.uint8)
            for j in range(N):
                one_neighbour = j in (0, N - 1)
                D[j, j] = 1 if ((m[j] % 2 == 0) if one_neighbour else (m[j] % 2 == 1)) else 0
            I = np.eye(N, dtype=np.uint8)
            want = np.block([[(A + D) % 2, I], [I, np.zeros((N, N), dtype=np.uint8)]])
            okm += bool(np.array_equal(f1.symplectic_matrix(T), want))
            trials += 1
    check("S0c general rule for the matrix: total longitudinal angle m_j pi/4 on site j gives [[A + D, 1], [1, 0]], D_jj = 1 for two neighbours and odd m_j or one neighbour and even m_j; random m, N = 2 to 12 (number of trials)",
          okm, trials)

    out("")
    out("S1. Reading of the three papers")
    ok = 0
    for C in range(2, 131):
        Z = np.zeros((C, C), dtype=np.uint8)
        I = np.eye(C, dtype=np.uint8)
        a = np.zeros((C, C), dtype=np.uint8)
        for i in range(C):
            a[(i + 1) % C, i] ^= 1
            a[(i - 1) % C, i] ^= 1
        msdki = np.block([[a, I], [(a + I) % 2, I]])                       # Eq. (59): [[u + 1/u, 1], [u + 1 + 1/u, 1]]
        s = np.block([[I, Z], [I, I]])                                     # on-site: (x, z) -> (x, x + z)
        ok += bool(np.array_equal(matmul2f(matmul2f(s, tf_matrix_ring(C)), s), msdki))
    check("S1a Sommers et al., Eq. (59): M_SDKI = s M_C s^-1 with the on-site matrix s = [[1, 0], [1, 1]] (s is its own inverse), circumferences 2 to 130", ok, 129)

    def vt_p(n, _c={0: 1, 1: 2}):
        if n not in _c:
            _c[n] = pmul(2, vt_p(n - 1)) ^ vt_p(n - 2)
        return _c[n]
    check("S1b Vadali and Turner, Eq. (3): their p_n equals the polynomial pi_(n+1) of this board, n = 0 to 130",
          sum(vt_p(n) == fib_poly(n + 1) for n in range(0, 131)), 131)
    t32 = sum(vt_p(2 * i) == pmul(vt_p(i) ^ vt_p(i - 1), vt_p(i) ^ vt_p(i - 1)) and vt_p(2 * i + 1) == pmul(2, pmul(vt_p(i), vt_p(i))) for i in range(1, 65))
    check("S1c their Theorem 3.2: p_2i = (p_i + p_(i-1))^2 and p_(2i+1) = lambda p_i^2, i = 1 to 64", t32, 64)
    t34 = 0
    for n in range(1, 131):
        a, bb = 0, n + 1
        while bb % 2 == 0:
            bb //= 2
            a += 1
        p = vt_p(n)
        z = 0
        while p & 1 == 0:
            p >>= 1
            z += 1
        # the rest must be g^(2^(a+1)) with g squarefree: take 2^(a+1)-th root by repeated square roots
        g, good = p, True
        for _ in range(a + 1):
            r = 0
            for k in range(0, g.bit_length(), 2):
                if (g >> k) & 1:
                    r |= 1 << (k // 2)
            if g & int("10" * 400, 2):                 # an odd power present: not a square
                good = False
            g = r
        good = good and z == 2 ** a - 1 and pgcd(g, pderiv(g)) == 1 and g.bit_length() - 1 == (bb - 1) // 2
        t34 += good
    check("S1d their Theorem 3.4 as multiplicities: p_n = lambda^(2^a - 1) g^(2^(a+1)), g squarefree of degree (b - 1)/2, n + 1 = 2^a b, n = 1 to 130", t34, 130)
    dev = 0.0
    for n_, ring in ((3, False), (4, False), (5, False), (6, False), (3, True), (4, True), (5, True), (6, True)):
        w = np.diag([np.exp(-1j * pi / 4), np.exp(1j * pi / 4)])               # exp(-i pi/4 Z)
        W = f1.kron_all([w] * n_)
        ours = dense_ring(n_, 0) if ring else dense_chain(n_, 0, 0)
        dev = max(dev, float(np.max(np.abs(W @ ours @ W.conj().T - dense_rcb(n_, ring)))))
    check("S1e Romero, Chen, Ban: their second charger equals W U W^-1, U the model g = 0 without boundary fields, W = exp(-i pi/4 Z) on every site; chains and rings of 3 to 6 sites, max deviation", dev, 0.0, 1e-12)
    rec = []
    for n_, ring in [(n_, False) for n_ in range(2, 8)] + [(n_, True) for n_ in range(3, 9)]:
        U = dense_rcb(n_, ring)
        V, first = U.copy(), None
        for k in range(1, 8 * n_ + 1):
            if float(np.max(np.abs(V - np.eye(V.shape[0])))) < 1e-9:
                first = k
                break
            V = V @ U
        rec.append(("ring" if ring else "chain", n_, first, f1.dense_trec(U, nmax=8 * n_)))
    out("      recorded: their second charger, (geometry, sites, least n with U^n = 1 exactly, least n with U^n a multiple of 1): %s" % rec)

    out("")
    out("S2. Pred-13(a): source chain at g = 0 and g = pi/2")
    ms = sum(np.array_equal(f1.symplectic_matrix(chain_step(N, gm, 1)), path_matrix(N, False, False)) for N in NS for gm in (0, 2))
    check("S2a the matrix of one step is [[A, 1], [1, 0]], both values of g, N = 2 to %d" % nmax, ms, 2 * len(NS))
    check("S2b its order is exactly 2(N + 1) (number of sizes)", sum(order_is(path_matrix(N, False, False), 2 * (N + 1)) for N in NS), len(NS))
    check("S2c S = 0: rank of the sum over one period (number of sizes with rank 0)", sum(rank2(geometric_sum(path_matrix(N, False, False), 2 * (N + 1))) == 0 for N in NS), len(NS))
    small = list(range(2, 10))
    d0 = [f1.dense_trec(dense_chain(N, 0, 1), nmax=200) for N in small]
    d2 = [f1.dense_trec(dense_chain(N, 2, 1), nmax=200) for N in small]
    check("S2d reference, dense unitary, N = 2 to 9: T_rec at g = 0 and at g = pi/2", (d0, d2), ([2 * (N + 1) for N in small], [2 * (N + 1) for N in small]))
    with Pool(workers) as pool:
        res = dict(pool.map(residue, [("chain", N, gm, 1, 2 * (N + 1)) for N in NS for gm in (0, 2)], chunksize=4))
    check("S2e exact, tableau with phases: U^(2(N+1)) is a multiple of the identity, so T_rec = 2(N + 1); number of cases (two values of g, N = 2 to %d)" % nmax,
          sum(v == () for v in res.values()), 2 * len(NS))

    mp = 0
    for N in NS:
        M = path_matrix(N, False, False)
        phi = (1 << (N + 1)) - 1                                    # 1 + l + ... + l^N = (l^(N+1) + 1)/(l + 1)
        mp += (not poly_at_matrix(pmul(phi, phi), M).any()) and bool(poly_at_matrix(phi, M).any()) and has_cyclic_vector(M)
    check("S2f the step of the argument: the matrix has a cyclic vector and is annihilated by ((l^(N+1) + 1)/(l + 1))^2, which is therefore its minimal polynomial (number of sizes)", mp, len(NS))

    out("")
    out("S3. Pred-13(b): source chain at g = 3 pi/4")
    table = {int(k): r for k, r in json.load(open(os.path.join(HERE, "facts3_table.json"))).items()}
    ms = sum(np.array_equal(f1.symplectic_matrix(chain_step(N, 3, 1)), f1.symplectic_matrix(f1.tableau_step(N))) for N in NS)
    check("S3a the matrix of one step equals that of g = pi/4, N = 2 to %d" % nmax, ms, len(NS))
    d3 = [f1.dense_trec(dense_chain(N, 3, 1), nmax=200) for N in range(2, 11)]
    check("S3b reference, dense unitary, N = 2 to 10: T_rec at g = 3 pi/4 equals the nine published values of g = pi/4", d3, [f1.QUOTED[N] for N in range(2, 11)])
    with Pool(workers) as pool:
        res = dict(pool.map(residue, [("chain", N, 3, 1, int(table[N]["P"])) for N in NS], chunksize=1))
    kinds = {k[1]: v for k, v in res.items()}
    want = {N: (() if int(table[N]["T"]) == int(table[N]["P"]) else q_sites(N)) for N in NS}
    check("S3c exact, tableau with phases: U^P at g = 3 pi/4 is the identity or Q exactly as at g = pi/4 (table of facts3_t3_pred), so T_rec is the same; number of sizes",
          sum(kinds[N] == want[N] for N in NS), len(NS))
    out("      recorded: sizes with residue Q at g = 3 pi/4: %d; with the identity: %d" % (sum(kinds[N] == q_sites(N) for N in NS), sum(kinds[N] == () for N in NS)))

    out("")
    out("S4. Pred-13(c): open chain without any field")
    ms = sum(np.array_equal(f1.symplectic_matrix(chain_step(N, 0, 0)), path_matrix(N, False, True)) for N in NS)
    check("S4a the matrix of one step is [[A + E_11 + E_NN, 1], [1, 0]], N = 2 to %d" % nmax, ms, len(NS))
    check("S4b its order is exactly 2N (number of sizes)", sum(order_is(path_matrix(N, False, True), 2 * N) for N in NS), len(NS))
    rk, img = 0, 0
    for N in NS:
        S = geometric_sum(path_matrix(N, False, True), 2 * N)
        rk += rank2(S) == 1
        img += bool(np.array_equal(S, np.ones((2 * N, 2 * N), dtype=np.uint8)))
    check("S4c the sum over one period has rank 1 (number of sizes)", rk, len(NS))
    check("S4d it is the all-ones matrix: S p = <p, 1> 1, the vector 1 being that of the parity string (number of sizes)", img, len(NS))
    dc = [f1.dense_trec(dense_chain(N, 0, 0), nmax=200) for N in small]
    check("S4e reference, dense unitary, N = 2 to 9: T_rec", dc, [4 * N for N in small])
    with Pool(workers) as pool:
        res = dict(pool.map(residue, [("chain", N, 0, 0, 2 * N) for N in NS], chunksize=4))
    check("S4f exact, tableau with phases: U^(2N) is the conjugation by the parity string Y_1 ... Y_N, so T_rec = 4N; number of sizes",
          sum(res[("chain", N, 0, 0, 2 * N)] == all_sites(N) for N in NS), len(NS))

    mp = 0
    for N in NS:
        M = path_matrix(N, False, True)
        f = (1 << N) | 1                                            # l^N + 1
        mp += (not poly_at_matrix(pmul(f, f), M).any()) and bool(poly_at_matrix(f, M).any()) and has_cyclic_vector(M)
    check("S4g after the run: the matrix has a cyclic vector and is annihilated by (l^N + 1)^2, its minimal polynomial; the factor l + 1 then has multiplicity 2^(a+1) for N = 2^a b, the power of two in the order 2N (number of sizes)", mp, len(NS))

    out("")
    out("S5. Pred-13(d): ring at g = 0")
    Lg = {C: (C if C % 2 == 0 else 2 * C) for C in CS}
    ms = sum(np.array_equal(f1.symplectic_matrix(ring_step(C, 0)), tg_matrix_ring(C)) for C in CS)
    check("S5a the matrix of one step is that of the glider automaton, C = 3 to %d" % (nmax + 2), ms, len(CS))
    check("S5b its order is exactly C for even C and 2C for odd C (number of circumferences)", sum(order_is(tg_matrix_ring(C), Lg[C]) for C in CS), len(CS))
    rks = [rank2(geometric_sum(tg_matrix_ring(C), Lg[C])) for C in CS]
    check("S5c rank of the sum over one period: 1 for odd C, 2 for even C (number of agreements)", sum(r == (1 if C % 2 else 2) for r, C in zip(rks, CS)), len(CS))
    sm = list(range(3, 11))
    dr = [f1.dense_trec(dense_ring(C, 0), nmax=200) for C in sm]
    with Pool(workers) as pool:
        res = dict(pool.map(residue, [("ring", C, 0, 0, Lg[C]) for C in CS], chunksize=4))
    kinds = {k[1]: v for k, v in res.items()}
    odd = [C for C in CS if C % 2]
    c0 = [C for C in CS if C % 4 == 0]
    c2 = [C for C in CS if C % 4 == 2]
    met_odd = sum(kinds[C] == all_sites(C) for C in odd)
    met_c0 = sum(kinds[C] == all_sites(C) for C in c0)
    met_c2 = sum(kinds[C] == () for C in c2)
    out("      outcome of Pred-13(d), odd C (predicted T_rec = 4C): %s, %d of %d circumferences" % ("MET" if met_odd == len(odd) else "NOT MET", met_odd, len(odd)))
    out("      outcome of Pred-13(d), C = 2 modulo 4 (predicted T_rec = C): %s, %d of %d circumferences" % ("MET" if met_c2 == len(c2) else "NOT MET", met_c2, len(c2)))
    out("      outcome of Pred-13(d), C divisible by 4 (predicted T_rec = 2C): %s, %d of %d circumferences" % ("MET" if met_c0 == len(c0) else "NOT MET", met_c0, len(c0)))
    found = {C: (4 * C if C % 2 else C) for C in CS}
    check("S5d reference, dense unitary, C = 3 to 10: T_rec is 4C for odd C and C for even C", dr, [found[C] for C in sm])
    check("S5e exact, tableau with phases: odd C, U^(2C) is the conjugation by the parity string, T_rec = 4C; number of odd circumferences", met_odd, len(odd))
    check("S5f exact: even C, U^C is a multiple of the identity, T_rec = C; number of even circumferences (this contradicts the prediction 2C for C divisible by 4)",
          sum(kinds[C] == () for C in CS if C % 2 == 0), len(c0) + len(c2))
    # written after the run: where the argument of the prediction went wrong
    par_ok, sign_ok = 0, 0
    for C in c0 + c2:
        S = geometric_sum(tg_matrix_ring(C), C)
        good = True
        for jj in (0, 1):
            want = np.array([1 if (k % 2) == ((jj + (1 if C % 4 == 0 else 0)) % 2) else 0 for k in range(C)], dtype=np.uint8)
            good = good and bool(np.array_equal(S[:C, jj], want)) and bool(np.array_equal(S[C:, jj], want))
        par_ok += good
        ev = sum(1 << k for k in range(0, C, 2))
        img = ring_step(C, 0).apply((ev, ev, (C // 2) % 4))          # the string of Y on the even sites, i^(number of Y) X^x Z^z
        sign_ok += img == (ev, ev, ((C // 2) + (0 if (C // 2) % 2 == 0 else 2)) % 4)
    check("S5g after the run: S X_j is the string of Y on the sites of the parity of j for C = 2 modulo 4, and of the other parity for C divisible by 4 (the prediction took the parity of j in both cases); number of even circumferences",
          par_ok, len(c0) + len(c2))
    check("S5h after the run: U sends the string of Y on the even sites to (-1)^(C/2) times itself; number of even circumferences", sign_ok, len(c0) + len(c2))

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3j_clifford_family_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
