#!/usr/bin/env python3
# facts3v_phase.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The phase gamma at the recurrence, U^T = gamma, for the chain U_F and the ring U_C, by dense
# state vectors (numpy).  Open question 2 of the paper.
#
# Why a floating-point run decides an exact value.  The entries of U_F are in Z[omega]/sqrt(2)^N,
# omega = exp(i pi/4).  If U^T = gamma then gamma is a root of unity in Q(omega), hence a power of
# omega; an overlap computed with an error far below the distance between two such powers (0.765)
# fixes the power.
#
# What is computed.  For each size: a fixed random unit vector psi (generator seeded with the size),
# the overlaps c_n = <psi | U^n psi> for n = 1..T with T the stored period, the least n with
# |c_n| > 1 - 1e-9 (it must be T), and k in Z_8 with gamma = omega^k.  A generic vector is an
# eigenvector of U^n only if U^n is a multiple of the identity; the periods themselves are proved
# in the paper, this is a cross-check of them and the measurement of the phase.
#
# Usage:  python3 facts3v_phase.py TABLE.json RING_OUT.txt chain NMIN NMAX     (sizes NMIN..NMAX)
#         python3 facts3v_phase.py TABLE.json RING_OUT.txt ring  CMIN CMAX
#         add "only" and a list of sizes instead of the range to run chosen sizes.

import json
import re
import sys
import time

import numpy as np

OMEGA = np.exp(1j * np.pi / 4)
T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol), flush=True)


def diagonal(n, ring, m_field):
    # exp(-i H) on the computational basis; site j (1..n) is bit n-j of the index; Z = +1 on bit 0.
    # H = (pi/4) (sum of Z Z over the bonds + sum_j m_field[j] Z_j); returned as omega^(-m).
    idx = np.arange(2 ** n, dtype=np.int64)
    m = np.zeros(2 ** n, dtype=np.int64)
    z = [1 - 2 * ((idx >> (n - 1 - j)) & 1) for j in range(n)]
    for j in range(n - 1):
        m += z[j] * z[j + 1]
    if ring:
        m += z[n - 1] * z[0]
    for j in range(n):
        m += m_field[j] * z[j]
    return OMEGA ** (-(m % 8))


def kick(psi, n):
    # exp(-i (pi/4) Y) on every site: (1/sqrt 2) [[1, -1], [1, 1]]
    s = 1 / np.sqrt(2)
    for k in range(n):
        v = psi.reshape(2 ** k, 2, 2 ** (n - 1 - k))
        a = v[:, 0, :].copy()
        b = v[:, 1, :]
        v[:, 0, :] = (a - b) * s
        v[:, 1, :] = (a + b) * s
    return psi


def phase(n, ring, period, m_field=None):
    if m_field is None:
        m_field = [1] * n if ring else [2] + [1] * (n - 2) + [2]     # g = pi/4; on the chain b_1 = b_N = pi/4
    d = diagonal(n, ring, m_field)
    rng = np.random.default_rng(20261201 + n + (1000 if ring else 0))
    psi0 = rng.normal(size=2 ** n) + 1j * rng.normal(size=2 ** n)
    psi0 /= np.linalg.norm(psi0)
    psi = psi0.copy()
    first, c = None, None
    for step in range(1, period + 1):
        psi *= d
        kick(psi, n)
        c = np.vdot(psi0, psi)
        if first is None and abs(c) > 1 - 1e-9:
            first = step
    k = int(round(np.angle(c) / (np.pi / 4))) % 8
    return first, k, abs(c - OMEGA ** k), abs(abs(c) - 1)


if len(sys.argv) < 6:
    print(__doc__ or 'usage: see the head of the file')
    sys.exit(2)
with open(sys.argv[1]) as fh:
    TAB = json.load(fh)
L_ST = {}
with open(sys.argv[2]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
ring = sys.argv[3] == 'ring'
sizes = [int(x) for x in sys.argv[5:]] if sys.argv[4] == 'only' else list(range(int(sys.argv[4]), int(sys.argv[5]) + 1))
print('facts3v_phase.py   %s   sizes %s   numpy %s' % ('ring U_C' if ring else 'chain U_F', sizes, np.__version__), flush=True)
out = {}
for n in sizes:
    period = L_ST[n] if ring else TAB[str(n)]['T']
    t1 = time.time()
    first, k, dev, devn = phase(n, ring, period)
    out[n] = k
    check('%s %d: least n with |<psi|U^n psi>| = 1, against the stored period; then gamma = omega^k with k' % ('C =' if ring else 'N =', n),
          (first, period), (period, period))
    print('      k = %d   |c - omega^k| = %.1e   | |c| - 1 | = %.1e   [%.0f s]' % (k, dev, devn, time.time() - t1), flush=True)
print()
print('%s  size: k (gamma = omega^k, omega = exp(i pi/4)):' % ('ring' if ring else 'chain'))
print('   ' + '  '.join('%d:%d' % (n, out[n]) for n in sizes))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
