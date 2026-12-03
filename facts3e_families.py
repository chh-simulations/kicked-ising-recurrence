#!/usr/bin/env python3
"""
facts3e_families.py   (topic T3; quantum-emergence session, 30 November 2026)

The numbers that the board quotes from the table of exact values (facts3_table.json, written by
facts3_t3_pred.py), as check lines: families of sizes with a recurrence period linear in N, and
the recorded extremes.  No new computation of periods here.

Usage: python3 facts3e_families.py
"""
import json
import os
import sys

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


def main():
    table = json.load(open(os.path.join(HERE, "facts3_table.json")))
    T = {int(n): table[n]["T"] for n in table}
    P = {int(n): table[n]["P"] for n in table}
    NMAX = max(T)
    out(f"facts3e_families.py   table for N = 2..{NMAX}")
    out()
    out("S1  families N + 1 = q * 2^v")
    fam = lambda q, vmin: [q * 2 ** v - 1 for v in range(vmin, 8) if 2 <= q * 2 ** v - 1 <= NMAX]
    f1 = fam(1, 2)
    check(f"S1a N + 1 = 2^v, v >= 2 (N = {f1}): T_rec = 3(N + 1)", [T[N] for N in f1], [3 * (N + 1) for N in f1])
    f3 = fam(3, 1)
    check(f"S1b N + 1 = 3 * 2^v, v >= 1 (N = {f3}): T_rec = 8(N + 1)", [T[N] for N in f3], [8 * (N + 1) for N in f3])
    f5 = fam(5, 1)
    check(f"S1c N + 1 = 5 * 2^v, v >= 1 (N = {f5}): T_rec = 6(N + 1)", [T[N] for N in f5], [6 * (N + 1) for N in f5])
    f7 = fam(7, 1)
    check(f"S1d N + 1 = 7 * 2^v, v >= 1 (N = {f7}): T_rec = 18(N + 1)/7", [T[N] for N in f7], [18 * (N + 1) // 7 for N in f7])
    bad = []
    nq = 0
    for q in range(1, 65, 2):
        Ns = fam(q, 2 if q == 1 else 1)
        if len(Ns) >= 2:
            nq += 1
            ratios = {(T[N] * q) // (N + 1) if (T[N] * q) % (N + 1) == 0 else None for N in Ns}
            if len(ratios) != 1 or None in ratios:
                bad.append(q)
    check(f"S1e for each odd q with two or more sizes N + 1 = q * 2^v (v >= 1) in the table ({nq} values of q): T_rec/(N + 1) does not depend on v; exceptions", bad, [])
    out()
    out("S2  recorded extremes quoted on the board")
    big = max(T, key=lambda n: T[n])
    check("S2a the largest T_rec in the table: (N, T_rec)", (big, T[big]), (120, 2 * (2 ** 55 - 1)))
    hi = [N for N in T if N >= 65]
    short = sorted(hi, key=lambda n: T[n])[:6]
    check("S2b the six shortest recurrences in N = 65..128", [(N, T[N]) for N in short], [(111, 288), (127, 384), (79, 480), (95, 768), (103, 1008), (71, 1344)])
    check("S2c sizes in 65..128 with T_rec <= 10^6", sum(T[N] <= 10 ** 6 for N in hi), 28)
    check("S2d sizes in 2..128 with 3 | N + 1, and with T_rec = 2P", (sum((N + 1) % 3 == 0 for N in T), sum(T[N] == 2 * P[N] for N in T)), (43, 43))
    out()
    out(f"SUMMARY: {NPASS} PASS, {NWARN} WARN, {NFAIL} FAIL")
    with open(os.path.join(HERE, "facts3e_families_out.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
