#!/usr/bin/env python3
"""
facts3m_vk_circuit.py   (quantum-emergence session, topic T3, 1 December 2026)

Pred-14 of predictions_T3_entry4.md (written 1 December 2026, 00:54:50, before this file existed):
the Clifford circuit of von Keyserlingk, Rakovszky, Pollmann, Sondhi (arXiv:1705.08910v1, Eq. (33))
on a ring of L sites,

    U_f = exp( (i pi / (3 sqrt 3)) sum_s (-X_s + Y_s - Z_s) ) * exp( (i pi / 4) sum_s Z_s Z_(s+1) ).

Their Eq. (34) gives its action without signs: Z_s -> Y_s, Y_s -> Y_(s-1) X_s Y_(s+1),
X_s -> Y_(s-1) Z_s Y_(s+1).  Their Theorem 1 bounds the recurrence time by 12 L for L = 2^n.

  S0  Gates: the one-site gate as a Clifford map; tableau of one step against the dense unitary.
  S1  Pred-14(a): the matrix over F_2, against Eq. (34) and against M_SDKI of Sommers et al.
  S2  Pred-14(b): the recurrence period with signs is L(C), C = L, for L = 3 to 130.

Usage:  python3 facts3m_vk_circuit.py [LMAX] [WORKERS]      (defaults 130 and 2)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol Z).  Output also in facts3m_vk_circuit_out.txt.

The one-site gate is W = exp(i (pi/3) n.sigma) with n = (-1, 1, -1)/sqrt(3), that is
W = (1 + i(-X + Y - Z))/2.  Its action on X and Z is read from the 2 x 2 matrices (S0a) and then used
exactly.  exp(+i pi/4 ZZ) is exp(-i pi/4 ZZ)^3 up to a sign, hence three conjugations.
"""
import os
import sys
import time
from math import pi, sqrt
from multiprocessing import Pool

import numpy as np

import facts1_ki_recurrence as f1
import facts3b_ring as fr
from clifford import Clifford, compose_all, conj_exp_ZZ
from facts3_t3_pred import matmul2f, is_eye
from facts3g_model_gate import tf_matrix_ring

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
NPASS = NFAIL = 0

W1 = 0.5 * (f1.I2 + 1j * (-f1.SX + f1.SY - f1.SZ))
PAULI = {"X": (1, 0, 0), "Z": (0, 1, 0), "Y": (1, 1, 1)}          # (x, z, k) with P = i^k X^x Z^z
DENSE = {"X": f1.SX, "Y": f1.SY, "Z": f1.SZ}


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected, tol=0):
    global NPASS, NFAIL
    ok = (abs(got - expected) <= tol) if tol else (got == expected)
    NPASS += ok
    NFAIL += not ok
    out("[%s] %s: got %s, expected %s (tol %s)" % ("PASS" if ok else "FAIL", label, got, expected, tol))
    return ok


def one_site_images():
    """Images of X and Z under W . W^-1 as (sign, letter), read from the 2 x 2 matrices."""
    res = {}
    for name in ("X", "Z"):
        img = W1 @ DENSE[name] @ W1.conj().T
        best = None
        for letter, P in DENSE.items():
            c = np.trace(P.conj().T @ img) / 2
            if abs(abs(c) - 1) < 1e-12:
                best = (int(round(c.real)), letter)
        res[name] = best
    return res


IMG = one_site_images()


def site_gate(n, j):
    """The one-site gate on site j as a Clifford map on n sites."""
    def lift(sign_letter):
        sign, letter = sign_letter
        x, z, k = PAULI[letter]
        return (x << j, z << j, (k + (0 if sign > 0 else 2)) % 4)
    C = Clifford(n)
    C.imgX[j] = lift(IMG["X"])
    C.imgZ[j] = lift(IMG["Z"])
    return C


def vk_step(L):
    ising = []
    for s in range(L):
        ising += [conj_exp_ZZ(L, s, (s + 1) % L)] * 3
    return compose_all(ising + [site_gate(L, s) for s in range(L)])     # the ZZ factor acts first


def dense_vk(L):
    dim = 2 ** L
    s = np.empty((dim, L))
    for j in range(L):
        s[:, j] = 1 - 2 * ((np.arange(dim) >> (L - 1 - j)) & 1)
    bonds = np.sum(s * np.roll(s, -1, axis=1), axis=1)
    return f1.kron_all([W1] * L) @ np.diag(np.exp(1j * (pi / 4) * bonds))


def msdki(C):
    Z = np.zeros((C, C), dtype=np.uint8)
    I = np.eye(C, dtype=np.uint8)
    a = np.zeros((C, C), dtype=np.uint8)
    for i in range(C):
        a[(i + 1) % C, i] ^= 1
        a[(i - 1) % C, i] ^= 1
    return np.block([[a, I], [(a + I) % 2, I]])


def order_L(C):
    return fr.order_matrix(fr.ring_matrix(C), C)[0]


def one_size(C):
    D = vk_step(C).power(order_L(C))
    return C, ("L" if D.is_identity() else "2L" if D.is_identity_bits() else "bits differ")


def letters(p, n):
    x, z, _ = p
    return " ".join(("Y" if (x >> j) & 1 and (z >> j) & 1 else "X" if (x >> j) & 1 else "Z") + str(j) for j in range(n) if ((x | z) >> j) & 1)


def main():
    lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 130
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    out("facts3m_vk_circuit.py   LMAX = %d" % lmax)
    out("")
    out("S0. Gates")
    Wexp = np.cos(pi / 3) * f1.I2 + 1j * np.sin(pi / 3) * (-f1.SX + f1.SY - f1.SZ) / sqrt(3)
    check("S0a the one-site gate exp(i pi/(3 sqrt 3) (-X + Y - Z)) equals (1 + i(-X + Y - Z))/2, max deviation", float(np.max(np.abs(Wexp - W1))), 0.0, 1e-15)
    out("      recorded: one-site gate: X -> %s%s, Z -> %s%s" % ("+" if IMG["X"][0] > 0 else "-", IMG["X"][1], "+" if IMG["Z"][0] > 0 else "-", IMG["Z"][1]))
    check("S0b the one-site gate sends X and Z to signed Pauli matrices (a Clifford gate)", IMG["X"] is not None and IMG["Z"] is not None, True)
    dev, n = 0.0, 0
    for L in (3, 4, 5):
        U = dense_vk(L)
        T = vk_step(L)
        gens = [(1 << j, 0, 0) for j in range(L)] + [(0, 1 << j, 0) for j in range(L)]
        for img, gen in zip(T.imgX + T.imgZ, gens):
            dev = max(dev, float(np.max(np.abs(U @ f1.dense_pauli(L, gen) @ U.conj().T - f1.dense_pauli(L, img)))))
            n += 1
    check("S0c dense U p U^-1 against the tableau image with its sign, L = 3, 4, 5 (%d generators), max deviation" % n, dev, 0.0, 1e-12)
    check("S0d the tableau of one step is symplectic with Hermitian images, L = 3 to 12", all(vk_step(L).check_symplectic() for L in range(3, 13)), True)

    CS = list(range(3, lmax + 1))
    out("")
    out("S1. Pred-14(a): the matrix")
    direct = sum(np.array_equal(f1.symplectic_matrix(vk_step(C)), msdki(C)) for C in CS)
    inverse = sum(bool(is_eye(matmul2f(f1.symplectic_matrix(vk_step(C)), msdki(C)))) for C in CS)
    out("      recorded: sizes at which the matrix of p -> U p U^-1 equals M_SDKI: %d; sizes at which it is the inverse of M_SDKI: %d (of %d)" % (direct, inverse, len(CS)))
    check("S1a one of the two conjugations has the matrix [[u + 1/u, 1], [u + 1 + 1/u, 1]] at every size 3 to %d" % lmax, max(direct, inverse), len(CS))
    T = vk_step(7)
    inv = T.power(order_L(7) - 1)                                   # the inverse map, exact
    ok34 = 0
    for label, M in (("U p U^-1", T), ("U^-1 p U", inv)):
        j = 3
        gx, gz = M.imgX[j], M.imgZ[j]
        gy = M.apply((1 << j, 1 << j, 1))
        s = "Z3 -> %s;  Y3 -> %s;  X3 -> %s" % (letters(gz, 7), letters(gy, 7), letters(gx, 7))
        out("      recorded: L = 7, sites from 0, %s without signs: %s" % (label, s))
        ok34 += s == "Z3 -> Y3;  Y3 -> Y2 X3 Y4;  X3 -> Y2 Z3 Y4"
    check("S1b Eq. (34) of the paper (Z_s -> Y_s, Y_s -> Y_(s-1) X_s Y_(s+1), X_s -> Y_(s-1) Z_s Y_(s+1)) holds without signs for exactly one of the two conjugations, L = 7", ok34, 1)
    s2 = lambda C: np.block([[np.eye(C, dtype=np.uint8), np.zeros((C, C), dtype=np.uint8)], [np.eye(C, dtype=np.uint8), np.eye(C, dtype=np.uint8)]])
    check("S1c M_SDKI = s M_C s^-1 with s = [[1, 0], [1, 1]], sizes 3 to %d (repeat of facts3j S1a)" % lmax,
          sum(np.array_equal(matmul2f(matmul2f(s2(C), tf_matrix_ring(C)), s2(C)), msdki(C)) for C in CS), len(CS))

    out("")
    out("S2. Pred-14(b): the recurrence period with the signs")
    L = {C: order_L(C) for C in CS}
    small = [C for C in range(3, 10) if C <= lmax]
    dense = [f1.dense_trec(dense_vk(C), nmax=400) for C in small]
    check("S2a reference, dense unitary, L = 3 to 9: least n with U_f^n a multiple of the identity equals L(C)", dense, [L[C] for C in small])
    with Pool(workers) as pool:
        res = dict(pool.map(one_size, CS, chunksize=1))
    check("S2b exact, tableau with phases: U_f^L(C) is a multiple of the identity, so the period is L(C); number of sizes 3 to %d" % lmax,
          sum(res[C] == "L" for C in CS), len(CS))
    pw = [C for C in CS if C & (C - 1) == 0]
    check("S2c at the sizes 4, 8, ..., that are powers of two the period is 3L/2 (the bound of their Theorem 1 is 12 L)", [L[C] for C in pw], [3 * C // 2 for C in pw])
    over = [C for C in CS if L[C] > 12 * C]
    out("      recorded: sizes 3 to %d with period above 12 L: %d of %d; the smallest are %s; largest period L(%d) = %d"
        % (lmax, len(over), len(CS), over[:8], max(CS, key=lambda C: L[C]), max(L.values())))
    check("S2d the sizes up to 16 with period above 12 L, and the period at L = 15 (the linear bound does not extend to all sizes)", ([C for C in over if C <= 16], L.get(15)), ([15], 510))

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3m_vk_circuit_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
