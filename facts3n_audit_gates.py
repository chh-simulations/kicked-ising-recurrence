#!/usr/bin/env python3
"""
facts3n_audit_gates.py   (quantum-emergence session, topic T3, 1 December 2026)

Gates added in answer to the independent audit of paper/T3_proofs.tex (AUDIT_T3_proofs_report.md).
Each section recomputes, with the code of this session, a finding or a check of the auditor before
the note is changed (rule 3 of the method), and closes a gap that the auditor found in the list of
checks of the note.

  S1  Lemma 12: the images of X_j and Z_j under one step of the ring, with their signs, C = 3 to 130
      (the archive had the signs for C = 3, 4, 5 only); Lemma 1: the same on the chain, N = 2 to 130.
  S2  Lemma 14 on each irreducible factor f of the cyclotomic polynomials Phi_d over F_2, d odd from
      5 to 33: the order of M over F_2[u]/(f^(2^w)) is 2^w times its order over the field F_2[u]/(f)
      (the archive had the order over Phi_d^(2^w), the product over the factors, only).
  S3  Corollary 2 at every site s, N = 2 to 40 (the archive had every site for N = 4 to 8 only).
  S4  Theorem F without the reduction of its proof: for every prime p dividing L(C), the power
      M_C^(L/p) is not a shift, C = 2 to 130.  If some M_C^n with 0 < n < L were a shift, the least
      such n would divide L and M_C^(L/p) would be a shift for a prime p.
  S5  Theorem B for unitaries other than U_F: p U_F for random Pauli strings p, N = 2 to 40.
  S6  Small facts used in the corrections: o(5), o(7), o(9); the order of the matrix at N = 1; the
      least common multiple over an empty set at N = 2.

Usage:  python3 facts3n_audit_gates.py        (about three minutes; reads facts3_table.json)
Check lines:  [PASS]/[FAIL] label: got X, expected Y (tol 0).  Output also in facts3n_audit_gates_out.txt.
"""
import json
import os
import sys
import time
from math import gcd

import numpy as np

import facts1_ki_recurrence as f1
import facts3b_ring as fr
from clifford import Clifford, conj_pauli, factorint, factor_2pow_minus_1
from facts3_t3_pred import matmul2f, matpow2f, is_eye
from facts3c_structure import tableau_step_signs, pmul, pmod, pdiv, pgcd
from facts3g_model_gate import tf_matrix_ring, shift_of
from facts3h_ring_signs import ring_step
from facts3k_ring_local import cyclo, ppow2, local_matrices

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


def lcm(a, b):
    return a * b // gcd(a, b)


def exact_order(M, multiple):
    """Order of M, given a multiple of it: remove prime factors while the power stays the identity."""
    assert is_eye(matpow2f(M, multiple))
    n = multiple
    for p in sorted(factorint(multiple)):
        while n % p == 0 and is_eye(matpow2f(M, n // p)):
            n //= p
    return n


def ppowmod(a, e, f):
    r = 1
    a = pmod(a, f)
    while e:
        if e & 1:
            r = pmod(pmul(r, a), f)
        a = pmod(pmul(a, a), f)
        e >>= 1
    return r


def split_equal_degree(f, m, rng):
    """Irreducible factors of a squarefree f over F_2 whose irreducible factors all have degree m
    (trace map of Cantor and Zassenhaus in characteristic 2)."""
    deg = f.bit_length() - 1
    if deg == m:
        return [f]
    while True:
        a = int(rng.integers(2, 1 << deg))
        t, x = 0, pmod(a, f)
        for _ in range(m):
            t ^= x
            x = pmod(pmul(x, x), f)
        g = pgcd(f, t)
        dg = g.bit_length() - 1
        if 0 < dg < deg:
            return split_equal_degree(g, m, rng) + split_equal_degree(pdiv(f, g)[0], m, rng)


def main():
    t0 = time.time()
    out("facts3n_audit_gates.py")
    table = {int(k): r for k, r in json.load(open(os.path.join(HERE, "facts3_table.json"))).items()}

    out("")
    out("S1. Lemma 12: one step of the ring with signs")
    good = 0
    CS = list(range(3, 131))
    for C in CS:
        T = ring_step(C)
        ok = True
        for j in range(C):
            x = (1 << ((j - 1) % C)) | (1 << j) | (1 << ((j + 1) % C))
            ok = ok and T.imgX[j] == (x, 1 << j, 3) and T.imgZ[j] == (1 << j, 0, 0)     # i^3 X X Z X = -X Y X
        good += ok
    check("S1a U_C X_j U_C^-1 = -X_(j-1) Y_j X_(j+1) and U_C Z_j U_C^-1 = +X_j at every site, C = 3 to 130 (number of circumferences)", good, len(CS))
    goodc = 0
    NSC = list(range(2, 131))
    for N in NSC:
        T = f1.tableau_step(N)
        ok = True
        for j in range(N):
            x = (1 << j) | ((1 << (j - 1)) if j > 0 else 0) | ((1 << (j + 1)) if j < N - 1 else 0)
            ok = ok and T.imgX[j] == (x, 1 << j, 3) and T.imgZ[j] == (1 << j, 0, 0)
        goodc += ok
    check("S1b Lemma 1: U_F X_j U_F^-1 = -X_(j-1) Y_j X_(j+1) with the factors outside the chain omitted, and U_F Z_j U_F^-1 = +X_j, every site, N = 2 to 130 (number of sizes)", goodc, len(NSC))

    out("")
    out("S2. Lemma 14 on each irreducible factor")
    rng = np.random.default_rng(20261201)
    nfac, cases, okw, oko = 0, 0, 0, 0
    ds = list(range(5, 34, 2))
    for d in ds:
        m, x = 1, 2 % d
        while x != 1:
            x = x * 2 % d
            m += 1                                             # degree of the irreducible factors of Phi_d
        factors = split_equal_degree(cyclo(d), m, rng)
        prod = 1
        for f in factors:
            prod = pmul(prod, f)
        assert prod == cyclo(d) and all(f.bit_length() - 1 == m for f in factors)
        nfac += len(factors)
        l0 = 1
        mult = (1 << (2 * m)) - 1                              # the roots lambda_0 lie in the field with 2^(2m) elements
        for f in factors:
            o0 = exact_order(local_matrices(f)[2], mult)
            l0 = lcm(l0, o0)
            for w in (1, 2, 3):
                if m * 2 ** w > 48:
                    continue
                cases += 1
                okw += exact_order(local_matrices(ppow2(f, w))[2], mult * 2 ** (w + 2)) == 2 ** w * o0
        oko += l0 == fr.o_of(d)
    out("      recorded: %d irreducible factors for odd d from 5 to 33; %d cases with w = 1, 2, 3 and degree of f^(2^w) at most 48" % (nfac, cases))
    check("S2a the order of M over F_2[u]/(f^(2^w)) is 2^w times its order over F_2[u]/(f), every irreducible factor f (number of cases)", okw, cases)
    check("S2b the least common multiple over the factors f of Phi_d of the orders over F_2[u]/(f) is o(d), odd d = 5 to 33", oko, len(ds))

    out("")
    out("S3. Corollary 2 at every site")
    NS = list(range(2, 41))
    okc, total, n2p = 0, 0, 0
    for N in NS:
        P = int(table[N]["P"])
        for s in range(1, N + 1):
            gs = [1] * N
            gs[s - 1] = -1
            D = tableau_step_signs(N, gs).power(P)
            kind = "P" if D.is_identity() else ("2P" if D.is_identity_bits() else "bits")
            want = "2P" if ((N + 1) % 3 == 0 and s % 3 == 0) else "P"
            okc += kind == want
            n2p += kind == "2P"
            total += 1
    check("S3a g reversed on site s: the period is 2P exactly when 3 divides N + 1 and s, every s, N = 2 to 40 (number of cases)", okc, total)
    out("      recorded: %d of the %d cases have period 2P" % (n2p, total))
    okb = sum(tableau_step_signs(N, None, -1, 1).power(int(table[N]["P"])).is_identity() for N in NS)
    check("S3b b_1 reversed: the period is P, N = 2 to 40 (number of sizes)", okb, len(NS))

    out("")
    out("S4. Theorem F without the reduction to n = L/2")
    bad, tested = [], 0
    for C in range(2, 131):
        M = tf_matrix_ring(C)
        L = fr.order_matrix(fr.ring_matrix(C), C)[0]
        for p in sorted(factorint(L)):
            tested += 1
            if shift_of(matpow2f(M, L // p), C) is not None:
                bad.append((C, p))
    out("      recorded: %d powers M_C^(L/p) tested, C = 2 to 130" % tested)
    check("S4a circumferences and primes p with M_C^(L/p) equal to a shift u^d (d = 0 included)", bad, [])

    out("")
    out("S5. Theorem B for p U_F with random Pauli strings p")
    okt, tot, neg, pos = 0, 0, 0, 0
    for N in NS:
        P = int(table[N]["P"])
        base = f1.tableau_step(N)
        qbits = sum(1 << (j - 1) for j in range(1, N + 1) if j % 3)
        Q = (qbits, qbits, bin(qbits).count("1") % 4)
        for _ in range(3):
            x = int(rng.integers(1, 1 << N)) if N < 63 else int(rng.integers(1, 1 << 62))
            z = int(rng.integers(0, 1 << N)) if N < 63 else int(rng.integers(0, 1 << 62))
            p = (x, z, bin(x & z).count("1") % 4)
            V = conj_pauli(N, p).after(base)                      # A -> p (U_F A U_F^-1) p^-1
            D = V.power(P)
            flips = tuple(j + 1 for j in range(N) if D.imgX[j][2] == 2)
            same = flips == tuple(j + 1 for j in range(N) if D.imgZ[j][2] == 2)
            if (N + 1) % 3:
                want = ()
            else:
                img = V.apply(Q)
                eps = +1 if img == Q else -1
                assert img[:2] == Q[:2]
                pos += eps == 1
                neg += eps == -1
                want = tuple(j for j in range(1, N + 1) if j % 3) if eps == 1 else ()
            okt += D.is_identity_bits() and same and flips == want
            tot += 1
    check("S5a (p U_F)^P is a multiple of the identity, or of Q exactly when 3 divides N + 1 and p U_F fixes Q with the sign +; three random p per size, N = 2 to 40 (number of cases)", okt, tot)
    out("      recorded: among the sizes with 3 dividing N + 1, the sign was + in %d cases and - in %d" % (pos, neg))
    check("S5b both signs occur among the random cases", (pos > 0, neg > 0), (True, True))

    out("")
    out("S6. Small facts used in the corrections")
    check("S6a o(5), o(7), o(9)", [fr.o_of(d) for d in (5, 7, 9)], [5, 9, 7])
    M1 = np.array([[1, 1], [1, 0]], dtype=np.uint8)
    check("S6b N = 1: the order of the matrix [[1, 1], [1, 0]] is 3, so P/(N + 1) = 3/2 there, not 3", exact_order(M1, 3), 3)
    check("S6c N = 2 (q = 3, v = 0, no divisor above 3): P(2) from the table, to be read as 2^(v+2) times an empty least common multiple", int(table[2]["P"]), 4)
    fam = {1: (3, 1), 3: (8, 1), 5: (6, 1), 7: (18, 7)}
    okf, nf = 0, 0
    for N in range(2, 129):
        q, v = N + 1, 0
        while q % 2 == 0:
            q //= 2
            v += 1
        if q in fam and v >= 1:
            nf += 1
            okf += int(table[N]["T"]) * fam[q][1] == fam[q][0] * (N + 1)
    check("S6d Corollary 1: T_rec = 3, 8, 6, 18/7 times (N + 1) for N + 1 = 2^v q with q = 1, 3, 5, 7, v >= 1 and N >= 2, sizes up to 128 (number of sizes)", okf, nf)

    out("")
    out("SUMMARY: %d PASS, 0 WARN, %d FAIL   (%.0f s)" % (NPASS, NFAIL, time.time() - t0))
    with open(os.path.join(HERE, "facts3n_audit_gates_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
