#!/usr/bin/env python3
"""
facts3_t3_pred.py   (topic T3; quantum-emergence session, 30 November 2026)

Tests of the dated predictions Pred-1, Pred-2, Pred-3 (board entry 1, 24 November 2026) and of
Pred-9 (predictions_T3_2026-11-30.md) for the kicked Ising open chain of arXiv:2610.17137 at
J = g = h = b_1 = b_N = pi/4.

Quantities.  P(N): order of the F_2 matrix M of one Floquet step (symplectic period).
T_rec(N): least n with U_F^n proportional to the identity.  R(N): the Pauli string with
U_F^P = phase * R.  Q: product of Y_j over the sites j not divisible by 3 (sites from 1).

Three code paths.
  A  matrix path: a multiple E of the order is found and verified (M^E = 1), then prime factors
     are removed while the power stays the identity.  The result is the exact order because E is
     completely factored into primes below the bound of the deterministic Miller-Rabin test.
     Products through BLAS in floating point; exact, since every entry of a product of two 0/1
     matrices of size 2N is an integer at most 2N.  Gated against the integer product (S0a).
  B  tableau path: Clifford maps with exact phases (clifford.py).  C^P has identity bits and
     C^(P/p) has not, for every prime p dividing P: this fixes the order without path A.
     The phases of C^P give R and T_rec.
  C  brute force: every generator is stepped with a bit-parallel rule with phases until it
     returns; lcm of the return times.  Only for sizes with T_rec at most BF_MAX.
The closed form is candidate_P of facts1_ki_recurrence.py, the unchanged file of 24 November.

Usage:  python3 facts3_t3_pred.py [NMAX] [WORKERS]      (defaults 128 and 2)
Output: printed and written to facts3_t3_pred_out.txt; the table also to facts3_table.json.
"""
import hashlib
import json
import os
import re
import sys
import time
from functools import lru_cache
from math import gcd

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool

import facts1_ki_recurrence as f1
from clifford import Clifford, factorint, factor_2pow_minus_1, mult_order

f1.lam_order_for_divisor = lru_cache(maxsize=None)(f1.lam_order_for_divisor)   # cache only; the function is unchanged

HERE = os.path.dirname(os.path.abspath(__file__))
BF_MAX = 100000
MR_BOUND = 3317044064679887385961981      # Miller-Rabin with the first 13 prime bases is deterministic below this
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


# ------------------------------------------------------------------ path A

def matmul2f(A, B):
    return (np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) & 1).astype(np.uint8)


def matpow2f(M, e):
    R = np.eye(M.shape[0], dtype=np.uint8)
    B = M.copy()
    while e:
        if e & 1:
            R = matmul2f(R, B)
        e >>= 1
        if e:
            B = matmul2f(B, B)
    return R


def is_eye(M):
    return bool(np.array_equal(M, np.eye(M.shape[0], dtype=np.uint8)))


def step_matrix(N):
    """M = [[1 + A, 1], [1, 0]] read off the tableau of one step (not assumed)."""
    return f1.symplectic_matrix(f1.tableau_step(N))


def order_path_A(M, N):
    """Exact order of M.  Returns (order, E, factorisation of E)."""
    q = N + 1
    while q % 2 == 0:
        q //= 2
    kk = 1
    if q > 1:
        x = 2 % q
        while x not in (1, q - 1):
            x = x * 2 % q
            kk += 1
    fac = dict(factor_2pow_minus_1(2 * kk))
    odd = (1 << (2 * kk)) - 1
    B = matpow2f(M, odd)
    s = 0
    while not is_eye(B):
        B = matmul2f(B, B)
        s += 1
        if s > 4 * N.bit_length() + 8:
            return None, None, None
    E = odd << s
    if s:
        fac[2] = fac.get(2, 0) + s
    chk = 1
    for p, e in fac.items():
        chk *= p ** e
    assert chk == E
    order = E
    for p in sorted(fac):
        while order % p == 0 and is_eye(matpow2f(M, order // p)):
            order //= p
    return order, E, fac


# ------------------------------------------------------------------ path C

def bit_step(x, z, k, mb, me):
    """One Floquet step on the Pauli i^k prod_j X_j^x_j Z_j^z_j (bit j = site j).
    Ising layer: bonds exp(-i pi/4 Z_a Z_b), fields exp(-i pi/4 Z_j) on all sites and once more on
    the two end sites; then the kick exp(-i pi/4 Y_j) on all sites."""
    xs = x >> 1
    k += (x & mb).bit_count() + (xs & mb).bit_count() + 2 * (x & xs & mb).bit_count()
    d = (x ^ xs) & mb
    z ^= d ^ (d << 1)
    k += x.bit_count()
    z ^= x
    xe = x & me
    k += xe.bit_count()
    z ^= xe
    k += 2 * (x.bit_count() + (x & z).bit_count())
    return z, x, k & 3


def brute_force(N, limit):
    """(lcm of the return times of the bits, lcm of the return times with phases) over the 2N generators."""
    mb = (1 << (N - 1)) - 1
    me = 1 | (1 << (N - 1))
    Pb = T = 1
    for j in range(N):
        for g in ((1 << j, 0, 0), (0, 1 << j, 0)):
            x, z, k = g
            n = 0
            nb = None
            while True:
                x, z, k = bit_step(x, z, k, mb, me)
                n += 1
                if x == g[0] and z == g[1]:
                    if nb is None:
                        nb = n
                    if k == 0:
                        break
                if n > limit:
                    return None, None
            Pb = lcm(Pb, nb)
            T = lcm(T, n)
    return Pb, T


# ------------------------------------------------------------------ one size

def vec_u(N):
    """Bits of the sites j (from 1) not divisible by 3."""
    return sum(1 << (j - 1) for j in range(1, N + 1) if j % 3)


def one_size(N):
    t0 = time.time()
    C = f1.tableau_step(N)
    M = f1.symplectic_matrix(C)
    P, E, facE = order_path_A(M, N)
    rec = {"N": N, "P": P}
    q, v = N + 1, 0
    while q % 2 == 0:
        q //= 2
        v += 1
    rec["v"], rec["q"] = v, q
    rec["maxprime_E"] = max(facE)
    rec["E_bits"] = E.bit_length()
    facP = factorint(P)
    rec["facP"] = {str(p): e for p, e in sorted(facP.items())}
    tA = time.time()
    # path B
    CP = C.power(P)
    rec["B_bits_identity"] = CP.is_identity_bits()
    rec["B_minimal"] = all(not C.power(P // p).is_identity_bits() for p in facP)
    rx = sum(1 << j for j in range(N) if CP.imgZ[j][2] == 2)      # R anticommutes with Z_j: R has X_j
    rz = sum(1 << j for j in range(N) if CP.imgX[j][2] == 2)      # R anticommutes with X_j: R has Z_j
    rec["phases_even"] = all(CP.imgX[j][2] in (0, 2) and CP.imgZ[j][2] in (0, 2) for j in range(N))
    rec["R"] = [rx, rz]
    T = P if (rx == 0 and rz == 0) else 2 * P
    rec["T"] = T
    rec["B_square_identity"] = CP.after(CP).is_identity()
    u = vec_u(N)
    Qp = (u, u, u.bit_count() % 4)                                # product of Y on the sites of u
    img = C.apply(Qp)
    rec["Q_image"] = "+Q" if img == Qp else ("-Q" if img == (u, u, (Qp[2] + 2) % 4) else "other")
    rec["R_is_Q"] = (rx == u and rz == u)
    rec["R_is_I"] = (rx == 0 and rz == 0)
    tB = time.time()
    # closed form (unchanged function of 24 November)
    rec["closed_form"] = f1.candidate_P(N)
    tF = time.time()
    # path C
    if T <= BF_MAX:
        Pb, Tb = brute_force(N, BF_MAX + 1)
        rec["bf"] = [Pb, Tb]
    else:
        rec["bf"] = None
    rec["times"] = [round(tA - t0, 1), round(tB - tA, 1), round(tF - tB, 1), round(time.time() - tF, 1)]
    return rec


# ------------------------------------------------------------------ gates of the implementation

def S0():
    out("S0  gates of the implementation")
    rng = np.random.default_rng(20261130)
    bad = cases = 0
    for n in (4, 16, 64, 130, 256):
        for _ in range(5):
            A = rng.integers(0, 2, (n, n), dtype=np.uint8)
            B = rng.integers(0, 2, (n, n), dtype=np.uint8)
            cases += 1
            bad += not np.array_equal(matmul2f(A, B), f1.matmul2(A, B))
    for N in (2, 7, 33, 64, 100, 128):
        M = step_matrix(N)
        for e in (1, 2, 3, 17, 1000, 123457):
            cases += 1
            bad += not np.array_equal(matpow2f(M, e), f1.matpow2(M, e))
    check(f"S0a product through BLAS = integer product (random matrices and powers of M); {cases} cases; mismatches", bad, 0)
    bad = cases = 0
    for N in range(2, 131):
        M = step_matrix(N)
        A = np.zeros((N, N), dtype=np.uint8)
        for j in range(N - 1):
            A[j, j + 1] = A[j + 1, j] = 1
        I = np.eye(N, dtype=np.uint8)
        target = np.block([[(I + A) % 2, I], [I, np.zeros((N, N), dtype=np.uint8)]])
        cases += 1
        bad += not np.array_equal(M, target)
    check(f"S0b matrix of one step = [[1 + A, 1], [1, 0]], N = 2..130; {cases} sizes; mismatches", bad, 0)
    import random
    rnd = random.Random(20261130)
    bad = cases = 0
    for N in (2, 3, 4, 5, 8, 16, 33, 64, 65, 100, 127, 128):
        C = f1.tableau_step(N)
        mb = (1 << (N - 1)) - 1
        me = 1 | (1 << (N - 1))
        paulis = [(1 << j, 0, 0) for j in range(N)] + [(0, 1 << j, 0) for j in range(N)]
        paulis += [(rnd.getrandbits(N), rnd.getrandbits(N), rnd.randrange(4)) for _ in range(300)]
        for p in paulis:
            cases += 1
            bad += (bit_step(p[0], p[1], p[2], mb, me) != C.apply(p))
    check(f"S0c bit-parallel step with phases = tableau of one step, generators and random Paulis, 12 sizes; {cases} cases; mismatches", bad, 0)
    # the tableau itself against dense matrices (repeats S2b of facts1 through its own functions)
    ok = True
    for N in range(2, 7):
        U = f1.dense_UF(N)
        C = f1.tableau_step(N)
        ok &= C.check_symplectic()
        for j in range(N):
            for gen, img in (((1 << j, 0, 0), C.imgX[j]), ((0, 1 << j, 0), C.imgZ[j])):
                lhs = U @ f1.dense_pauli(N, gen) @ U.conj().T
                ok &= bool(np.allclose(lhs, f1.dense_pauli(N, img), atol=1e-10))
    check("S0d tableau of one step = dense conjugation by U_F on every generator, N = 2..6", ok, True)
    ref = {N: f1.dense_trec(f1.dense_UF(N)) for N in range(2, 11)}
    check("S0e dense T_rec, N = 2..10, against the values quoted from arXiv:2610.17137v1", [ref[N] for N in range(2, 11)], [f1.QUOTED[N] for N in range(2, 11)])
    bf = [brute_force(N, 10 ** 6)[1] for N in range(2, 11)]
    check("S0f brute force with phases (path C), N = 2..10, against the same values", bf, [f1.QUOTED[N] for N in range(2, 11)])


def read_record():
    rec = {}
    pat = re.compile(r"^\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+P = (\d+)\s+T_rec = (\d+)")
    for line in open(os.path.join(HERE, "facts1_out.txt")):
        m = pat.match(line)
        if m:
            rec[int(m.group(1))] = (int(m.group(5)), int(m.group(6)))
    return rec


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    md5 = hashlib.md5(open(os.path.join(HERE, "facts1_ki_recurrence.py"), "rb").read()).hexdigest()
    out(f"facts3_t3_pred.py   python {sys.version.split()[0]}   numpy {np.__version__}   NMAX = {NMAX}   workers = {workers}")
    out(f"closed form: candidate_P of facts1_ki_recurrence.py, md5 {md5}")
    out()
    S0()
    out()
    sizes = list(range(2, NMAX + 1))
    order = sorted(sizes, key=lambda n: -n)
    with Pool(workers) as pool:
        table = {}
        for rec in pool.imap_unordered(one_size, order, chunksize=1):
            table[rec["N"]] = rec
            print(f"    done N = {rec['N']}  P = {rec['P']}  times {rec['times']}  [{time.time() - t0:.0f} s]", flush=True)
    json.dump({str(n): table[n] for n in sorted(table)}, open(os.path.join(HERE, "facts3_table.json"), "w"), indent=0)

    out("S1  table: N, v, q, P, T_rec, T_rec/P, R, factorisation of P")
    for N in sizes:
        r = table[N]
        fstr = " * ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in r["facP"].items())
        Rs = "Q" if r["R_is_Q"] else ("1" if r["R_is_I"] else "other")
        out(f"    {N:4d} {r['v']:2d} {r['q']:4d}  P = {r['P']}  T_rec = {r['T']}  ratio {r['T'] // r['P']}  R = {Rs}  [{fstr}]")
    out()

    old = read_record()
    lo = [N for N in sizes if N <= 64]
    hi = [N for N in sizes if N >= 65]
    out("S2  regression on N = 2..64 against the record of 24 November (facts1_out.txt)")
    check(f"S2a sizes found in the record", len(old), 63)
    check("S2b P and T_rec of this run equal the record, N = 2..64; mismatches", sum((table[N]["P"], table[N]["T"]) != old.get(N) for N in lo), 0)
    out()
    out(f"S3  exactness of P and T_rec, N = 2..{NMAX}")
    check("S3a path B: C^P has identity bits; sizes where it has not", sum(not table[N]["B_bits_identity"] for N in sizes), 0)
    check("S3b path B: C^(P/p) has not identity bits for every prime p of P; sizes where minimality fails", sum(not table[N]["B_minimal"] for N in sizes), 0)
    check("S3c every prime in the factorisation of the verified multiple E is below the bound of the deterministic primality test; sizes where not", sum(table[N]["maxprime_E"] >= MR_BOUND for N in sizes), 0)
    out(f"      recorded: largest prime used {max(table[N]['maxprime_E'] for N in sizes)}; largest E has {max(table[N]['E_bits'] for N in sizes)} bits")
    check("S3d phases of C^P on the generators are signs, and (C^P)^2 is the identity with phases; sizes where not", sum(not (table[N]["phases_even"] and table[N]["B_square_identity"]) for N in sizes), 0)
    bfs = [N for N in sizes if table[N]["bf"] is not None]
    check(f"S3e brute force (path C) gives the same P and T_rec for the {len(bfs)} sizes with T_rec <= {BF_MAX}; mismatches", sum(tuple(table[N]["bf"]) != (table[N]["P"], table[N]["T"]) for N in bfs), 0)
    out(f"      recorded: of these, sizes in 65..{NMAX}: {[N for N in bfs if N >= 65]}")
    out()
    if hi:
        out(f"S4  the predictions of 24 November on N = 65..{NMAX}")
        bad = [(N, table[N]["closed_form"], table[N]["P"]) for N in hi if table[N]["closed_form"] != table[N]["P"]]
        check(f"S4a Pred-1: closed form = exact P for the {len(hi)} sizes N = 65..{NMAX}; mismatches", len(bad), 0)
        if bad:
            out("      mismatches (N, closed form, exact): " + repr(bad[:10]))
        check(f"S4b Pred-2: the sizes with T_rec = 2P are those with 3 | N + 1, N = 65..{NMAX}", [N for N in hi if table[N]["T"] == 2 * table[N]["P"]], [N for N in hi if (N + 1) % 3 == 0])
        check(f"S4c every T_rec is P or 2P; sizes where not", sum(table[N]["T"] not in (table[N]["P"], 2 * table[N]["P"]) for N in sizes), 0)
        if 127 in table:
            check("S4d Pred-3: T_rec(127)", table[127]["T"], 384)
        check("S4e closed form = exact P also on N = 2..64 (repeat of 24 November); mismatches", sum(table[N]["closed_form"] != table[N]["P"] for N in lo), 0)
    out()
    out(f"S5  Pred-9 (30 November): the Pauli R with U_F^P = phase * R, N = 2..{NMAX}")
    three = [N for N in sizes if (N + 1) % 3 == 0]
    rest = [N for N in sizes if (N + 1) % 3]
    check(f"S5a R = Q for the {len(three)} sizes with 3 | N + 1; sizes where not", sum(not table[N]["R_is_Q"] for N in three), 0)
    check(f"S5b R = identity for the {len(rest)} other sizes; sizes where not", sum(not table[N]["R_is_I"] for N in rest), 0)
    check("S5c U_F Q U_F^-1 = +Q for the sizes with 3 | N + 1; sizes where not", sum(table[N]["Q_image"] != "+Q" for N in three), 0)
    out()
    out("S6  recorded (not checks)")
    big = max(sizes, key=lambda n: table[n]["T"])
    out(f"      largest T_rec in N = 2..{NMAX}: N = {big}, T_rec = {table[big]['T']}")
    pw = [N for N in sizes if table[N]["q"] == 1]
    out(f"      sizes N + 1 = 2^v: {[(N, table[N]['T']) for N in pw]}  (3(N + 1): {[3 * (N + 1) for N in pw]})")
    short = sorted(hi, key=lambda n: table[n]["T"])[:12]
    out(f"      the twelve shortest recurrences in 65..{NMAX}: {[(N, table[N]['T']) for N in short]}")
    out()
    out(f"SUMMARY: {NPASS} PASS, {NWARN} WARN, {NFAIL} FAIL   [{time.time() - t0:.0f} s]")
    with open(os.path.join(HERE, "facts3_t3_pred_out.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
