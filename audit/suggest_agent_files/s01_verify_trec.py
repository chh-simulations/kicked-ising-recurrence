"""
Independent check of the central statements of the manuscript.

(1) Dense: T_rec(N) for N=2..9 by multiplying dense unitaries until U^n is a multiple of 1; also the phase.
(2) Tableau with exact signs: T_rec(N) for N=2..41 without using the manuscript's formulas:
    order P of the matrix found by brute-force iteration of the linear map on all basis vectors
    (no theory), then signs of U^P decide between P and 2P.  Compared with Table 1 of the manuscript.
(3) Ring: L(C) and the recurrence period for C=3..49, compared with Table 2.
"""
import sys
import numpy as np
from lib_cliff import *

TABLE1 = {2: 8, 3: 12, 4: 10, 5: 48, 6: 18, 7: 24, 8: 56, 9: 60, 10: 62, 11: 96, 12: 126, 13: 36, 14: 680, 15: 48,
          16: 510, 17: 336, 18: 1026, 19: 120, 20: 4680, 21: 372, 22: 4094, 23: 192, 24: 2050, 25: 252, 26: 4088,
          27: 72, 28: 6554, 29: 4080, 30: 682, 31: 96, 32: 8184, 33: 1020, 34: 8190, 35: 672, 36: 7182, 37: 2052,
          38: 32760, 39: 240, 40: 2097150, 41: 9360}
TABLE2 = {2: 3, 3: 6, 4: 6, 5: 15, 6: 12, 7: 9, 8: 12, 9: 42, 10: 30, 11: 93, 12: 24, 13: 63, 14: 18, 15: 510,
          16: 24, 17: 255, 18: 84, 19: 513, 20: 60, 21: 1170, 22: 186, 23: 6141, 24: 48, 25: 3075, 26: 126,
          27: 3066, 28: 36, 29: 9831, 30: 1020, 31: 1023, 32: 48, 33: 2046, 34: 510, 35: 4095, 36: 168, 37: 3591,
          38: 1026, 39: 8190, 40: 120, 41: 1048575, 42: 2340, 43: 16383, 44: 372, 45: 46410, 46: 12282,
          47: 25165821, 48: 96, 49: 2097153}

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def op(n, j, P):
    m = np.array([[1]], dtype=complex)
    for i in range(n):
        m = np.kron(m, P if i == j else I2)
    return m


def dense_UF(n, g=np.pi / 4, b1=np.pi / 4, bN=np.pi / 4, J=np.pi / 4, h=np.pi / 4, ring=False):
    dim = 2 ** n
    zs = [np.real(np.diag(op(n, j, Z))) for j in range(n)]
    H = np.zeros(dim)
    for j in range(n - 1):
        H += J * zs[j] * zs[j + 1]
    if ring:
        H += J * zs[n - 1] * zs[0]
    for j in range(n):
        H += g * zs[j]
    if not ring:
        H += b1 * zs[0] + bN * zs[n - 1]
    # U_h = prod exp(-i h Y_j) = kron of (cos h - i sin h Y)
    u1 = np.cos(h) * I2 - 1j * np.sin(h) * Y
    Uh = np.array([[1]], dtype=complex)
    for i in range(n):
        Uh = np.kron(Uh, u1)
    return Uh * np.exp(-1j * H)[None, :]


def dense_period(U, nmax=200000):
    dim = U.shape[0]
    V = np.eye(dim, dtype=complex)
    for n in range(1, nmax + 1):
        V = U @ V
        c = V[0, 0]
        if abs(abs(c) - 1) < 1e-9 and np.allclose(V, c * np.eye(dim), atol=1e-8):
            return n, c
    return None, None


def brute_order_matrix(step, nvec, vecs):
    """order of an invertible F2-linear map given as a python function on ints, by brute-force iteration.
       returns lcm of the orbit periods of the given basis vectors."""
    P = 1
    for v in vecs:
        w = step(v)
        k = 1
        while w != v:
            w = step(w)
            k += 1
        P = lcm(P, k)
    return P


def chain_step(n):
    mask = (1 << n) - 1
    def step(v):
        x = v & mask
        z = v >> n
        nx = (x ^ (x << 1) ^ (x >> 1) ^ z) & mask
        return nx | (x << n)
    return step


def ring_step(n):
    mask = (1 << n) - 1
    def step(v):
        x = v & mask
        z = v >> n
        l = ((x << 1) | (x >> (n - 1))) & mask
        r = ((x >> 1) | (x << (n - 1))) & mask
        nx = x ^ l ^ r ^ z
        return nx | (x << n)
    return step


if __name__ == "__main__":
    print("== (1) dense, chain of the manuscript")
    for n in range(2, 10):
        U = dense_UF(n)
        T, c = dense_period(U)
        print(f"N={n} dense T_rec={T} table={TABLE1[n]} phase={np.round(c, 6)} {'OK' if T == TABLE1[n] else 'MISMATCH'}")
    print("== (1b) dense, ring of the manuscript")
    for n in range(3, 10):
        U = dense_UF(n, b1=0, bN=0, ring=True)
        T, c = dense_period(U)
        print(f"C={n} dense period={T} table L(C)={TABLE2[n]} phase={np.round(c, 6)} {'OK' if T == TABLE2[n] else 'MISMATCH'}")

    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 41
    print("== (2) tableau with signs, chain")
    bad = 0
    for n in range(2, nmax + 1):
        t = chain_paper(n)
        # the matrix read from the tableau agrees with the step function
        cols = t.matrix_cols()
        st = chain_step(n)
        assert all(cols[j] == st(1 << j) for j in range(2 * n)), "matrix differs from (x|z)->((1+A)x+z|x)"
        if n == 40:
            # brute force on all 80 basis vectors is slow in python; use two vectors and then verify with matrix power
            P = brute_order_matrix(st, 2 * n, [1, 1 << n])
            assert mat_pow_cols(cols, P) == mat_identity(2 * n)
        else:
            P = brute_order_matrix(st, 2 * n, [1 << j for j in range(2 * n)])
        tp = t.power(P)
        assert tp.is_identity_up_to_signs()
        T = P if tp.is_identity() else 2 * P
        if T == 2 * P:
            assert t.power(2 * P).is_identity()
        rx, rz = tp.residue()
        ok = (T == TABLE1.get(n, T))
        bad += (not ok)
        print(f"N={n} P={P} T_rec={T} table={TABLE1.get(n)} doubled={T == 2 * P} 3|N+1={(n + 1) % 3 == 0} residue x={bin(rx)[2:].zfill(n)[::-1]} z={bin(rz)[2:].zfill(n)[::-1]} {'OK' if ok else 'MISMATCH'}")
    print("chain mismatches:", bad)

    print("== (3) tableau with signs, ring")
    bad = 0
    for n in range(3, 50):
        if n in (41, 47, 49):
            vecs = [1, 1 << n]
        else:
            vecs = [1 << j for j in range(2 * n)]
        t = ring_paper(n)
        cols = t.matrix_cols()
        st = ring_step(n)
        assert all(cols[j] == st(1 << j) for j in range(2 * n))
        P = brute_order_matrix(st, 2 * n, vecs)
        assert mat_pow_cols(cols, P) == mat_identity(2 * n)
        tp = t.power(P)
        T = P if tp.is_identity() else 2 * P
        ok = (P == TABLE2[n] and T == P)
        bad += (not ok)
        print(f"C={n} L={P} period={T} table={TABLE2[n]} {'OK' if ok else 'MISMATCH'}")
    print("ring mismatches:", bad)
