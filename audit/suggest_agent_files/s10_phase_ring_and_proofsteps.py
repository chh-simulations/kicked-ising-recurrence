"""
(1) Ring: global phase gamma_C in U_C^{L(C)} = gamma_C, by the Gauss sum (open in time, periodic in space).
    U_C = omega^{-2C} (HS)^{(x)C} prod_{ring bonds} CZ.   Checked against dense for C=3..9 (values of s01).
    Compared with:  L even:  gamma_C = i^{-C L/2};   L odd: gamma_C = +- omega^{-C L}.
(2) Proof steps for the chain phase, on dense matrices for small N:
    (a) 3 does not divide N+1: tr(U^W) != 0 (W = T/2), gamma = (tr U^W / |tr U^W|)^2,
        and phase(tr V^W)^2 = i^{Q(w)} with Q(w) = W * c^T (3 + A) c = -W*|c| mod 4, c the solution of (1+A)c = 1.
    (b) 3 | N+1: tr(Q U^P) != 0 and gamma = (phase)^2.
"""
import sys, time
import numpy as np
from lib_gauss import grid_amplitude
from lib_cliff import *
from s01_verify_trec import dense_UF, dense_period, TABLE1, TABLE2, ring_step, brute_order_matrix

OM = np.exp(1j * np.pi / 4)

def gamma_ring(C, L):
    zero, e2, ew = grid_amplitude(C, L, edges=ring_edges(C))
    assert not zero and e2 == C * L
    return (ew - 2 * C * L) % 8

if __name__ == "__main__":
    dense_ref = {3: 6, 4: 0, 5: 1, 6: 0, 7: 5, 8: 0, 9: 6}   # exponents of omega from s01 (dense)
    print("== ring phases")
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for C in range(3, cmax + 1):
        L = TABLE2.get(C)
        if L is None:
            L = brute_order_matrix(ring_step(C), 2 * C, [1, 1 << C])
        if L > 60000:
            print(f"C={C} L={L} skipped"); continue
        g = gamma_ring(C, L)
        if C in dense_ref:
            assert dense_ref[C] == g, (C, g)
        if L % 2 == 0:
            pred = (-C * L) % 8          # i^{-CL/2} = omega^{-CL}
            tag = "L even: omega^{-CL}  " + ("OK" if pred == g else "MISMATCH")
        else:
            p1 = (-C * L) % 8
            tag = "L odd: +-omega^{-CL}: sign " + ("+" if g == p1 else "-" if g == (p1 + 4) % 8 else "MISMATCH")
        print(f"C={C} L={L} gamma=omega^{g}  {tag}", flush=True)

    print("== proof steps for the chain, dense")
    I2 = np.eye(2); Ym = np.array([[0, -1j], [1j, 0]])
    for N in range(2, 11):
        U = dense_UF(N)
        T = TABLE1[N]
        Tt, gam = dense_period(U)
        assert Tt == T
        W = T // 2
        UW = np.linalg.matrix_power(U, W)
        if (N + 1) % 3:
            tr = np.trace(UW)
            ph2 = (tr / abs(tr)) ** 2
            # all-ones solution on the path
            if N % 3 == 1:
                c = [1 if j % 3 == 0 else 0 for j in range(N)]       # sites 1,4,7,... (0-based 0,3,6)
            else:
                c = [1 if j % 3 == 1 else 0 for j in range(N)]       # sites 2,5,8,...
            assert all(((c[j - 1] if j > 0 else 0) + c[j] + (c[j + 1] if j < N - 1 else 0)) % 2 == 1 for j in range(N))
            kappa = sum(c)
            pred = 1j ** ((-W * (kappa + 2 * N + 1)) % 4)
            print(f"N={N} T={T} W={W}: |tr U^W|={abs(tr):.4f}  (tr/|tr|)^2={np.round(ph2, 6)}  gamma={np.round(gam, 6)}  formula={pred}  "
                  f"{'OK' if abs(ph2 - gam) < 1e-6 and abs(pred - gam) < 1e-6 else 'MISMATCH'}")
        else:
            # Q = product of Y over sites not divisible by 3 (1-based)
            Q = np.array([[1]], dtype=complex)
            for j in range(1, N + 1):
                Q = np.kron(Q, Ym if j % 3 else I2)
            tr = np.trace(Q @ UW)
            ph2 = (tr / abs(tr)) ** 2
            print(f"N={N} T={T} P=W={W}: |tr(Q U^P)|/2^N={abs(tr) / 2 ** N:.4f}  (phase)^2={np.round(ph2, 6)}  gamma={np.round(gam, 6)}  "
                  f"{'OK' if abs(ph2 - gam) < 1e-6 and abs(gam - 1) < 1e-6 else 'MISMATCH'}")
