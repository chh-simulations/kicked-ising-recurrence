#!/usr/bin/env python3
"""
facts3k_ring_local.py   (quantum-emergence session, topic T3, 1 December 2026)

Gates on the steps of the proof of statement C (the order of the ring matrix).  The ring
F_2[u]/(u^C - 1), C = 2^w c with c odd, is a product of local rings F_2[u]/(f^(2^w)), f running over
the irreducible factors of u^c - 1.  The proof gives the order of M = [[1 + u + 1/u, 1], [1, 0]] on
each kind of factor.  Here the factors are grouped by the order d of the roots of f, and the matrix
is built over F_2[u]/(Phi_d^(2^w)), Phi_d the d-th cyclotomic polynomial over F_2.

  S1  d = 1 (f = u + 1): order 3 * 2^max(w-1, 0); the trace minus 1 has valuation 2.
  S2  d = 3 (f = u^2 + u + 1): order 2^(w+1); the trace has valuation 1; (M + 1)^2 = T M.
  S3  d > 3: order 2^w * o(d), o(d) as on the board.
  S4  The least common multiple of the local orders over the divisors of c is the order of the
      matrix on the ring, C = 2 to 130 (statement C assembled from its parts).

Usage:  python3 facts3k_ring_local.py        (about a minute)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol 0).  Output also in facts3k_ring_local_out.txt.
"""
import os
import sys
import time
from math import gcd

import numpy as np

import facts3b_ring as fr
from facts3_t3_pred import matmul2f, matpow2f, is_eye
from facts3c_structure import pmul, pdiv, poly_at_matrix
from facts3j_clifford_family import order_is

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
NPASS = NFAIL = 0


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected):
    global NPASS, NFAIL
    ok = got == expected
    NPASS += ok
    NFAIL += not ok
    out("[%s] %s: got %s, expected %s (tol 0)" % ("PASS" if ok else "FAIL", label, got, expected))
    return ok


def cyclo(d, _c={}):
    """Phi_d over F_2 as an integer (bit i = coefficient of u^i), d odd."""
    if d not in _c:
        p = (1 << d) | 1
        for e in range(1, d):
            if d % e == 0:
                q = pdiv(p, cyclo(e))
                p = q[0] if isinstance(q, tuple) else q
        _c[d] = p
    return _c[d]


def ppow2(p, w):
    for _ in range(w):
        p = pmul(p, p)
    return p


def local_matrices(F):
    """Companion matrix U of the polynomial F (F(0) = 1), its inverse, T = 1 + U + U^-1, and M."""
    n = F.bit_length() - 1
    U = np.zeros((n, n), dtype=np.uint8)
    for i in range(n - 1):
        U[i + 1, i] = 1
    for k in range(n):
        U[k, n - 1] = (F >> k) & 1
    Uinv = poly_at_matrix(F >> 1, U)                    # u * (F - 1)/u = F - 1 = 1 modulo F
    I = np.eye(n, dtype=np.uint8)
    assert is_eye(matmul2f(U, Uinv))
    T = (I + U + Uinv) % 2
    M = np.block([[T, I], [I, np.zeros((n, n), dtype=np.uint8)]])
    return U, T, M


def lcm(a, b):
    return a * b // gcd(a, b)


def local_order(d, w):
    if d == 1:
        return 3 * 2 ** max(w - 1, 0)
    if d == 3:
        return 2 ** (w + 1)
    return 2 ** w * fr.o_of(d)


def main():
    t0 = time.time()
    out("facts3k_ring_local.py")
    out("")
    out("S0. Gates")
    check("S0a cyclotomic polynomials over F_2: Phi_1, Phi_3, Phi_5, Phi_7, Phi_9 as integers", [cyclo(d) for d in (1, 3, 5, 7, 9)], [0b11, 0b111, 0b11111, 0b1111111, 0b1001001])
    prod_ok = 0
    for c in range(1, 66, 2):
        p = 1
        for d in range(1, c + 1):
            if c % d == 0:
                p = pmul(p, cyclo(d))
        prod_ok += p == ((1 << c) | 1)
    check("S0b the product of Phi_d over the divisors d of c is u^c + 1, odd c = 1 to 65", prod_ok, 33)
    div = 0
    ds = list(range(5, 130, 2))
    for d in ds:
        k, x = 1, 2 % d
        while x not in (1, d - 1):
            x = x * 2 % d
            k += 1
        div += ((1 << (2 * k)) - 1) % fr.o_of(d) == 0
    check("S0c o(d) divides 2^(2k) - 1, k the least exponent with 2^k = 1 or -1 modulo d, odd d = 5 to 129", div, len(ds))

    out("")
    out("S1. The factor at u = 1")
    ws = list(range(0, 8))
    got = [order_is(local_matrices(ppow2(cyclo(1), w))[2], local_order(1, w)) for w in ws]
    check("S1a order of M over F_2[u]/((u + 1)^(2^w)) is exactly 3 * 2^max(w-1, 0), w = 0 to 7", got, [True] * len(ws))
    val = []
    for w in range(2, 8):
        U, T, M = local_matrices(ppow2(cyclo(1), w))
        D = (T + np.eye(T.shape[0], dtype=np.uint8)) % 2
        val.append((bool(matpow2f(D, 2 ** (w - 1)).any()), bool(matpow2f(D, 2 ** (w - 1) - 1).any())))
    check("S1b the trace minus 1 has valuation 2: (T + 1)^(2^(w-1)) = 0 and (T + 1)^(2^(w-1) - 1) is not 0, w = 2 to 7", val, [(False, True)] * 6)

    out("")
    out("S2. The factor at the primitive cube roots of unity")
    ws = list(range(0, 7))
    got = [order_is(local_matrices(ppow2(cyclo(3), w))[2], local_order(3, w)) for w in ws]
    check("S2a order of M over F_2[u]/((u^2 + u + 1)^(2^w)) is exactly 2^(w+1), w = 0 to 6", got, [True] * len(ws))
    val, ident = [], []
    for w in ws:
        U, T, M = local_matrices(ppow2(cyclo(3), w))
        val.append((bool(matpow2f(T, 2 ** w).any()), bool(matpow2f(T, 2 ** w - 1).any())))
        n = T.shape[0]
        Z = np.zeros((n, n), dtype=np.uint8)
        TT = np.block([[T, Z], [Z, T]])
        K = (M + np.eye(2 * n, dtype=np.uint8)) % 2
        ident.append(bool(np.array_equal(matmul2f(K, K), matmul2f(TT, M))))
    check("S2b the trace has valuation 1: T^(2^w) = 0 and T^(2^w - 1) is not 0, w = 0 to 6", val, [(False, True)] * len(ws))
    check("S2c (M + 1)^2 = T M, w = 0 to 6", ident, [True] * len(ws))

    out("")
    out("S3. The factors at roots of unity of order d > 3")
    cases = [(d, w) for d in range(5, 34, 2) for w in range(0, 4) if (cyclo(d).bit_length() - 1) * 2 ** w <= 160]
    got = sum(order_is(local_matrices(ppow2(cyclo(d), w))[2], local_order(d, w)) for d, w in cases)
    out("      recorded: %d cases (d odd from 5 to 33, w = 0 to 3, degree of Phi_d^(2^w) at most 160); o(d) for d = 5 to 33: %s"
        % (len(cases), [fr.o_of(d) for d in range(5, 34, 2)]))
    check("S3a order of M over F_2[u]/(Phi_d^(2^w)) is exactly 2^w * o(d) (number of cases)", got, len(cases))

    out("")
    out("S4. Statement C assembled from the local orders")
    agree = 0
    for C in range(2, 131):
        c, w = C, 0
        while c % 2 == 0:
            c //= 2
            w += 1
        L = 1
        for d in range(1, c + 1):
            if c % d == 0:
                L = lcm(L, local_order(d, w))
        agree += L == fr.order_matrix(fr.ring_matrix(C), C)[0]
    check("S4a the least common multiple of the local orders over the divisors d of c equals the exact order of the ring matrix, C = 2 to 130", agree, 129)

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3k_ring_local_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
