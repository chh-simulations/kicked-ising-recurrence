"""
Test of the general residue formula on random Clifford unitaries.

Claim: let U be Clifford with matrix M of order P, S = 1+M+...+M^{P-1}, U^P = gamma R.
Let e(f) be defined on fixed vectors f of M by U Q_f U^{-1} = (-1)^{e(f)} Q_f (Q_f Hermitian).
Then vec(R) = r is the unique vector with  <a, r> = <a, S a> + e(S a)  for all a.
Also checked: for even P, <a,Sa> = <a, M^{P/2} a>; for odd P, <a,Sa> = 0.
"""
import random, sys
from lib_cliff import *
from lib_period import *

def random_clifford(n, rnd, depth=None):
    t = Tab(n)
    depth = depth or rnd.randint(1, 6 * n)
    for _ in range(depth):
        while True:
            x = rnd.getrandbits(n); z = rnd.getrandbits(n)
            if x or z: break
        P = herm(x, z)
        if rnd.random() < 0.8:
            t.apply_rot(P)
        else:
            t.apply_pauli(P)
    return t

if __name__ == "__main__":
    rnd = random.Random(7)
    ntests = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    stats = {"tests": 0, "doubled": 0, "S_nonzero": 0, "maxP": 0}
    for it in range(ntests):
        n = rnd.randint(1, 7)
        t = random_clifford(n, rnd)
        cols = t.matrix_cols()
        try:
            P = matrix_order(cols, cap=20000)
        except RuntimeError:
            continue
        tp = t.power(P)
        r_true = tp.residue()
        r_form = residue_by_formula(t, P)
        assert r_true == r_form, (n, P, r_true, r_form)
        # the simplification of <a,Sa>
        S = sum_over_period_cols(cols, P)
        if P % 2 == 0:
            Mh = mat_pow_cols(cols, P // 2)
            for j in range(2 * n):
                a = rnd.getrandbits(2 * n)
                assert symp(a, mat_vec(S, a), n) == symp(a, mat_vec(Mh, a), n)
        else:
            for j in range(2 * n):
                a = rnd.getrandbits(2 * n)
                assert symp(a, mat_vec(S, a), n) == 0
        stats["tests"] += 1
        stats["doubled"] += (r_true != (0, 0))
        stats["S_nonzero"] += any(S)
        stats["maxP"] = max(stats["maxP"], P)
    print("general residue formula verified:", stats)
