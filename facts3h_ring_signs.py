#!/usr/bin/env python3
"""
facts3h_ring_signs.py   (quantum-emergence session, topic T3, 30 November 2026)

Pred-12 of predictions_T3_entry2.md: the kicked Ising ring at the Clifford point, with the signs.

Ring model, C >= 3:  U_C = U_h exp(-i H),  H = (pi/4) (sum_j Z_j Z_(j+1) + sum_j Z_j), indices modulo C,
U_h = exp(-i (pi/4) sum_j Y_j).  It is the chain of arXiv:2610.17137 with the ends joined and no
boundary fields.  L(C) is the order of the ring matrix M_C over F_2 (statement C of the T3 board).

  S0  Gates: the tableau of one step against the dense unitary, C = 3, 4, 5, with and without a
      reversed field.
  S1  Pred-12(a): the matrix over F_2 of one step is the matrix of the automaton T_f, C = 3 to 130.
  S2  Pred-12(b): the recurrence period of the ring, signs included, is L(C).
      Reference: the dense unitary for C = 3 to 10.  Exact: tableau with phases for C = 3 to 130.
  S3  Pred-12(c): with the field reversed on one site the period is 2 L(C) when 3 divides C and L(C)
      otherwise.  Reference: dense, C = 3 to 8, every site.  Exact: tableau, C = 3 to 130 with the
      first site, and C = 3 to 12 with every site.
  S4  The step of the argument for (c): the sum S = 1 + M + ... + M^(L-1) over one period is zero
      when 3 does not divide C; when 3 divides C it has rank 2, its image is the fixed space of M,
      it is self-adjoint for the symplectic form, and S X_s is not zero for any site s.

Usage:  python3 facts3h_ring_signs.py [CMAX] [WORKERS]      (defaults 130 and 2)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol Z).  Output also in facts3h_ring_signs_out.txt.

Why the tableau decides the period.  The bits of the tableau of U^n are the matrix M_C^n, whose
order L(C) is fixed exactly by order_matrix of facts3b_ring.py.  So U^n is a multiple of the
identity only for n a multiple of L, and U^L is a Pauli string R up to a phase.  The tableau of U^L
with its phases is the identity map exactly when R is the identity; otherwise U^(2L) is a multiple
of the identity and the period is 2L.
"""
import os
import sys
import time
from math import pi
from multiprocessing import Pool

import numpy as np

import facts1_ki_recurrence as f1
import facts3b_ring as fr
from clifford import compose_all, conj_exp_Z, conj_exp_ZZ, conj_exp_Y
from facts3g_model_gate import tf_matrix_ring
from facts3c_structure import geometric_sum, rank2
from facts3_t3_pred import matmul2f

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


def ring_step(C, rev=None):
    """One step of the ring as an exact Clifford map; rev = site (from 0) with the field reversed.
    exp(+i pi/4 Z) equals exp(-i pi/4 Z)^3 up to a sign, hence three conjugations."""
    ising = [conj_exp_ZZ(C, j, (j + 1) % C) for j in range(C)]
    for j in range(C):
        ising += [conj_exp_Z(C, j)] * (3 if j == rev else 1)
    kick = [conj_exp_Y(C, j) for j in range(C)]
    return compose_all(ising + kick)                 # Ising acts first, then the kick


def dense_ring(C, rev=None):
    """U_C from the definition; site j is tensor factor j, as in facts1."""
    dim = 2 ** C
    s = np.empty((dim, C))
    for j in range(C):
        s[:, j] = 1 - 2 * ((np.arange(dim) >> (C - 1 - j)) & 1)
    g = np.ones(C)
    if rev is not None:
        g[rev] = -1.0
    E = (pi / 4) * (np.sum(s * np.roll(s, -1, axis=1), axis=1) + s @ g)
    ry = np.cos(pi / 4) * f1.I2 - 1j * np.sin(pi / 4) * f1.SY
    return f1.kron_all([ry] * C) @ np.diag(np.exp(-1j * E))


def order_L(C):
    return fr.order_matrix(fr.ring_matrix(C), C)[0]


def one_size(args):
    """Exact: (C, rev, L, 'L' or '2L' or 'bits differ', seconds)."""
    C, rev = args
    t = time.time()
    L = order_L(C)
    D = ring_step(C, rev).power(L)
    if not D.is_identity_bits():
        kind = "bits differ"
    elif D.is_identity():
        kind = "L"
    else:
        kind = "2L"
    return C, rev, L, kind, time.time() - t


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 130
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    out("facts3h_ring_signs.py   CMAX = %d" % cmax)
    out("")
    out("S0. Gates")
    dev = 0.0
    n = 0
    for C in (3, 4, 5):
        for rev in (None, 0, C - 1):
            U = dense_ring(C, rev)
            T = ring_step(C, rev)
            gens = [(1 << j, 0, 0) for j in range(C)] + [(0, 1 << j, 0) for j in range(C)]
            for img, gen in zip(T.imgX + T.imgZ, gens):
                D = U @ f1.dense_pauli(C, gen) @ U.conj().T - f1.dense_pauli(C, img)
                dev = max(dev, float(np.max(np.abs(D))))
                n += 1
    check("S0a dense U p U^-1 against the tableau image with its sign, C = 3, 4, 5, no reversed field and a reversed field at the first or the last site (%d generators), max deviation" % n,
          dev, 0.0, 1e-12)
    U = dense_ring(5)
    check("S0b the dense ring unitary is unitary, C = 5, max deviation", float(np.max(np.abs(U @ U.conj().T - np.eye(32)))), 0.0, 1e-12)
    sh = np.zeros((32, 32))
    for b in range(32):
        sh[((b << 1) | (b >> 4)) & 31, b] = 1            # translation by one site
    check("S0c the dense ring unitary commutes with the translation by one site, C = 5, max deviation", float(np.max(np.abs(sh @ U - U @ sh))), 0.0, 1e-12)
    check("S0d the tableau of one step is symplectic with Hermitian images, C = 3 to 12", all(ring_step(C).check_symplectic() for C in range(3, 13)), True)

    CS = list(range(3, cmax + 1))
    out("")
    out("S1. Pred-12(a): the matrix of the ring step")
    eq = sum(np.array_equal(f1.symplectic_matrix(ring_step(C)), tf_matrix_ring(C)) for C in CS)
    check("S1a matrix over F_2 of A -> U_C A U_C^-1 equals the matrix of T_f built from Eq. (20) of arXiv:1806.08780, C = 3 to %d" % cmax, eq, len(CS))
    eq = sum(np.array_equal(f1.symplectic_matrix(ring_step(C, 0)), tf_matrix_ring(C)) for C in CS)
    check("S1b the same matrix with the field reversed on the first site (a reversed field changes signs only), C = 3 to %d" % cmax, eq, len(CS))

    out("")
    out("S2. Pred-12(b): the period of the ring with the signs")
    L = {C: order_L(C) for C in CS}
    check("S2a the order of the ring matrix equals the formula of statement C, C = 3 to %d (number of agreements)" % cmax,
          sum(L[C] == fr.formula(C) for C in CS), len(CS))
    small = [C for C in range(3, 11) if C <= cmax]
    dense = [f1.dense_trec(dense_ring(C), nmax=400) for C in small]
    out("      recorded: C = %s: dense recurrence periods %s, L(C) = %s" % (small, dense, [L[C] for C in small]))
    check("S2b reference: least n with U_C^n a multiple of the identity by the dense unitary (tol 1e-8 on the trace), C = 3 to 10, equals L(C)",
          dense, [L[C] for C in small])
    with Pool(workers) as pool:
        plain = pool.map(one_size, [(C, None) for C in CS], chunksize=1)
    kinds = {C: k for C, _, _, k, _ in plain}
    slow = max(plain, key=lambda r: r[4])
    out("      recorded: slowest size C = %d (L = %d), %.1f s; total so far %.0f s" % (slow[0], slow[2], slow[4], time.time() - t0))
    check("S2c exact, tableau with phases: number of circumferences 3 to %d at which U_C^L is a multiple of the identity (the period is L)" % cmax,
          sum(kinds[C] == "L" for C in CS), len(CS))
    check("S2d the circumferences divisible by 3 among them (the fixed space of the matrix has dimension 2 there; the period is still L)",
          sum(kinds[C] == "L" for C in CS if C % 3 == 0), sum(1 for C in CS if C % 3 == 0))
    big = max(CS, key=lambda C: L[C])
    out("      recorded: largest period in the range: L(%d) = %d" % (big, L[big]))

    out("")
    out("S3. Pred-12(c): one reversed field")
    want = lambda C: "2L" if C % 3 == 0 else "L"
    cases = [(C, s) for C in range(3, 9) if C <= cmax for s in range(C)]
    got = []
    for C, s in cases:
        n = f1.dense_trec(dense_ring(C, s), nmax=400)
        got.append("2L" if n == 2 * L[C] else "L" if n == L[C] else str(n))
    check("S3a reference: dense unitary with the field reversed on site s, C = 3 to 8 and every s (%d cases): 2L when 3 divides C, L otherwise" % len(cases),
          got, [want(C) for C, s in cases])
    with Pool(workers) as pool:
        first = pool.map(one_size, [(C, 0) for C in CS], chunksize=1)
    got = {C: k for C, _, _, k, _ in first}
    check("S3b exact, tableau with phases, field reversed on the first site: circumferences 3 to %d with period 2L" % cmax,
          [C for C in CS if got[C] == "2L"], [C for C in CS if C % 3 == 0])
    check("S3c exact, same runs: circumferences with period L", [C for C in CS if got[C] == "L"], [C for C in CS if C % 3 != 0])
    cases = [(C, s) for C in range(3, 13) if C <= cmax for s in range(C)]
    with Pool(workers) as pool:
        every = pool.map(one_size, cases, chunksize=4)
    check("S3d exact, field reversed on site s, C = 3 to 12 and every s (%d cases): 2L when 3 divides C, L otherwise" % len(cases),
          [k for _, _, _, k, _ in every], [want(C) for C, s in cases])

    out("")
    out("S4. The sum over one period (step 3 of the argument of Pred-12)")
    rk, fixdim = {}, {}
    inv_ok = adj_ok = y_ok = col_ok = 0
    three = [C for C in CS if C % 3 == 0]
    for C in CS:
        M = tf_matrix_ring(C)
        S = geometric_sum(M, L[C])
        rk[C] = rank2(S)
        I2C = np.eye(2 * C, dtype=np.uint8)
        fixdim[C] = 2 * C - rank2((M + I2C) % 2)
        inv_ok += bool(np.array_equal(matmul2f(M, S), S))
        Z = np.zeros((C, C), dtype=np.uint8)
        I = np.eye(C, dtype=np.uint8)
        J = np.block([[Z, I], [I, Z]])
        adj_ok += bool(np.array_equal(matmul2f(matmul2f(J, S.T.copy()), J), S))
        if C % 3 == 0:
            good = True
            for a in range(3):
                x = np.array([1 if j % 3 != a else 0 for j in range(C)], dtype=np.uint8)
                q = np.concatenate([x, x]).reshape(-1, 1)
                good = good and bool(np.array_equal(matmul2f(M, q), q))
            y_ok += good
            col_ok += all(S[:, s].any() for s in range(C))
    check("S4a rank of S: 2 at the circumferences divisible by 3 and 0 at the others, C = 3 to %d (number of agreements)" % cmax,
          sum(rk[C] == (2 if C % 3 == 0 else 0) for C in CS), len(CS))
    check("S4b dimension of the fixed space of M: 2 at the circumferences divisible by 3 and 0 at the others (number of agreements)",
          sum(fixdim[C] == (2 if C % 3 == 0 else 0) for C in CS), len(CS))
    check("S4c M S = S, so the image of S lies in the fixed space (number of circumferences)", inv_ok, len(CS))
    check("S4d S is self-adjoint for the symplectic form, J S^T J = S (number of circumferences)", adj_ok, len(CS))
    check("S4e the three strings of Y on the sites not congruent to a modulo 3 are fixed by M (circumferences divisible by 3)", y_ok, len(three))
    check("S4f S X_s is not zero for every site s (circumferences divisible by 3)", col_ok, len(three))

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3h_ring_signs_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
