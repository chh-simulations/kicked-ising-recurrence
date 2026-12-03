"""
Clifford kicked Ising model on other graphs:  U = prod_j exp(-i pi/4 Y_j) * exp(-i pi/4 [sum_edges ZZ + m sum_j Z_j]).
Exact period T by tableau with signs; order P of the matrix by brute force.
Checks:
 (i)  the matrix is [[A+D,1],[1,0]] with D_jj = (deg_j + m_j) mod 2;
 (ii) T in {P, 2P} and the residue agrees with the general residue formula;
 (iii) on vertex-transitive graphs with odd m: T = P.
"""
import sys, itertools
from lib_cliff import *
from lib_period import *

def adj_cols(n, edges):
    A = [0] * n
    for a, b in edges:
        A[a] ^= 1 << b
        A[b] ^= 1 << a
    return A

def check_matrix(t, n, edges, m):
    A = adj_cols(n, edges)
    deg = [pc(A[j]) for j in range(n)]
    cols = t.matrix_cols()
    for j in range(n):
        Bj = A[j] ^ (((deg[j] + m[j]) & 1) << j)
        assert cols[j] == (Bj | (1 << (n + j))), "X column"
        assert cols[n + j] == (1 << j), "Z column"

def complete(n): return [(a, b) for a in range(n) for b in range(a + 1, n)]
def star(n): return [(0, b) for b in range(1, n)]
def hypercube(d): return [(a, a ^ (1 << i)) for a in range(1 << d) for i in range(d) if a < a ^ (1 << i)]
def torus(p, q):
    e = set()
    for i in range(p):
        for j in range(q):
            a = i * q + j
            for b in (((i + 1) % p) * q + j, i * q + (j + 1) % q):
                if a != b: e.add((min(a, b), max(a, b)))
    return sorted(e)
def grid(p, q):
    e = []
    for i in range(p):
        for j in range(q):
            a = i * q + j
            if i + 1 < p: e.append((a, (i + 1) * q + j))
            if j + 1 < q: e.append((a, i * q + j + 1))
    return e
def bipartite(p, q): return [(a, p + b) for a in range(p) for b in range(q)]
def petersen():
    e = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return e

if __name__ == "__main__":
    fams = []
    for n in range(2, 13): fams.append((f"K_{n}", n, complete(n), True))
    for n in range(3, 10): fams.append((f"star_{n}", n, star(n), False))
    for d in range(2, 5): fams.append((f"Q_{d}", 1 << d, hypercube(d), True))
    for (p, q) in ((3, 3), (3, 4), (4, 4), (3, 5), (4, 5), (5, 5), (3, 6), (3, 7)):
        fams.append((f"torus_{p}x{q}", p * q, torus(p, q), True))
    for (p, q) in ((2, 2), (2, 3), (3, 3), (2, 4), (3, 4), (4, 4), (2, 5), (3, 5), (2, 6)):
        fams.append((f"grid_{p}x{q}", p * q, grid(p, q), False))
    for (p, q) in ((2, 3), (3, 3), (3, 4), (4, 4)): fams.append((f"K_{p},{q}", p + q, bipartite(p, q), p == q))
    fams.append(("Petersen", 10, petersen(), True))
    for name, n, edges, vt in fams:
        out = []
        for mm in range(4):
            m = [mm] * n
            t = kicked_ising(n, edges, m)
            check_matrix(t, n, edges, m)
            try:
                P, T, r = recurrence(t)
            except RuntimeError:
                out.append(f"m={mm}: order too large"); continue
            assert residue_by_formula(t, P) == r
            if vt and mm % 2 == 1:
                assert T == P, "vertex-transitive with odd field: doubling found"
            out.append(f"m={mm}: P={P} T={T}")
        print(f"{name:12s} " + " | ".join(out), flush=True)
