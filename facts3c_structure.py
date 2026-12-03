#!/usr/bin/env python3
"""
facts3c_structure.py   (topic T3; quantum-emergence session, 30 November 2026)

Pred-8 and Pred-10 of predictions_T3_2026-11-30.md, and the steps of the two arguments made by
hand on 30 November (the closed form of P, and the rule T_rec = 2P exactly when 3 | N + 1).

S0  gates: the step with chosen signs of the fields (tableau) against the unchanged step and
    against dense matrices; the doubling rule for 1 + M + ... + M^(n-1) against the plain sum
S1  Pred-8(a): b_1 = -pi/4.  Dense reference N = 2..10; tableau N = 2..NMAX
S2  Pred-8(b): g reversed on one site s.  Dense reference N = 4..8, every s; tableau N = 2..NMAX, s = 1, 2, 3
S3  Pred-10(a), (b), (c): Jordan block at eigenvalue 1, the sum over one period, cyclicity
S4  Pred-10(d): Fibonacci polynomials over F_2 and the characteristic polynomial of A
S5  steps of the argument for the closed form: block sizes of every eigenvalue from the
    factorisation of the characteristic polynomial of M; the count of the terms of the Ising
    exponent that anticommute with Q

P(N) is read from facts3_table.json (written by facts3_t3_pred.py, paths A and B).
Usage: python3 facts3c_structure.py [NMAX]     (default 128)
"""
import json
import os
import sys
import time
from math import pi

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import facts1_ki_recurrence as f1
from clifford import Clifford, compose_all, conj_exp_Z, conj_exp_ZZ, conj_exp_Y, commute
from facts3_t3_pred import matmul2f, matpow2f, is_eye, vec_u

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
NPASS = NFAIL = NWARN = 0


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected):
    global NPASS, NFAIL
    ok = (got == expected)
    NPASS += ok
    NFAIL += (not ok)
    out(f"[{'PASS' if ok else 'FAIL'}] {label}: got {got}, expected {expected} (tol 0)")
    return ok


# ------------------------------------------------------------------ the step with chosen signs of the fields

def tableau_step_signs(N, gs=None, b1=1, bN=1):
    """One Floquet step with J = h = pi/4, g_j = gs[j] * pi/4, b_1 = b1 * pi/4, b_N = bN * pi/4 (signs +1 or -1).
    exp(+i pi/4 Z) is the cube of exp(-i pi/4 Z) up to a phase, so a reversed field is three conjugations."""
    gs = gs if gs is not None else [1] * N
    ising = [conj_exp_ZZ(N, j, j + 1) for j in range(N - 1)]
    for j in range(N):
        ising += [conj_exp_Z(N, j)] * (1 if gs[j] == 1 else 3)
    ising += [conj_exp_Z(N, 0)] * (1 if b1 == 1 else 3)
    ising += [conj_exp_Z(N, N - 1)] * (1 if bN == 1 else 3)
    kick = [conj_exp_Y(N, j) for j in range(N)]
    return compose_all(ising + kick)


def dense_UF_signs(N, gs=None, b1=1, bN=1):
    """U_F from the definition with the same signs (site 0 is the leftmost tensor factor, as in facts1)."""
    gs = gs if gs is not None else [1] * N
    dim = 2 ** N
    s = np.empty((dim, N))
    for j in range(N):
        s[:, j] = 1 - 2 * ((np.arange(dim) >> (N - 1 - j)) & 1)
    E = (pi / 4) * (np.sum(s[:, :-1] * s[:, 1:], axis=1) + s @ np.array(gs, dtype=float) + b1 * s[:, 0] + bN * s[:, -1])
    ry = np.cos(pi / 4) * f1.I2 - 1j * np.sin(pi / 4) * f1.SY
    return f1.kron_all([ry] * N) @ np.diag(np.exp(-1j * E))


def same_map(C, D):
    return C.imgX == D.imgX and C.imgZ == D.imgZ


# ------------------------------------------------------------------ linear algebra over F_2

def rows_of(M):
    return [int("".join("1" if b else "0" for b in row), 2) for row in M]


def rank2(M):
    basis = {}
    r = 0
    for v in rows_of(M):
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def geometric_sum(M, n):
    """1 + M + ... + M^(n-1) by doubling: S_2k = S_k (1 + M^k), S_(k+1) = S_k + M^k."""
    dim = M.shape[0]
    S = np.zeros((dim, dim), dtype=np.uint8)
    Mk = np.eye(dim, dtype=np.uint8)
    for bit in bin(n)[2:]:
        S = (S + matmul2f(S, Mk)) % 2
        Mk = matmul2f(Mk, Mk)
        if bit == "1":
            S = (S + Mk) % 2
            Mk = matmul2f(Mk, M)
    return S.astype(np.uint8)


# ------------------------------------------------------------------ polynomials over F_2 (bit i = coefficient of x^i)

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def ppow(a, e):
    r = 1
    while e:
        if e & 1:
            r = pmul(r, a)
        e >>= 1
        if e:
            a = pmul(a, a)
    return r


def pmod(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def pdiv(a, b):
    q = 0
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        sh = a.bit_length() - 1 - db
        q |= 1 << sh
        a ^= b << sh
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def pderiv(a):
    d, i = 0, 1
    while a >> i:
        if (a >> i) & 1:
            d |= 1 << (i - 1)
        i += 2
    return d


def psqrt(a):
    """Square root of a polynomial with even exponents only; None otherwise."""
    g, i = 0, 0
    while a >> i:
        if (a >> i) & 1:
            if i & 1:
                return None
            g |= 1 << (i // 2)
        i += 1
    return g


def fib_poly(n):
    a, b = 0, 1                      # pi_0, pi_1
    for _ in range(n):
        a, b = b, (b << 1) ^ a       # pi_(k+1) = x pi_k + pi_(k-1)
    return a


def poly_at_matrix(p, A):
    n = A.shape[0]
    R = np.zeros((n, n), dtype=np.uint8)
    I = np.eye(n, dtype=np.uint8)
    for i in range(p.bit_length() - 1, -1, -1):
        R = matmul2f(R, A)
        if (p >> i) & 1:
            R = (R + I) % 2
    return R.astype(np.uint8)


def path_matrix(N):
    A = np.zeros((N, N), dtype=np.uint8)
    for j in range(N - 1):
        A[j, j + 1] = A[j + 1, j] = 1
    return A


def charpoly_M_from_fib(N):
    """lambda^N * pi_(N+1)(lambda + 1/lambda + 1), a polynomial of degree 2N in lambda."""
    p = fib_poly(N + 1)
    y = 0b111                                    # lambda^2 + lambda + 1 = lambda * (lambda + 1/lambda + 1)
    total = 0
    for i in range(N + 1):
        if (p >> i) & 1:
            total ^= pmul(ppow(y, i), 1 << (N - i))   # (y/lambda)^i * lambda^N
    return total


def v_q(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v, n


# ------------------------------------------------------------------ main

def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    t0 = time.time()
    out(f"facts3c_structure.py   python {sys.version.split()[0]}   numpy {np.__version__}   NMAX = {NMAX}")
    table = json.load(open(os.path.join(HERE, "facts3_table.json")))
    P = {int(n): table[n]["P"] for n in table}
    sizes = [N for N in range(2, NMAX + 1) if N in P]
    out(f"P(N) read from facts3_table.json for {len(sizes)} sizes")
    out()

    out("S0  gates")
    check("S0a step with all signs + = the step of facts1, every generator image with phase, N = 2..40; mismatches",
          sum(not same_map(tableau_step_signs(N), f1.tableau_step(N)) for N in range(2, 41)), 0)
    bad = cases = 0
    rng = np.random.default_rng(2026113001)
    for N in range(2, 7):
        configs = [([1] * N, -1, 1), ([1] * N, 1, -1), ([1] * N, -1, -1)]
        for s in range(N):
            gs = [1] * N
            gs[s] = -1
            configs.append((gs, 1, 1))
        configs.append(([int(x) for x in rng.choice([-1, 1], N)], int(rng.choice([-1, 1])), int(rng.choice([-1, 1]))))
        for gs, b1, bN in configs:
            U = dense_UF_signs(N, gs, b1, bN)
            C = tableau_step_signs(N, gs, b1, bN)
            ok = C.check_symplectic()
            for j in range(N):
                for gen, img in (((1 << j, 0, 0), C.imgX[j]), ((0, 1 << j, 0), C.imgZ[j])):
                    ok &= bool(np.allclose(U @ f1.dense_pauli(N, gen) @ U.conj().T, f1.dense_pauli(N, img), atol=1e-10))
            cases += 1
            bad += not ok
    check(f"S0b step with reversed fields: tableau = dense conjugation on every generator, N = 2..6; {cases} choices of signs; mismatches", bad, 0)
    check("S0c dense U_F with all signs + = dense U_F of facts1, N = 2..8",
          all(np.allclose(dense_UF_signs(N), f1.dense_UF(N), atol=1e-12) for N in range(2, 9)), True)
    bad = 0
    for N in range(2, 13):
        M = f1.symplectic_matrix(f1.tableau_step(N))
        for n in (1, 2, 3, 7, 12, P[N]):
            S = np.zeros_like(M)
            Mk = np.eye(2 * N, dtype=np.uint8)
            for _ in range(n):
                S = (S + Mk) % 2
                Mk = matmul2f(Mk, M)
            bad += not np.array_equal(S, geometric_sum(M, n))
    check("S0d sum 1 + M + ... + M^(n-1) by doubling = plain sum, N = 2..12, six values of n each; mismatches", bad, 0)
    bad = 0
    for N in range(2, 41):
        if not same_map(tableau_step_signs(N, b1=-1), compose_all([f1.tableau_step(N), __import__("clifford").conj_pauli(N, (1, 0, 0))])):
            bad += 1
    check("S0e the step with b_1 reversed = the unchanged step followed by conjugation with X_1 (the Pauli p of the argument), N = 2..40; mismatches", bad, 0)
    out()

    out("S1  Pred-8(a): b_1 = -pi/4")
    dense = [f1.dense_trec(dense_UF_signs(N, b1=-1)) for N in range(2, 11)]
    check("S1a dense reference, T_rec for N = 2..10", dense, [4, 12, 10, 24, 18, 24, 28, 60, 62])
    check("S1b these are P(N) of the unchanged model", dense, [P[N] for N in range(2, 11)])
    bad = []
    same_M = 0
    for N in sizes:
        C = tableau_step_signs(N, b1=-1)
        same_M += bool(np.array_equal(f1.symplectic_matrix(C), f1.symplectic_matrix(f1.tableau_step(N))))
        if not C.power(P[N]).is_identity():
            bad.append(N)
    check(f"S1c the F_2 matrix is unchanged by the reversal, N = 2..{NMAX}; sizes", same_M, len(sizes))
    check(f"S1d tableau: U'^P is the identity with phases, so T_rec = P, for every N = 2..{NMAX}; sizes where not", len(bad), 0)
    out()

    out("S2  Pred-8(b): g reversed on one site s")
    bad = cases = 0
    for N in range(4, 9):
        for s in range(1, N + 1):
            gs = [1] * N
            gs[s - 1] = -1
            T = f1.dense_trec(dense_UF_signs(N, gs))
            expect = 2 * P[N] if ((N + 1) % 3 == 0 and s % 3 == 0) else P[N]
            cases += 1
            bad += (T != expect)
    check(f"S2a dense reference, N = 4..8, every site s: T_rec = 2P if 3 | N + 1 and 3 | s, else P; {cases} cases; mismatches", bad, 0)
    bad = cases = 0
    for N in sizes:
        for s in (1, 2, 3):
            if s > N:
                continue
            gs = [1] * N
            gs[s - 1] = -1
            CP = tableau_step_signs(N, gs).power(P[N])
            ratio = 1 if CP.is_identity() else (2 if CP.is_identity_bits() else 0)
            expect = 2 if ((N + 1) % 3 == 0 and s % 3 == 0) else 1
            cases += 1
            bad += (ratio != expect)
    check(f"S2b tableau, N = 2..{NMAX}, s = 1, 2, 3: T_rec/P = 2 if 3 | N + 1 and s = 3, else 1; {cases} cases; mismatches", bad, 0)
    out()

    out("S3  Pred-10(a), (b), (c)")
    badA = badB = badC = badK = 0
    three = [N for N in sizes if (N + 1) % 3 == 0]
    for N in sizes:
        M = f1.symplectic_matrix(f1.tableau_step(N))
        M1 = (M + np.eye(2 * N, dtype=np.uint8)) % 2
        v, q = v_q(N + 1)
        if (N + 1) % 3 == 0:
            m = 2 ** (v + 2)
            W = np.eye(2 * N, dtype=np.uint8)
            ok = True
            for j in range(1, m + 2):
                W = matmul2f(W, M1)
                ok &= (2 * N - rank2(W) == min(j, m))
            badA += not ok
            u = vec_u(N)
            ut = np.array([(u >> j) & 1 for j in range(N)] * 2, dtype=np.uint8)
            badK += not (np.array_equal(matmul2f(M, ut.reshape(-1, 1)).ravel(), ut))
            S = geometric_sum(M, P[N])
            badB += not np.array_equal(S, np.outer(ut, ut) % 2)
        else:
            badA += (rank2(M1) != 2 * N)
            badB += bool(geometric_sum(M, P[N]).any())
        K = np.zeros((2 * N, 2 * N), dtype=np.uint8)
        e = np.zeros((2 * N, 1), dtype=np.uint8)
        e[0, 0] = 1
        for t in range(2 * N):
            K[:, t] = e.ravel()
            e = matmul2f(M, e)
        badC += (rank2(K) != 2 * N)
    check(f"S3a nullity of (M + 1)^j = min(j, 2^(v+2)), j = 1..2^(v+2)+1, for the {len(three)} sizes with 3 | N + 1; M + 1 invertible for the others; sizes where not", badA, 0)
    check("S3b for 3 | N + 1 the vector of Q (x = z = u) is fixed by M; sizes where not", badK, 0)
    check("S3c the sum 1 + M + ... + M^(P-1) is p -> <p, u> u for 3 | N + 1 and zero otherwise; sizes where not", badB, 0)
    check(f"S3d M is cyclic: the vectors M^t e, t = 0..2N-1, e the vector of X_1, have rank 2N; sizes where not", badC, 0)
    out()

    out("S4  Pred-10(d): Fibonacci polynomials")
    badF = badA0 = badCyc = 0
    for N in sizes:
        v, q = v_q(N + 1)
        p = fib_poly(N + 1)
        g = psqrt(fib_poly(q))
        ok = g is not None
        if ok:
            ok &= (p == pmul(1 << (2 ** v - 1), ppow(g, 2 ** (v + 1))))
            ok &= (g.bit_length() - 1 == (q - 1) // 2) and (g & 1 == 1)
            ok &= (pgcd(g, pderiv(g)) == 1) if q > 1 else (g == 1)
        badF += not ok
        A = path_matrix(N)
        badA0 += bool(poly_at_matrix(p, A).any()) or (p.bit_length() - 1 != N)
        K = np.zeros((N, N), dtype=np.uint8)
        e = np.zeros((N, 1), dtype=np.uint8)
        e[0, 0] = 1
        for t in range(N):
            K[:, t] = e.ravel()
            e = matmul2f(A, e)
        badCyc += (rank2(K) != N)
    check(f"S4a pi_(N+1) = x^(2^v - 1) g^(2^(v+1)), g squarefree of degree (q-1)/2 with g(0) = 1, N = 2..{NMAX}; sizes where not", badF, 0)
    check("S4b pi_(N+1) has degree N and vanishes at A, and A is cyclic (so it is the minimal and the characteristic polynomial of A); sizes where not", badA0 + badCyc, 0)
    out()

    out("S5  steps of the argument for the closed form")
    bad = badchi = 0
    for N in sizes:
        v, q = v_q(N + 1)
        chi = charpoly_M_from_fib(N)
        M = f1.symplectic_matrix(f1.tableau_step(N))
        badchi += bool(poly_at_matrix(chi, M).any()) or (chi.bit_length() - 1 != 2 * N)
        # multiplicities: chi = (l^2+l+1)^(2^v - 1) * (l+1)^(2^(v+2)) [if 3 | q] * h^(2^(v+1)), h squarefree, prime to l(l+1)(l^2+l+1)
        rest = chi
        m3, m1 = 0, 0
        while pmod(rest, 0b111) == 0:
            rest, _ = pdiv(rest, 0b111)
            m3 += 1
        while pmod(rest, 0b11) == 0:
            rest, _ = pdiv(rest, 0b11)
            m1 += 1
        ok = (m3 == 2 ** v - 1) and (m1 == (2 ** (v + 2) if q % 3 == 0 else 0))
        h = rest
        for _ in range(v + 1):
            h = psqrt(h)
            if h is None:
                break
        ok &= h is not None
        if ok:
            ok &= (pgcd(h, pderiv(h)) == 1) if h != 1 else True
            ok &= (rest == ppow(h, 2 ** (v + 1)))
        bad += not ok
    check(f"S5a lambda^N pi_(N+1)(lambda + 1/lambda + 1) has degree 2N and vanishes at M (with S3d: it is the minimal polynomial of M), N = 2..{NMAX}; sizes where not", badchi, 0)
    check("S5b its factorisation: (l^2 + l + 1)^(2^v - 1) * (l + 1)^(2^(v+2)) [only if 3 | q] * h^(2^(v+1)), h squarefree; sizes where not", bad, 0)
    bad = 0
    for N in three:
        u = vec_u(N)
        Qp = (u, u, 0)
        terms = [(0, (1 << j) | (1 << (j + 1)), 0) for j in range(N - 1)] + [(0, 1 << j, 0) for j in range(N)] + [(0, 1, 0), (0, 1 << (N - 1), 0)]
        anti = [t for t in terms if not commute(t, Qp)]
        zprod = 0
        for t in anti:
            zprod ^= t[1]
        bad += not (len(anti) == (4 * N + 4) // 3 and len(anti) % 4 == 0 and zprod == 0)
    check("S5c for 3 | N + 1: (4N + 4)/3 terms of the Ising exponent anticommute with Q, a multiple of 4, and their Z factors multiply to the identity; sizes where not", bad, 0)
    out()
    out(f"SUMMARY: {NPASS} PASS, {NWARN} WARN, {NFAIL} FAIL   [{time.time() - t0:.0f} s]")
    with open(os.path.join(HERE, "facts3c_structure_out.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
