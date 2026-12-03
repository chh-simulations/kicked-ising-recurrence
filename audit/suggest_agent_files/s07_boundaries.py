"""
All Clifford values of the longitudinal and boundary fields on the open chain (J = h = pi/4):
site angles m_j*pi/4 with m_1 = (g+b_1)/(pi/4), m_j = g/(pi/4) for 1<j<N, m_N = (g+b_N)/(pi/4).
Exact recurrence period by tableau with signs; order of the matrix by brute force.
Compared with: P(N) (chain of the manuscript), L(2N), L(2N+1) (ring orders, brute force), 2(N+1), 2N, 2N+1.
"""
import sys
from lib_cliff import *
from lib_period import *
from s01_verify_trec import ring_step, chain_step, brute_order_matrix

def L_ring(C):
    st = ring_step(C)
    return brute_order_matrix(st, 2 * C, [1 << j for j in range(2 * C)])

def P_chain_bf(N):
    st = chain_step(N)
    return brute_order_matrix(st, 2 * N, [1 << j for j in range(2 * N)])

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    Lc = {C: L_ring(C) for C in range(3, 2 * nmax + 2)}
    Pc = {N: P_chain_bf(N) for N in range(2, nmax + 1)}
    res = {}
    for N in range(2, nmax + 1):
        for g in range(4):
            for m1 in range(4):
                for mN in range(4):
                    m = [g] * N
                    m[0] = m1
                    m[N - 1] = mN
                    t = kicked_ising(N, chain_edges(N), m)
                    P, T, r = recurrence(t)
                    res[(N, g, m1, mN)] = (P, T, r)
    # ---- orders of the matrix by class
    print("== orders of the matrix by class (g mod 2, m1 mod 2, mN mod 2)")
    ok = True
    for N in range(2, nmax + 1):
        row = []
        for gp in (1, 0):
            for (a, b) in ((0, 0), (1, 1), (0, 1)):
                Ps = {res[(N, g, m1, mN)][0] for g in range(4) for m1 in range(4) for mN in range(4)
                      if g % 2 == gp and m1 % 2 == a and mN % 2 == b}
                assert len(Ps) == 1
                row.append(Ps.pop())
        P_DD, P_NN, P_DN, S_DD, S_NN, S_DN = row
        pred_DN = lcm(3, P_DN) == Lc[2 * N + 1]
        chk = (P_DD == Pc[N], P_NN == Lc[2 * N], pred_DN, S_DD == 2 * (N + 1), S_NN == 2 * N, S_DN == 2 * N + 1)
        ok &= all(chk)
        print(f"N={N}: g odd: [ends even,even]={P_DD} (P(N)={Pc[N]})  [odd,odd]={P_NN} (L(2N)={Lc[2*N]})  [even,odd]={P_DN} (L(2N+1)={Lc[2*N+1]})"
              f" | g even: [odd,odd]={S_DD} [even,even]={S_NN} [mixed]={S_DN}   checks={chk}")
    print("all order relations hold:", ok)
    # ---- doubling by the signs
    print("== doubling by the signs: list of N with T = 2P, for each (g, m1, mN) mod 4")
    for g in range(4):
        for m1 in range(4):
            for mN in range(m1, 4):
                dbl = [N for N in range(2, nmax + 1) if res[(N, g, m1, mN)][1] == 2 * res[(N, g, m1, mN)][0]]
                print(f"g={g} m1={m1} mN={mN}: doubled at N = {dbl}")
