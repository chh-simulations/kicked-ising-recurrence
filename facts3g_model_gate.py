#!/usr/bin/env python3
"""
facts3g_model_gate.py   (quantum-emergence session, topic T3, 30 November 2026)

Gates on the reading of the two papers whose statements the T3 board quotes.  The quotations
themselves are checked against the PDFs by facts3f_quotes_check.py; this file computes.

  S0  Gates of the exact arithmetic in Z[zeta_8].
  S1  Example 9 of arXiv:2610.17137v1 (N = 4, all angles pi/4): the characteristic polynomial of U_F
      (their Eq. 24), its factorisation (Eqs. 26, 27) and U_F^10 = i * identity, in exact arithmetic.
      Reference: the dense matrix of facts1_ki_recurrence.py (file of 24 November, unchanged).
      Recorded: the phase tau with U_F^T_rec = tau * identity for N = 2 to 6, exact.
  S2  The automaton T_f of arXiv:1806.08780v3 (their Eq. 20) on a ring: its matrix over F_2 built
      from the two images, with the convention of their Eq. (5), equals ring_matrix(C) of
      facts3b_ring.py.  Controls of the convention on statements of that paper which do not
      involve T_f: the glider automaton of their Eq. (6), the identity of their Eq. (8), the
      periodic class.  Appendix D at the circumferences 2^k.
  S3  The open chain of this board is T_f with the neighbours outside the chain dropped:
      matrix over F_2 for N = 2 to 128, and the images with their signs.
  S4  Pred-11 (predictions_T3_entry2.md, written before this section was run): on the ring no power
      of the matrix below its order is a shift u^d, so recurrence counted modulo shifts (the
      definition of Sommers, Huse and Gullans) has the same period L(C).

Usage:  python3 facts3g_model_gate.py        (about 40 s; needs numpy and the kept files of this folder)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol Z).  Output also in facts3g_model_gate_out.txt.

Exact arithmetic.  An element of Z[zeta_8] is a0 + a1 z + a2 z^2 + a3 z^3 with z^4 = -1; a matrix
is an array of shape (4, n, n) of Python integers.  With r = 1/sqrt(2) = (z - z^3)/2 the Floquet
operator at the Clifford point is U_F = r^N * V, where V = K * D has entries that are plus or minus
a power of z: D is the diagonal Ising factor, exp(-i pi m/4) = z^(-m) with m the integer
sum s_j s_(j+1) + sum s_j + s_1 + s_N, and K is the N-fold tensor power of [[1, -1], [1, 1]].
"""
import os
import sys
import time
from math import pi

import numpy as np

import facts1_ki_recurrence as f1
import facts3b_ring as fr
from facts3_t3_pred import matmul2f, matpow2f, is_eye

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
NPASS = NFAIL = 0


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected, tol=0):
    global NPASS, NFAIL
    if tol:
        ok = abs(got - expected) <= tol
    else:
        ok = got == expected
    NPASS += ok
    NFAIL += not ok
    out("[%s] %s: got %s, expected %s (tol %s)" % ("PASS" if ok else "FAIL", label, got, expected, tol))
    return ok


# ------------------------------------------------------------------ exact arithmetic in Z[zeta_8]

def zunit(k):
    """z^k as a 4-tuple."""
    k %= 8
    v = [0, 0, 0, 0]
    v[k % 4] = -1 if k >= 4 else 1
    return tuple(v)


def zmul(a, b):
    c = [0, 0, 0, 0]
    for i in range(4):
        if a[i]:
            for j in range(4):
                if b[j]:
                    if i + j < 4:
                        c[i + j] += a[i] * b[j]
                    else:
                        c[i + j - 4] -= a[i] * b[j]
    return tuple(c)


def zadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def zneg(a):
    return tuple(-x for x in a)


def zcomplex(a):
    w = np.exp(2j * pi / 8)
    return sum(int(a[i]) * w ** i for i in range(4))


def mzeros(n):
    M = np.empty((4, n, n), dtype=object)
    M[...] = 0
    return M


def meye(n, c=(1, 0, 0, 0)):
    M = mzeros(n)
    for i in range(4):
        for j in range(n):
            M[i, j, j] = c[i]
    return M


def mmul(A, B):
    n = A.shape[1]
    C = mzeros(n)
    for i in range(4):
        for j in range(4):
            P = A[i] @ B[j]
            if i + j < 4:
                C[i + j] = C[i + j] + P
            else:
                C[i + j - 4] = C[i + j - 4] - P
    return C


def mtrace(A):
    return tuple(sum(A[i, j, j] for j in range(A.shape[1])) for i in range(4))


def scalar_of(A):
    """The 4-tuple c if A = c * identity, else None."""
    n = A.shape[1]
    c = tuple(A[i, 0, 0] for i in range(4))
    for i in range(4):
        D = A[i].copy()
        for j in range(n):
            D[j, j] = D[j, j] - c[i]
        if any(v != 0 for v in D.flat):
            return None
    return c


def exact_V(N):
    """V = K * D with unit entries; U_F = r^N * V.  Site 1 is the leftmost tensor factor, as in facts1."""
    dim = 2 ** N
    V = mzeros(dim)
    for col in range(dim):
        s = [1 - 2 * ((col >> (N - 1 - j)) & 1) for j in range(N)]
        m = sum(s[j] * s[j + 1] for j in range(N - 1)) + sum(s) + s[0] + s[-1]
        for row in range(dim):
            # entry of the tensor power of [[1, -1], [1, 1]]: -1 for every site with row bit 0 and column bit 1
            neg = bin((~row) & col & (dim - 1)).count("1") & 1
            u = zunit(-m + (4 if neg else 0))
            for i in range(4):
                V[i, row, col] = u[i]
    return V


def to_complex(A):
    w = np.exp(2j * pi / 8)
    return sum(A[i].astype(np.float64) * w ** i for i in range(4))


def charpoly_exact(A):
    """Coefficients c[0..n] (4-tuples, c[n] = 1) of det(x - A) by the Faddeev-LeVerrier recursion."""
    n = A.shape[1]
    c = [None] * (n + 1)
    c[n] = (1, 0, 0, 0)
    M = mzeros(n)
    for k in range(1, n + 1):
        M = mmul(A, M)
        for i in range(4):
            for j in range(n):
                M[i, j, j] = M[i, j, j] + c[n - k + 1][i]
        t = mtrace(mmul(A, M))
        assert all(v % k == 0 for v in t), "division in the recursion is not exact"
        c[n - k] = tuple(-v // k for v in t)
    return c


def pol_mul(p, q):
    r = [(0, 0, 0, 0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if any(a):
            for j, b in enumerate(q):
                if any(b):
                    r[i + j] = zadd(r[i + j], zmul(a, b))
    return r


def pol_rem_monic(p, g):
    """Remainder of p on division by the monic polynomial g (lists by degree)."""
    p = list(p)
    dg = len(g) - 1
    assert g[dg] == (1, 0, 0, 0)
    for d in range(len(p) - 1, dg - 1, -1):
        a = p[d]
        if any(a):
            for j in range(dg + 1):
                p[d - dg + j] = zadd(p[d - dg + j], zneg(zmul(a, g[j])))
    return p[:dg]


def pol(deg, terms):
    r = [(0, 0, 0, 0)] * (deg + 1)
    for d, a in terms.items():
        r[d] = a
    return r


def pol_str(c):
    names = ["", "z", "z^2", "z^3"]
    parts = []
    for d in range(len(c) - 1, -1, -1):
        a = c[d]
        if not any(a):
            continue
        co = " + ".join(("%d%s" % (a[i], "*" + names[i] if i else "")) for i in range(4) if a[i])
        parts.append("(%s) x^%d" % (co, d))
    return " + ".join(parts)


# ------------------------------------------------------------------ automata on rings and on the path

def tf_matrix_ring(C):
    """T_f on a ring from Eq. (20) of arXiv:1806.08780: X_i -> X_(i-1) Y_i X_(i+1), Z_i -> X_i.
    Column g holds (x bits | z bits) of the image of generator g, generators X_0..X_(C-1), Z_0..Z_(C-1)."""
    M = np.zeros((2 * C, 2 * C), dtype=np.uint8)
    for i in range(C):
        for s in ((i - 1) % C, i, (i + 1) % C):      # X_(i-1), the X of Y_i, X_(i+1)
            M[s, i] ^= 1
        M[C + i, i] ^= 1                              # the Z of Y_i
        M[i, C + i] ^= 1                              # Z_i -> X_i
    return M


def tg_matrix_ring(C):
    """The glider automaton of Eq. (6): X_i -> X_(i-1) Z_i X_(i+1), Z_i -> X_i."""
    M = np.zeros((2 * C, 2 * C), dtype=np.uint8)
    for i in range(C):
        for s in ((i - 1) % C, (i + 1) % C):
            M[s, i] ^= 1
        M[C + i, i] ^= 1
        M[i, C + i] ^= 1
    return M


def tf_matrix_path(N):
    """Eq. (20) with the neighbours outside the sites 0..N-1 dropped."""
    M = np.zeros((2 * N, 2 * N), dtype=np.uint8)
    for i in range(N):
        for s in (i - 1, i, i + 1):
            if 0 <= s < N:
                M[s, i] ^= 1
        M[N + i, i] ^= 1
        M[i, N + i] ^= 1
    return M


def trace_block(M, C):
    """Sum of the two diagonal blocks: the matrix of multiplication by Tr(t) on F_2[u]/(u^C - 1)."""
    return (M[:C, :C] + M[C:, C:]) % 2


def order_by_powers(M, limit):
    P = M.copy()
    for n in range(1, limit + 1):
        if is_eye(P):
            return n
        P = matmul2f(P, M)
    return None


def shift2(C, d):
    """Multiplication by u^d on both components: the monomial u^i goes to u^(i+d)."""
    S = np.zeros((C, C), dtype=np.uint8)
    for i in range(C):
        S[(i + d) % C, i] = 1
    Z = np.zeros((C, C), dtype=np.uint8)
    return np.block([[S, Z], [Z, S]])


def shift_of(P, C):
    """d if the 2C x 2C matrix P is multiplication by u^d on both components, else None."""
    col = P[:, 0]
    if int(col[:C].sum()) != 1 or int(col[C:].sum()) != 0:
        return None
    d = int(np.argmax(col[:C]))
    return d if np.array_equal(P, shift2(C, d)) else None


def signed_string(p, N):
    """(sign, string) of a Hermitian Pauli triple (x, z, k) = i^k prod X^x Z^z; sites numbered from 1."""
    x, z, k = p
    ny = bin(x & z).count("1")
    e = (k - ny) % 4                # X Z = -i Y on a site, so i^k X^x Z^z = i^(k - ny) * product of X, Y, Z
    assert e in (0, 2)
    names = []
    for j in range(N):
        a, b = (x >> j) & 1, (z >> j) & 1
        if a or b:
            names.append(("Y" if a and b else "X" if a else "Z") + str(j + 1))
    return ("+" if e == 0 else "-"), " ".join(names)


def main():
    t0 = time.time()
    out("facts3g_model_gate.py")
    out("")
    out("S0. Gates of the exact arithmetic")
    z = zunit(1)
    p = (1, 0, 0, 0)
    for _ in range(8):
        p = zmul(p, z)
    check("S0a z^8 = 1 and z^4 = -1 in the 4-tuple arithmetic", (p, zunit(4)), ((1, 0, 0, 0), (-1, 0, 0, 0)))
    s2 = zadd(z, zneg(zunit(3)))
    check("S0b (z - z^3)^2 = 2, so that r = (z - z^3)/2 is 1/sqrt(2)", zmul(s2, s2), (2, 0, 0, 0))
    check("S0c |z - z^3 - sqrt(2)| as a complex number", float(abs(zcomplex(s2) - np.sqrt(2))), 0.0, 1e-14)
    rng = np.random.default_rng(20261130)
    A = mzeros(5)
    B = mzeros(5)
    for i in range(4):
        A[i] = rng.integers(-3, 4, (5, 5)).astype(object)
        B[i] = rng.integers(-3, 4, (5, 5)).astype(object)
    err = float(np.max(np.abs(to_complex(mmul(A, B)) - to_complex(A) @ to_complex(B))))
    check("S0d exact matrix product against the complex product on a random pair, max deviation", err, 0.0, 1e-10)
    cA = charpoly_exact(A)
    ref = np.poly(to_complex(A))
    err = float(max(abs(zcomplex(cA[5 - k]) - ref[k]) for k in range(6)))
    check("S0e exact characteristic polynomial against numpy on a random 5 x 5 matrix, max deviation of the coefficients", err, 0.0, 1e-8)

    out("")
    out("S1. Example 9 of arXiv:2610.17137v1 (QUOTED: Eqs. (24), (26), (27) and U_F^10 = i I at N = 4)")
    N = 4
    V = exact_V(N)
    U_ref = f1.dense_UF(N)
    err = float(np.max(np.abs(to_complex(V) / 4.0 - U_ref)))
    check("S1a N = 4: exact matrix V/4 against dense_UF of the file of 24 November, max deviation", err, 0.0, 1e-13)
    cV = charpoly_exact(V)
    ok_div = all(all(v % (4 ** (16 - d)) == 0 for v in cV[d]) for d in range(17))
    check("S1b N = 4: the coefficient of x^d in det(x - V) is divisible by 4^(16 - d) for every d", ok_div, True)
    cU = [tuple(v // (4 ** (16 - d)) for v in cV[d]) for d in range(17)]
    f24 = pol(16, {16: (1, 0, 0, 0), 15: zunit(1), 11: zunit(1), 10: zunit(2), 6: zneg(zunit(2)),
                   5: zneg(zunit(3)), 1: zneg(zunit(3)), 0: (1, 0, 0, 0)})
    out("      recorded: exact characteristic polynomial of U_F, N = 4: " + pol_str(cU))
    check("S1c N = 4: the exact characteristic polynomial of U_F equals Eq. (24): x^16 + z x^15 + z x^11 + z^2 x^10 - z^2 x^6 - z^3 x^5 - z^3 x + 1",
          cU == f24, True)
    ev = np.linalg.eigvals(U_ref)
    num = np.poly(ev)
    err = float(max(abs(num[16 - d] - zcomplex(f24[d])) for d in range(17)))
    check("S1d N = 4: numpy characteristic polynomial of the dense reference against Eq. (24), max deviation of the coefficients", err, 0.0, 1e-9)
    g26 = pol(6, {6: (1, 0, 0, 0), 5: zunit(1), 1: zunit(1), 0: zunit(2)})
    s27 = pol(10, {10: (1, 0, 0, 0), 0: zneg(zunit(2))})
    check("S1e (x^10 - z^2) * (x^6 + z x^5 + z x + z^2) equals the polynomial of Eq. (24), exact", pol_mul(s27, g26) == f24, True)
    rem = pol_rem_monic(s27, g26)
    check("S1f x^6 + z x^5 + z x + z^2 divides x^10 - z^2 exactly (so x^10 - z^2 is the squarefree part and the sextic is gcd(f, f'), Eqs. (26), (27))",
          all(not any(a) for a in rem), True)
    distinct = []
    for e in ev:
        if all(abs(e - d) > 1e-8 for d in distinct):
            distinct.append(e)
    err = float(max(abs(e ** 10 - 1j) for e in ev))
    check("S1g N = 4: number of distinct eigenvalues of the dense reference (d_sf of the source)", len(distinct), 10)
    check("S1h N = 4: every eigenvalue is a tenth root of i, max deviation of lambda^10 from i", err, 0.0, 1e-10)

    def period_and_phase(N, nmax):
        V = exact_V(N)
        Pw = V
        for n in range(1, nmax + 1):
            c = scalar_of(Pw)
            if c is not None:
                # tau = c * r^(N n), r = (z - z^3)/2, (z - z^3)^2 = 2
                e = N * n
                if e % 2 == 0:
                    num, den = c, 2 ** (e // 2)
                else:
                    num, den = zmul(c, s2), 2 ** ((e + 1) // 2)
                assert all(v % den == 0 for v in num)
                tau = tuple(v // den for v in num)
                k = [j for j in range(8) if zunit(j) == tau]
                return n, (k[0] if k else None)
            Pw = mmul(Pw, V)
        return None, None

    n4, k4 = period_and_phase(4, 60)
    check("S1i N = 4, exact: least n with U_F^n a multiple of the identity, and the exponent k of the phase z^k (source: n_rec = 10, U_F^10 = zeta_4 I = i I, that is k = 2)",
          (n4, k4), (10, 2))
    rec = {}
    for N in (2, 3, 4, 5, 6):
        t1 = time.time()
        rec[N] = period_and_phase(N, 60)
        out("      recorded: N = %d  exact T_rec = %s  U_F^T_rec = z^%s * identity, z = exp(2 pi i/8)   (%.1f s)"
            % (N, rec[N][0], rec[N][1], time.time() - t1))
    check("S1j N = 2 to 6, exact with the global phase kept: the periods equal the published 8, 12, 10, 48, 18",
          [rec[N][0] for N in (2, 3, 4, 5, 6)], [f1.QUOTED[N] for N in (2, 3, 4, 5, 6)])
    check("S1k N = 2 to 6: the phase at recurrence is an eighth root of unity in every case", all(rec[N][1] is not None for N in rec), True)

    out("")
    out("S2. The automaton T_f of arXiv:1806.08780v3 on a ring (QUOTED: Eqs. (5), (6), (8), (20), Section 5.1, Appendix D)")
    CS = list(range(2, 131))
    same = sum(np.array_equal(tf_matrix_ring(C), fr.ring_matrix(C)) for C in CS)
    check("S2a matrix built from the two images of Eq. (20) equals ring_matrix(C) of facts3b_ring.py, circumferences 2 to 130", same, len(CS))
    ch = 0
    beta = 0
    for C in CS:
        M = tf_matrix_ring(C)
        T = trace_block(M, C)
        TT = np.block([[T, np.zeros_like(T)], [np.zeros_like(T), T]])
        lhs = matmul2f(M, M)
        rhs = (matmul2f(TT, M) + np.eye(2 * C, dtype=np.uint8)) % 2
        ch += np.array_equal(lhs, rhs)
        if C >= 3:
            want = np.zeros(C, dtype=np.uint8)
            want[[0, 1, C - 1]] = 1                    # 1 + u + 1/u applied to the monomial 1
            beta += np.array_equal(T[:, 0], want)
    check("S2b t^2 = Tr(t) t + 1 (their Eq. (8)) holds for the matrix of T_f, circumferences 2 to 130", ch, len(CS))
    check("S2c Tr(t) = 1 + u + 1/u for T_f, so the constant term is 1 and the trace is neither 0, 1 nor u^c + u^-c: fractal class; circumferences 3 to 130", beta, len(CS) - 1)
    pw = [2 ** k for k in range(1, 8)]
    orders = [fr.order_matrix(fr.ring_matrix(C), C)[0] for C in pw]
    check("S2d order of T_f at the circumferences 2, 4, ..., 128 (Appendix D with constant term 1: 3N/2; Table 1 has the first five)",
          orders, [3 * C // 2 for C in pw])
    gl = [order_by_powers(tg_matrix_ring(C), 4 * C) for C in range(2, 65)]
    check("S2e control of the convention, glider automaton of Eq. (6): order N for even N and 2N for odd N (their Section 5.1), circumferences 2 to 64",
          gl, [C if C % 2 == 0 else 2 * C for C in range(2, 65)])
    tg = tg_matrix_ring(7)
    Tg = trace_block(tg, 7)
    want = np.zeros(7, dtype=np.uint8)
    want[[1, 6]] = 1
    check("S2f control: the trace of the glider matrix is u + 1/u (their Eq. (7)), circumference 7", bool(np.array_equal(Tg[:, 0], want)), True)
    per = []
    for C in range(2, 21):
        I = np.eye(C, dtype=np.uint8)
        Z = np.zeros((C, C), dtype=np.uint8)
        per.append((order_by_powers(np.block([[Z, I], [I, Z]]), 10), order_by_powers(np.block([[I, I], [I, Z]]), 10)))
    check("S2g control, periodic class: trace a = 0 or 1 gives the period a + 2 at every circumference 2 to 20 (their Section 5.1)",
          sorted(set(per)), [(2, 3)])

    out("")
    out("S3. The open chain as T_f with open ends")
    NS = list(range(2, 129))
    eq = sum(np.array_equal(f1.symplectic_matrix(f1.tableau_step(N)), tf_matrix_path(N)) for N in NS)
    check("S3a matrix over F_2 of one Floquet step (A -> U_F A U_F^-1) equals Eq. (20) with the outside neighbours dropped, N = 2 to 128", eq, len(NS))
    dev = 0.0
    for N in (4, 5):
        U = f1.dense_UF(N)
        C = f1.tableau_step(N)
        for img, gen in zip(C.imgX + C.imgZ, [(1 << j, 0, 0) for j in range(N)] + [(0, 1 << j, 0) for j in range(N)]):
            D = U @ f1.dense_pauli(N, gen) @ U.conj().T - f1.dense_pauli(N, img)
            dev = max(dev, float(np.max(np.abs(D))))
    check("S3b dense reference, N = 4 and 5: U_F p U_F^-1 equals the tableau image with its sign for all generators, max deviation", dev, 0.0, 1e-12)
    bulk, left, right = set(), set(), set()
    for N in range(4, 41):
        C = f1.tableau_step(N)
        for j in range(N):
            sx = signed_string(C.imgX[j], N)[0]
            sz = signed_string(C.imgZ[j], N)[0]
            (left if j == 0 else right if j == N - 1 else bulk).add((sx, sz))
    C = f1.tableau_step(6)
    for j in (0, 1, 2, 5):
        sx, tx = signed_string(C.imgX[j], 6)
        sz, tz = signed_string(C.imgZ[j], 6)
        out("      recorded: N = 6   X%d -> %s %s      Z%d -> %s %s" % (j + 1, sx, tx, j + 1, sz, tz))
    out("      recorded: signs (image of X_j, image of Z_j) for N = 4 to 40: bulk %s, first site %s, last site %s"
        % (sorted(bulk), sorted(left), sorted(right)))
    check("S3c the pair of signs is the same at every bulk site, N = 4 to 40 (number of distinct pairs)", len(bulk), 1)
    check("S3d the pair of signs at the first site and at the last site (number of distinct pairs at each end)", (len(left), len(right)), (1, 1))

    out("")
    out("S4. Pred-11: recurrence on the ring modulo shifts")
    L = {C: fr.order_matrix(fr.ring_matrix(C), C)[0] for C in CS}
    BF = 4000
    small = [C for C in CS if L[C] <= BF]
    first = {}
    for C in small:
        M = tf_matrix_ring(C)
        P = M.copy()
        for n in range(1, L[C] + 1):
            d = shift_of(P, C)
            if d is not None:
                first[C] = (n, d)
                break
            P = matmul2f(P, M)
    good = sum(first.get(C) == (L[C], 0) for C in small)
    out("      recorded: %d circumferences in 2 to 130 have order at most %d; the largest of them is %d" % (len(small), BF, max(small)))
    check("S4a reference, all powers n = 1 to L(C) tested against all shifts u^d: the first power that is a shift is n = L(C) with d = 0 (circumferences with L at most %d)" % BF,
          good, len(small))
    even = [C for C in CS if C % 2 == 0 and L[C] % 2 == 0]
    half = {C: matpow2f(tf_matrix_ring(C), L[C] // 2) for C in even}
    hits = [C for C in even if np.array_equal(half[C], shift2(C, C // 2))]
    check("S4b Pred-11(a): even circumferences 2 to 130 with even order (the only candidates, n = L/2 and d = C/2) at which M^(L/2) = u^(C/2); number of candidates %d" % len(even),
          hits, [])
    check("S4c the even circumferences with odd order", [C for C in CS if C % 2 == 0 and L[C] % 2 == 1], [2])
    okb = []
    for w in range(2, 8):
        C = 2 ** w
        S = (shift2(C, 0) + shift2(C, C // 4) + shift2(C, -(C // 4))) % 2
        okb.append(bool(np.array_equal(half[C], S)))
    check("S4d Pred-11(b): M^(L/2) = (1 + u^(C/4) + u^(-C/4)) * identity at C = 4, 8, 16, 32, 64, 128", okb, [True] * 6)

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3g_model_gate_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
