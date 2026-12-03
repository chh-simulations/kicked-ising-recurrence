"""Miscellaneous checks.
(a) dense check of an odd recurrence period: N=2, g=pi/4, b_1=0, b_N=pi/4  (period 5 predicted by the tableau).
(b) mirror at half period for g=0 or pi/2 (b=pi/4): is M_0^{N+1} the reflection j -> N+1-j ?  and U^{N+1} = phase*Pauli*reflection ?
(c) for the manuscript's chain: the matrix M^W (W = T_rec/2): is it a permutation/reflection? (no)
(d) free ends, g=pi/4, b=0: T = L(2N) * (2 if 3|N), larger N via polynomial orders is done in s10.
"""
import numpy as np
from lib_cliff import *
from lib_period import *
from s01_verify_trec import dense_UF, dense_period

print("(a) dense N=2, g=pi/4, b1=0, bN=pi/4:", dense_period(dense_UF(2, b1=0.0, bN=np.pi/4)))
print("    dense N=3, g=pi/4, b1=0, bN=pi/4:", dense_period(dense_UF(3, b1=0.0, bN=np.pi/4)))
print("    dense N=4, g=pi/4, b1=b_N=0     :", dense_period(dense_UF(4, b1=0.0, bN=0.0)))
print("    dense N=3, g=pi/4, b1=b_N=0     :", dense_period(dense_UF(3, b1=0.0, bN=0.0)))
print("    dense N=6, g=pi/4, b1=b_N=0     :", dense_period(dense_UF(6, b1=0.0, bN=0.0)))

def reflect_bits(v, n):
    r = 0
    for j in range(n):
        if v >> j & 1:
            r |= 1 << (n - 1 - j)
    return r

print("(b) mirror for g in {0, pi/2}, b = pi/4:")
for N in range(2, 25):
    for g in (0, 2):
        m = [g] * N; m[0] = g + 1; m[N - 1] = g + 1
        t = kicked_ising(N, chain_edges(N), m)
        th = t.power(N + 1)
        okmat = all(th.X[j][1:] == (1 << (N - 1 - j), 0) and th.Z[j][1:] == (0, 1 << (N - 1 - j)) for j in range(N))
        # signs: which X_j, Z_j pick a minus sign under U^{N+1} (relative to the reflected generator)
        sx = ''.join('-' if th.X[j][0] == 2 else '+' for j in range(N))
        sz = ''.join('-' if th.Z[j][0] == 2 else '+' for j in range(N))
        if N <= 9 or not okmat:
            print(f"   N={N} g={g}: matrix of U^(N+1) is the reflection: {okmat}; signs on X: {sx} on Z: {sz}")
        assert okmat
print("   mirror property holds for N=2..24")

print("(c) chain of the manuscript: is M^W a permutation matrix (W=T/2)?")
for N in (3, 4, 6, 7, 9, 10):
    t = chain_paper(N)
    P, T, r = recurrence(t)
    cols = mat_pow_cols(t.matrix_cols(), T // 2)
    isperm = all(pc(c) == 1 for c in cols)
    print(f"   N={N} T={T} W={T//2} M^W permutation: {isperm}; column weights {[pc(c) for c in cols[:N]]}")
