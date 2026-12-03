"""
Global phase gamma(N) in U_F^{T_rec} = gamma * 1 for the chain of the manuscript.

U_F = omega^{-(2N+1)} V,  V = (HS)^{(x)N} prod_bonds CZ,  omega = exp(i pi/4).
<0|V^T|0> = 2^{-NT/2} * GaussSum( 1 + A(P_N box P_{T-1}) )   (Z4-valued form).

Tests:
 (a) eliminator against brute force on random small forms;
 (b) the identity U_F = omega^{-(2N+1)} V on dense matrices, N=2..6;
 (c) gamma from the Gauss sum against gamma from dense matrices, N=2..9;
then gamma(N) for larger N.
"""
import sys, random, time
import numpy as np
from lib_gauss import *
from lib_cliff import *
from s01_verify_trec import dense_UF, dense_period, TABLE1

OM = np.exp(1j * np.pi / 4)


def test_eliminator(ntests=3000, seed=1):
    rnd = random.Random(seed)
    for it in range(ntests):
        n = rnd.randint(1, 9)
        d = [rnd.randint(0, 3) for _ in range(n)]
        B = [[0] * n for _ in range(n)]
        p = rnd.random()
        for a in range(n):
            for b in range(a + 1, n):
                if rnd.random() < p:
                    B[a][b] = B[b][a] = 1
        ref = gauss_dense_bruteforce(d, B)
        zero, e2, ew = gauss_general(d, B)
        val = 0 if zero else (2 ** (e2 / 2)) * OM ** ew
        assert abs(val - ref) < 1e-6, (d, B, ref, val)
    return ntests


def dense_V(n):
    H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    S = np.diag([1, 1j])
    HS = H @ S
    W = np.array([[1]], dtype=complex)
    for _ in range(n):
        W = np.kron(W, HS)
    dim = 2 ** n
    cz = np.ones(dim, dtype=complex)
    for s in range(dim):
        bits = [(s >> (n - 1 - j)) & 1 for j in range(n)]
        e = sum(bits[j] * bits[j + 1] for j in range(n - 1))
        cz[s] = (-1) ** e
    return W * cz[None, :]


def gamma_chain(n, T):
    zero, e2, ew = grid_amplitude(n, T)
    assert not zero, "amplitude vanishes"
    assert e2 == n * T, ("modulus is not 1", e2, n * T)
    return (ew - (2 * n + 1) * T) % 8     # gamma = omega^this


if __name__ == "__main__":
    print("eliminator tests passed:", test_eliminator())
    for n in range(2, 7):
        U = dense_UF(n)
        V = dense_V(n)
        assert np.allclose(U, OM ** (-(2 * n + 1)) * V), n
    print("U_F = omega^{-(2N+1)} (HS)^N CZ : checked dense N=2..6")
    for n in range(2, 10):
        U = dense_UF(n)
        T, c = dense_period(U)
        g = gamma_chain(n, T)
        assert abs(OM ** g - c) < 1e-6, (n, g, c)
    print("gamma from Gauss sum = gamma dense: N=2..9")
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    for n in range(2, nmax + 1):
        T = TABLE1.get(n)
        if T is None or T > 40000:
            print(f"N={n} skipped (T={T})")
            continue
        t0 = time.time()
        g = gamma_chain(n, T)
        print(f"N={n} T={T} gamma=omega^{g} = i^{g // 2 if g % 2 == 0 else '?'}  [{time.time() - t0:.1f}s]", flush=True)
