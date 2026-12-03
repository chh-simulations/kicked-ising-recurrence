#!/usr/bin/env python3
"""
facts3d_polypath.py   (topic T3; quantum-emergence session, 30 November 2026)

A third exact path for the symplectic period, and a second implementation of the closed form.
No matrices and no tableau here: polynomials over F_2 as Python integers.

  chi_N(l) = l^N * pi_(N+1)(l + 1/l + 1)   is the minimal polynomial of M (facts3c S3d, S5a),
  so the order of M is the order of l in F_2[l]/(chi_N).

S1  l^P = 1 modulo chi_N and l^(P/p) != 1 for every prime p of P, N = 2..NMAX, P from facts3_table.json.
    For P <= 20000 the order is also found by repeated multiplication.
S2  the closed form by a second implementation: o(d) is the order of l modulo
        H_d(l) = l^(phi(d)/2) * Psi_d(l + 1/l + 1),
    Psi_d being the product of (x - zeta - 1/zeta) over the primitive d-th roots zeta up to inversion,
    obtained from the square roots g_d of the Fibonacci polynomials pi_d by division.
    Compared with the orders from the field arithmetic of facts1 (lam_order_for_divisor), d = 5..129 odd,
    and, assembled into P = 2^e * lcm(...), with the exact P.

Usage: python3 facts3d_polypath.py [NMAX]     (default 128)
"""
import json
import os
import sys
import time
from functools import lru_cache
from math import gcd

import facts1_ki_recurrence as f1
from clifford import factorint, factor_2pow_minus_1
from facts3c_structure import pmul, pmod, pdiv, pgcd, pderiv, psqrt, ppow, fib_poly, charpoly_M_from_fib, v_q

HERE = os.path.dirname(os.path.abspath(__file__))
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


def powmod_x(e, f):
    """x^e modulo f."""
    r, b = 1, pmod(0b10, f)
    while e:
        if e & 1:
            r = pmod(pmul(r, b), f)
        e >>= 1
        if e:
            b = pmod(pmul(b, b), f)
    return r


@lru_cache(maxsize=None)
def g_poly(d):
    """Square root of pi_d for odd d."""
    g = psqrt(fib_poly(d))
    assert g is not None
    return g


@lru_cache(maxsize=None)
def psi(d):
    """Product of (x - zeta - 1/zeta) over the primitive d-th roots up to inversion (odd d > 1)."""
    p = g_poly(d)
    for e in range(3, d, 2):
        if d % e == 0:
            p, r = pdiv(p, psi(e))
            assert r == 0
    return p


def lift(p, deg):
    """l^deg * p(l + 1/l + 1) for a polynomial p of degree deg."""
    total = 0
    for i in range(deg + 1):
        if (p >> i) & 1:
            total ^= pmul(ppow(0b111, i), 1 << (deg - i))
    return total


@lru_cache(maxsize=None)
def o_poly(d):
    """Order of l modulo H_d (squarefree, constant term 1): the lcm of the orders of its roots."""
    ps = psi(d)
    deg = ps.bit_length() - 1
    H = lift(ps, deg)
    assert H & 1 and pgcd(H, pderiv(H)) == 1
    kk, x = 1, 2 % d
    while x not in (1, d - 1):
        x = x * 2 % d
        kk += 1
    o = (1 << (2 * kk)) - 1
    assert powmod_x(o, H) == 1
    for p in sorted(factor_2pow_minus_1(2 * kk)):
        while o % p == 0 and powmod_x(o // p, H) == 1:
            o //= p
    return o


def closed_form_poly(N):
    v, q = v_q(N + 1)
    L = 3 if v >= 1 else 1
    block = (2 ** v - 1) if v >= 1 else 1
    for d in range(3, q + 1, 2):
        if q % d:
            continue
        if d == 3:
            block = max(block, 2 ** (v + 2))
        else:
            L = lcm(L, o_poly(d))
            block = max(block, 2 ** (v + 1))
    two = 1
    while two < block:
        two *= 2
    return two * L


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    t0 = time.time()
    out(f"facts3d_polypath.py   python {sys.version.split()[0]}   NMAX = {NMAX}")
    table = json.load(open(os.path.join(HERE, "facts3_table.json")))
    P = {int(n): table[n]["P"] for n in table}
    sizes = [N for N in range(2, NMAX + 1) if N in P]
    out()
    out("S1  order of l modulo the minimal polynomial of M")
    bad1 = badmin = badbf = nbf = 0
    for N in sizes:
        chi = charpoly_M_from_fib(N)
        bad1 += (powmod_x(P[N], chi) != 1)
        badmin += any(powmod_x(P[N] // p, chi) == 1 for p in factorint(P[N]))
        if P[N] <= 20000:
            nbf += 1
            r, n = pmod(0b10, chi), 1
            while r != 1:
                r = pmod(r << 1, chi)
                n += 1
            badbf += (n != P[N])
    check(f"S1a l^P = 1 modulo chi_N, N = 2..{NMAX}; sizes where not", bad1, 0)
    check("S1b l^(P/p) != 1 modulo chi_N for every prime p of P; sizes where not", badmin, 0)
    check(f"S1c order by repeated multiplication = P for the {nbf} sizes with P <= 20000; mismatches", badbf, 0)
    out()
    out("S2  the closed form by a second implementation")
    ds = list(range(5, 131, 2))
    bad = []
    for d in ds:
        o1 = 1
        for o in f1.lam_order_for_divisor(d):
            o1 = lcm(o1, o)
        if o1 != o_poly(d):
            bad.append((d, o1, o_poly(d)))
    check(f"S2a o(d) from polynomials = o(d) from the field arithmetic of facts1, odd d = 5..129 ({len(ds)} values); mismatches", len(bad), 0)
    if bad:
        out("      " + repr(bad[:8]))
    check(f"S2b closed form assembled here = exact P, N = 2..{NMAX}; mismatches", sum(closed_form_poly(N) != P[N] for N in sizes), 0)
    check("S2c closed form assembled here = candidate_P of facts1 as recorded in facts3_table.json; mismatches", sum(closed_form_poly(N) != table[str(N)]["closed_form"] for N in sizes), 0)
    out("      recorded: o(d), d = 5..41: " + repr([(d, o_poly(d)) for d in ds if d <= 41]))
    out()
    out(f"SUMMARY: {NPASS} PASS, {NWARN} WARN, {NFAIL} FAIL   [{time.time() - t0:.0f} s]")
    with open(os.path.join(HERE, "facts3d_polypath_out.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
