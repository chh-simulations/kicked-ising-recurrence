#!/usr/bin/env python3
"""
facts3b_ring.py   (topic T3; quantum-emergence session, 30 November 2026)

Pred-7 of predictions_T3_2026-11-30.md: the order L(C) of
    M_C = [[1 + u + 1/u, 1], [1, 0]]   over F_2[u]/(u^C - 1),
the ring version of the matrix of one Floquet step, for every circumference C = 2..CMAX.

Published numbers used as the gate.  Table 1 of Stephen, Nautrup, Bermejo-Vega, Eisert,
Raussendorf, Quantum 3, 142 (2019), arXiv:1806.08780: the period of the fractal automaton
T_f (T_f(X_i) = X_{i-1} Y_i X_{i+1}, T_f(Z_i) = X_i; signs ignored) on rings of circumference
2, 4, ..., 48.  QUOTED through an automated page reader on 30 November 2026; to be re-read from
the PDF before the values enter a paper.

Code paths.
  A  matrix path (as in facts3_t3_pred.py): verified multiple, removal of prime factors.
  C  brute force on vectors: every basis vector of F_2^(2C) is stepped with rotations of
     Python integers until it returns; lcm of the return times.  For orders up to BF_MAX.
  F  the formula of Pred-7, with o(d) from lam_order_for_divisor of facts1_ki_recurrence.py.

Usage: python3 facts3b_ring.py [CMAX]     (default 130)
"""
import json
import os
import sys
import time
from functools import lru_cache
from math import gcd

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import facts1_ki_recurrence as f1
from clifford import factor_2pow_minus_1
from facts3_t3_pred import matmul2f, matpow2f, is_eye, MR_BOUND

f1.lam_order_for_divisor = lru_cache(maxsize=None)(f1.lam_order_for_divisor)

HERE = os.path.dirname(os.path.abspath(__file__))
BF_MAX = 200000
QUOTED = {2: 3, 4: 6, 6: 12, 8: 12, 10: 30, 12: 24, 14: 18, 16: 24,
          18: 84, 20: 60, 22: 186, 24: 48, 26: 126, 28: 36, 30: 1020, 32: 48,
          34: 510, 36: 168, 38: 1026, 40: 120, 42: 2340, 44: 372, 46: 12282, 48: 96}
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


def lcm(a, b):
    return a * b // gcd(a, b)


def ring_matrix(C):
    """M_C as a 2C x 2C matrix over F_2; u acts as the cyclic shift.  For C = 1, 2 the sum u + 1/u is zero."""
    A = np.zeros((C, C), dtype=np.uint8)
    for i in range(C):
        A[i, (i + 1) % C] ^= 1
        A[i, (i - 1) % C] ^= 1
    I = np.eye(C, dtype=np.uint8)
    return np.block([[(I + A) % 2, I], [I, np.zeros((C, C), dtype=np.uint8)]])


def order_matrix(M, C):
    c = C
    while c % 2 == 0:
        c //= 2
    kk = 1
    if c > 1:
        x = 2 % c
        while x not in (1, c - 1):
            x = x * 2 % c
            kk += 1
    fac = dict(factor_2pow_minus_1(2 * kk))
    odd = (1 << (2 * kk)) - 1
    B = matpow2f(M, odd)
    s = 0
    while not is_eye(B):
        B = matmul2f(B, B)
        s += 1
        assert s < 4 * C.bit_length() + 8
    E = odd << s
    if s:
        fac[2] = fac.get(2, 0) + s
    order = E
    for p in sorted(fac):
        while order % p == 0 and is_eye(matpow2f(M, order // p)):
            order //= p
    return order, max(fac)


def order_bruteforce(C, limit):
    """lcm of the return times of the 2C basis vectors under (x, z) -> ((1 + A)x + z, x)."""
    full = (1 << C) - 1

    def rotl(x):
        return ((x << 1) | (x >> (C - 1))) & full

    def rotr(x):
        return ((x >> 1) | (x << (C - 1))) & full

    L = 1
    for j in range(C):
        for g in ((1 << j, 0), (0, 1 << j)):
            x, z = g
            n = 0
            while True:
                x, z = x ^ rotl(x) ^ rotr(x) ^ z, x
                n += 1
                if (x, z) == g:
                    break
                if n > limit:
                    return None
            L = lcm(L, n)
    return L


def o_of(d):
    r = 1
    for o in f1.lam_order_for_divisor(d):
        r = lcm(r, o)
    return r


def formula(C):
    """Pred-7."""
    c, w = C, 0
    while c % 2 == 0:
        c //= 2
        w += 1
    L = 3 * 2 ** max(w - 1, 0)
    if c % 3 == 0:
        L = lcm(L, 2 ** (w + 1))
    for d in range(5, c + 1, 2):
        if c % d == 0:
            L = lcm(L, 2 ** w * o_of(d))
    return L


def main():
    CMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 130
    t0 = time.time()
    out(f"facts3b_ring.py   python {sys.version.split()[0]}   numpy {np.__version__}   CMAX = {CMAX}")
    out()
    exact, bf, form, maxp = {}, {}, {}, 0
    for C in range(2, CMAX + 1):
        M = ring_matrix(C)
        exact[C], mp = order_matrix(M, C)
        maxp = max(maxp, mp)
        bf[C] = order_bruteforce(C, BF_MAX) if exact[C] <= BF_MAX else None
        form[C] = formula(C)
    out("S1  table: C, exact order, formula of Pred-7, value quoted from Quantum 3, 142 (Table 1) where there is one")
    for C in range(2, CMAX + 1):
        qs = f"   quoted {QUOTED[C]}" if C in QUOTED else ""
        out(f"    {C:4d}  exact {exact[C]}  formula {form[C]}{qs}")
    out()
    out("S2  exactness")
    done = [C for C in exact if bf[C] is not None]
    check(f"S2a brute force on vectors = matrix path for the {len(done)} circumferences with order <= {BF_MAX}; mismatches", sum(bf[C] != exact[C] for C in done), 0)
    check("S2b every prime used in the matrix path is below the bound of the deterministic primality test", maxp < MR_BOUND, True)
    out(f"      recorded: largest prime used {maxp}")
    out()
    out("S3  the published table (gate)")
    check("S3a exact order = the 24 values quoted from Table 1 of Quantum 3, 142 (C = 2, 4, ..., 48); mismatches", sum(exact[C] != QUOTED[C] for C in QUOTED), 0)
    check("S3b formula of Pred-7 = the same 24 values (compared by hand before the prediction was written); mismatches", sum(form[C] != QUOTED[C] for C in QUOTED), 0)
    out()
    out("S4  Pred-7")
    new = [C for C in range(2, CMAX + 1) if C not in QUOTED]
    bad = [(C, form[C], exact[C]) for C in new if form[C] != exact[C]]
    check(f"S4a formula = exact order on the {len(new)} circumferences without a published value (all odd C, and even C from 50); mismatches", len(bad), 0)
    if bad:
        out("      mismatches (C, formula, exact): " + repr(bad[:12]))
    pw = [C for C in range(2, CMAX + 1) if C & (C - 1) == 0]
    check("S4b for C = 2^k, k >= 1: order = 3C/2 (the case proved in Appendix D of Quantum 3, 142 for trace with constant term 1)", [exact[C] for C in pw], [3 * C // 2 for C in pw])
    path = os.path.join(HERE, "facts3_table.json")
    if os.path.exists(path):
        table = json.load(open(path))
        Ns = [N for N in range(2, CMAX // 2) if str(N) in table and 2 * (N + 1) <= CMAX]
        check(f"S4c consequence of the two formulas: L(2(N + 1)) = lcm(3, P(N)) for N = {Ns[0]}..{Ns[-1]} (P from facts3_table.json); mismatches",
              sum(exact[2 * (N + 1)] != lcm(3, table[str(N)]["P"]) for N in Ns), 0)
    else:
        out("      facts3_table.json not found: S4c skipped")
    out()
    out("S5  recorded (not checks)")
    big = max(exact, key=lambda c: exact[c])
    out(f"      largest order in C = 2..{CMAX}: C = {big}, order {exact[big]}")
    odd = [C for C in range(3, CMAX + 1, 2)]
    out(f"      odd circumferences 3..31: {[(C, exact[C]) for C in odd if C <= 31]}")
    out(f"      orders o(d) used, d = 5..33: {[(d, o_of(d)) for d in range(5, 35, 2)]}")
    out()
    out(f"SUMMARY: {NPASS} PASS, {NWARN} WARN, {NFAIL} FAIL   [{time.time() - t0:.0f} s]")
    with open(os.path.join(HERE, "facts3b_ring_out.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
