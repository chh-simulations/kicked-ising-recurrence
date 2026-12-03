#!/usr/bin/env python3
# facts3y_audit4_gates.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The findings of the fourth audit (audit/AUDIT4_T3_paper_report.md, on draft 7 of the paper),
# recomputed here before the text was changed.  Outcomes: audit/AUDIT4_T3_paper_outcomes.md.
#
#   Y1  findings E1 and G2 (proof of the theorem on the chain without boundary fields): the
#       reflection of the ring of 2N sites, the neighbours of the sites 1 and N, the restriction of
#       the ring matrix to the invariant vectors, and what commutes with the reflection
#   Y2  finding U1: what Eq. (3) of Raussendorf (2005) gives for the period of the chain with
#       g = 0, and what it leaves open
#   Y3  finding U2: the times in the dated record, two lines of the report of the second agent,
#       and what draft 6 says on the phase
#   Y4  finding U3: where the dated predictions of the paper stage are
#   Y5  finding G3, and a route to the two theorems on the phase that uses no floating point:
#       the full matrices of one step in exact integer arithmetic
#   Y6  numbers of the auditor's report against the stored results of this project
#   Y7  the text: two lemma numbers of the report, and the phrases objected to in draft 8
#
# Usage: python3 -I facts3y_audit4_gates.py TOP TABLE.json RING_OUT.txt BOARD.md
#   TOP: the folder with clifford.py, the outputs of the gates facts3t, facts3w and facts3x,
#   predictions_T3_paper_stage.md, audit/ and paper/.
#   BOARD.md: the dated record of the paper stage.  If it is not there, the checks that read it
#   print WARN and are not made.
# Standard library and clifford.py (the exact tableau module of this project).
#
# Predictions: PY1 to PY7, board, Entry 6, section 21, written at 22:08 before this script existed
# (copied in predictions_T3_paper_stage.md, block 10).

import importlib.util
import json
import os
import re
import sys
import time
from math import gcd

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol), flush=True)


def warn(label, why):
    RES['WARN'] += 1
    print('[WARN] %s: got %s, expected a file (tol 0)' % (label, why), flush=True)


if len(sys.argv) != 5:
    print('usage: python3 -I facts3y_audit4_gates.py TOP TABLE.json RING_OUT.txt BOARD.md')
    sys.exit(2)
TOP = sys.argv[1]
spec = importlib.util.spec_from_file_location('clifford', os.path.join(TOP, 'clifford.py'))
cl = importlib.util.module_from_spec(spec)
sys.modules['clifford'] = cl
spec.loader.exec_module(cl)
with open(sys.argv[2]) as fh:
    TAB = json.load(fh)
TREC = {n: TAB[str(n)]['T'] for n in range(2, 129)}
L_ST = {}
with open(sys.argv[3]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))


def rd(*parts):
    with open(os.path.join(TOP, *parts), encoding='utf-8') as fh:
        return fh.read()


BOARD = None
if os.path.isfile(sys.argv[4]):
    with open(sys.argv[4], encoding='utf-8') as fh:
        BOARD = fh.read()

print('facts3y_audit4_gates.py: the findings of the fourth audit, recomputed')
print('stored results: T_rec for N = %d..%d, L for C = %d..%d' % (min(TREC), max(TREC), min(L_ST), max(L_ST)))
print()

# ---------------------------------------------------------------- Y1
print('Y1  findings E1, G2: the reflection j -> 2N+1-j of the ring of 2N sites, N = 2..40   [PY1]')
# a vector over F_2 on the sites 1..2N is a Python integer; the site j is the bit j-1


def rho(x, n2):
    y = 0
    for j in range(1, n2 + 1):
        if x >> (j - 1) & 1:
            y |= 1 << (n2 - j)            # the site 2N+1-j is the bit 2N-j
    return y


def mul_u(x, n2):                          # u^j -> u^(j+1), the site 2N goes to the site 1
    return ((x << 1) | (x >> (n2 - 1))) & ((1 << n2) - 1)


def mul_uinv(x, n2):
    return (x >> 1) | ((x & 1) << (n2 - 1))


def mul_t(x, n2):                          # multiplication by 1 + u + 1/u
    return x ^ mul_u(x, n2) ^ mul_uinv(x, n2)


def bprime(xs, n):                         # B' = A + diag(0,1,...,1,0) on the entries at the sites 1..N
    out = []
    for j in range(1, n + 1):
        v = 0
        if j > 1:
            v ^= xs[j - 2]
        if j < n:
            v ^= xs[j]
        if 1 < j < n:
            v ^= xs[j - 1]
        out.append(v)
    return out


bad_sites, bad_restr, bad_comm, u_comm, bad_m = [], [], [], [], []
for n in range(2, 41):
    n2 = 2 * n
    refl = {j: n2 + 1 - j for j in range(1, n2 + 1)}
    nb = {j: sorted(((j - 2) % n2 + 1, j % n2 + 1)) for j in range(1, n2 + 1)}
    ok = all(refl[j] != j for j in refl) and nb[1] == [2, n2] and refl[1] == n2 and nb[n] == [n - 1, n + 1] and refl[n] == n + 1
    if not ok:
        bad_sites.append(n)
    basis = [(1 << (j - 1)) | (1 << (n2 - j)) for j in range(1, n + 1)]      # e_j + e_rho(j), the invariant vectors
    for x in basis:
        assert rho(x, n2) == x
        y = mul_t(x, n2)
        xs = [x >> (j - 1) & 1 for j in range(1, n + 1)]
        if [y >> (j - 1) & 1 for j in range(1, n + 1)] != bprime(xs, n) or rho(y, n2) != y:
            bad_restr.append(n)
            break
    if any(rho(mul_t(1 << k, n2), n2) != mul_t(rho(1 << k, n2), n2) for k in range(n2)):
        bad_comm.append(n)
    if all(rho(mul_u(1 << k, n2), n2) == mul_u(rho(1 << k, n2), n2) for k in range(n2)):
        u_comm.append(n)
    if any(rho(mul_u(1 << k, n2), n2) != mul_uinv(rho(1 << k, n2), n2) for k in range(n2)):
        bad_comm.append(-n)
    # the ring matrix M_2N (x|z) -> (t x + z | x) on the invariant pairs, against M' (x|z) -> (B'x + z | x)
    for x in basis:
        for z in [0] + basis:
            x2, z2 = mul_t(x, n2) ^ z, x
            xs = [x >> (j - 1) & 1 for j in range(1, n + 1)]
            zs = [z >> (j - 1) & 1 for j in range(1, n + 1)]
            want = [a ^ b for a, b in zip(bprime(xs, n), zs)]
            if rho(x2, n2) != x2 or rho(z2, n2) != z2 or [x2 >> (j - 1) & 1 for j in range(1, n + 1)] != want:
                bad_m.append(n)
                break
        else:
            continue
        break
check('Y1a sizes where the reflection fixes a site, or the neighbours of 1 are not (2, 2N) with 2N the image of 1, '
      'or those of N are not (N-1, N+1) with N+1 the image of N', bad_sites, [])
check('Y1b sizes where (1 + u + 1/u) x at the sites 1..N differs from B\' applied to x there, for an invariant x', bad_restr, [])
check('Y1c sizes where the reflection fails to commute with 1 + u + 1/u, or where rho(u x) differs from (1/u) rho(x)', bad_comm, [])
check('Y1d sizes where the reflection commutes with the multiplication by u itself', u_comm, [])
check('Y1e sizes where the ring matrix does not map invariant pairs to invariant pairs, or its restriction is not M\'', bad_m, [])
print()

# ---------------------------------------------------------------- Y2
print('Y2  finding U1: T = (CZ on every bond)(H on every site); what T^(N+1) = mirror gives for the period, N = 2..64   [PY2]')


def raussendorf(n):
    maps = [cl.conj_H(n, j) for j in range(n)] + [cl.conj_CZ(n, j, j + 1) for j in range(n - 1)]
    return cl.compose_all(maps)


def is_mirror(c, n):
    ok = True
    for j in range(n):
        ok = ok and tuple(c.imgX[j]) == (1 << (n - 1 - j), 0, 0) and tuple(c.imgZ[j]) == (0, 1 << (n - 1 - j), 0)
    return ok


def open_divisors(n):
    # the divisors m of 2(N+1) below 2(N+1) that do not divide N+1: the periods that
    # "T^(N+1) is the mirror, T^(2(N+1)) = 1" does not exclude
    return [m for m in range(1, 2 * (n + 1)) if (2 * (n + 1)) % m == 0 and (n + 1) % m != 0]


empty = [n for n in range(2, 65) if not open_divisors(n)]
check('Y2a the open divisors at N = 2 (N + 1 = 3)', open_divisors(2), [2])
check('Y2b the sizes N = 2..64 with no open divisor', empty, [3, 7, 15, 31, 63])
bad_mirror, early, not_id = [], [], []
for n in range(2, 65):
    t = raussendorf(n)
    if not is_mirror(t.power(n + 1), n):
        bad_mirror.append(n)
    if not t.power(2 * (n + 1)).is_identity():
        not_id.append(n)
    for m in open_divisors(n):
        if t.power(m).is_identity():
            early.append((n, m))
check('Y2c sizes where T^(N+1) is not the mirror with every sign +', bad_mirror, [])
check('Y2d sizes where T^(2(N+1)) is not the identity map with every sign +', not_id, [])
check('Y2e pairs (N, m), m an open divisor, with T^m the identity map (a period below 2(N+1))', early, [])
print('      so the period 2(N+1) holds at every size, and Eq. (3) alone fixes it at %d of the 63 sizes' % len(empty))
print()

# ---------------------------------------------------------------- Y3
print('Y3  finding U2: the dated record, the report of the second agent, draft 6   [PY3]')
HEADS = ['### 10. The phase at the recurrence: exploration while the agent runs (written at 21:02',
         '### 11. The phase: a derivation, and predictions for its gate facts3w (written at 21:05',
         '### 12. The phase: result of the gate facts3w (written at 21:09',
         '### 13. State at 21:13 (INTERIM): the phase is in draft 7',
         '### 15. The report of the fresh agent arrived at 21:31']
if BOARD is None:
    warn('Y3a the headings of sections 10, 11, 12, 13, 15 of Entry 6 with their times', 'no record at ' + sys.argv[4])
else:
    blines = BOARD.split('\n')
    check('Y3a the headings of sections 10, 11, 12, 13, 15 of Entry 6 with their times (21:02, 21:05, 21:09, 21:13, 21:31), each once, in this order',
          ([sum(1 for l in blines if l.startswith(h)) for h in HEADS],
           sorted(HEADS, key=lambda h: next(i for i, l in enumerate(blines) if l.startswith(h))) == HEADS), ([1] * 5, True))
    check('Y3b the record says when the second agent was started and what it was given ("was started at 20:44 (no context; inputs: draft 6")',
          BOARD.count('The fresh agent for suggestions was started at 20:44 (no context; inputs: draft 6'), 1)
rep = rd('audit', 'SUGGEST1_T3_paper_report.md')
check('Y3c the report of the second agent: the rule with the Jacobi symbol, and the period of the chain without boundary fields, each once',
      (rep.count('gamma = (3 | N+1) (-i)^{T_rec/2}'), rep.count('T = 2 L(2N) if 3 | N, L(2N) otherwise')), (1, 1))
d6 = rd('paper', 'T3_paper_d6.tex')
check('Y3d draft 6: "We have not determined $\\gamma$ as a function of $N$" once; the labels thm:phase, thm:free, lem:phase, sec:phase absent',
      (d6.count(r'We have not determined $\gamma$ as a function of $N$'), d6.count('thm:phase'), d6.count('thm:free'), d6.count('lem:phase'), d6.count('sec:phase')),
      (1, 0, 0, 0, 0))
print()

# ---------------------------------------------------------------- Y4
print('Y4  finding U3: the dated predictions of the paper stage   [PY4]')
tags = set()
for name in ('facts3t_review1_gates_out.txt', 'facts3w_phase_gate_out.txt', 'facts3x_suggest_gate_out.txt'):
    tags |= set(re.findall(r'\[((?:Q|PW|PX)\d+[a-z]?)\]', rd(name)))
tags = sorted(tags)
print('      tags printed by the outputs of facts3t, facts3w, facts3x: %s' % ' '.join(tags))
check('Y4a these tags', tags, ['PW1', 'PW2', 'PW3', 'PW4', 'PW5', 'PX7a', 'PX7b', 'PX7c', 'PX7d', 'PX7e', 'PX7f', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7'])
ext = rd('predictions_T3_paper_stage.md')
check('Y4b tags without a line "- TAG." in the extract predictions_T3_paper_stage.md', [t for t in tags if ('- %s.' % t) not in ext], [])
blocks = re.split(r'(?m)^#### Block \d+\. .*$', ext)[1:]
bodies = []
for b in blocks:
    b = b.split('\n## B. ')[0]
    lines = [l for l in b.strip('\n').split('\n')]
    assert lines[0].startswith('**') and lines[0].endswith('**') and lines[1] == ''
    bodies.append((lines[0][2:-2], '\n'.join(lines[2:]).strip('\n')))
check('Y4c number of blocks of the extract (15 since the predictions of Entry 7, for the gate facts3z, were added on 2 December)', len(bodies), 15)
if BOARD is None:
    warn('Y4d every block of the extract stands verbatim in the record, under its heading', 'no record at ' + sys.argv[4])
    warn('Y4e tags without a line "- TAG." in the record', 'no record at ' + sys.argv[4])
else:
    missing = [h[:40] for h, body in bodies if ('### ' + h) not in BOARD or body not in BOARD]
    check('Y4d blocks of the extract that do not stand verbatim in the record, or whose heading is not a heading there', missing, [])
    check('Y4e tags without a line "- TAG." in the record', [t for t in tags if ('- %s.' % t) not in BOARD], [])
print()

# ---------------------------------------------------------------- Y5
print('Y5  finding G3: one step as a matrix of Gaussian integers, W = 2^g V; the phase without floating point   [PY5]')
# a Gaussian integer is a pair of Python integers; a matrix is a pair of lists of rows (real parts, imaginary parts)


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


KICK = [[(1, -1), (-1, 1)], [(1, -1), (1, -1)]]           # 2 G_Y = (1 - i) - (1 + i) Y
YMAT = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]
sq = [[(0, 0), (0, 0)], [(0, 0), (0, 0)]]
for a in range(2):
    for b in range(2):
        s = (0, 0)
        for k in range(2):
            p = gmul(KICK[a][k], KICK[k][b])
            s = (s[0] + p[0], s[1] + p[1])
        sq[a][b] = s
check('Y5a (2 G_Y)^2 = -4 Y, and for a diagonal string (2 G)^2 = -4 p on the eigenvalue p: (-2i)^2 = -4, 2^2 = 4',
      (sq == [[(-4 * y[0], -4 * y[1]) for y in row] for row in YMAT], gmul((0, -2), (0, -2)), gmul((2, 0), (2, 0))), (True, (-4, 0), (4, 0)))


def step_matrix(n, ring):
    dim = 1 << n
    wh = [[(1, 0)]]
    for _ in range(n):                                    # the kicks: the n-th tensor power of 2 G_Y
        new = [[None] * (2 * len(wh)) for _ in range(2 * len(wh))]
        for a in range(len(wh)):
            for b in range(len(wh)):
                for x in range(2):
                    for y in range(2):
                        new[2 * a + x][2 * b + y] = gmul(wh[a][b], KICK[x][y])
        wh = new
    gates = [(j, j + 1) for j in range(n - 1)] + [(j,) for j in range(n)]
    gates += [(n - 1, 0)] if ring else [(0,), (n - 1,)]
    diag = []
    for b in range(dim):
        d = (1, 0)
        for g in gates:
            p = 1
            for j in g:
                if b >> j & 1:
                    p = -p
            d = gmul(d, (0, -2) if p == 1 else (2, 0))    # the eigenvalue of 2 G: -2i on p = +1, 2 on p = -1
        diag.append(d)
    w = [[gmul(wh[a][b], diag[b]) for b in range(dim)] for a in range(dim)]
    return ([[e[0] for e in row] for row in w], [[e[1] for e in row] for row in w]), len(gates) + n


def mmul(a, b):
    ar, ai = a
    brt, bit = list(zip(*b[0])), list(zip(*b[1]))
    cr, ci = [], []
    for xr, xi in zip(ar, ai):
        rr, ri = [], []
        for yr, yi in zip(brt, bit):
            rr.append(sum(p * q for p, q in zip(xr, yr)) - sum(p * q for p, q in zip(xi, yi)))
            ri.append(sum(p * q for p, q in zip(xr, yi)) + sum(p * q for p, q in zip(xi, yr)))
        cr.append(rr)
        ci.append(ri)
    return cr, ci


def mpow(a, e):
    out, base = None, a
    while e:
        if e & 1:
            out = base if out is None else mmul(out, base)
        e >>= 1
        if e:
            base = mmul(base, base)
    return out


def scalar_of(m):
    # the Gaussian integer s with m = s times the identity, or None
    mr, mi = m
    s = (mr[0][0], mi[0][0])
    for a in range(len(mr)):
        for b in range(len(mr)):
            want = s if a == b else (0, 0)
            if (mr[a][b], mi[a][b]) != want:
                return None
    return s


def trace(m):
    return (sum(m[0][a][a] for a in range(len(m[0]))), sum(m[1][a][a] for a in range(len(m[0]))))


UNITS = {(1, 0): '1', (-1, 0): '-1', (0, 1): 'i', (0, -1): '-i'}
got_c, got_tr, got_g = [], [], []
for n in range(2, 7):
    w, g = step_matrix(n, ring=False)
    t = TREC[n]
    s = scalar_of(mpow(w, t))
    c = None if s is None else UNITS.get((s[0] // 2 ** (g * t), s[1] // 2 ** (g * t))) if (s[0] % 2 ** (g * t) == 0 and s[1] % 2 ** (g * t) == 0) else None
    tr = trace(w)
    got_c.append(c)
    got_g.append(g)
    got_tr.append((tr[0] // 2 ** g, tr[1] // 2 ** g) if tr[0] % 2 ** g == 0 and tr[1] % 2 ** g == 0 else None)
check('Y5b chain, N = 2..6: the number g of gates of one step', got_g, [7, 10, 13, 16, 19])
check('Y5c chain, N = 2..6: tr W / 2^g, as pairs (real, imaginary)', got_tr, [(-1, 1), (0, -1), (1, 0), (-1, 1), (0, -1)])
check('Y5d chain, N = 2..6: W^T_rec is a scalar, and the scalar divided by 2^(g T_rec)', got_c, ['1', '1', '1', '1', '-1'])
omega_k = {0: '1', 2: 'i', 4: '-1', 6: '-i'}
phases = []
for n, c in zip(range(2, 7), got_c):
    k = ((3 * n + 1) * TREC[n] + (4 if c == '-1' else 0)) % 8
    phases.append(omega_k.get(k))
check('Y5e hence U_F^T_rec = c omega^((3N+1) T_rec) for N = 2..6', phases, ['1', '1', 'i', '1', 'i'])
got_c, got_tr, got_l = [], [], []
for c_ in range(3, 8):
    w, g = step_matrix(c_, ring=True)
    assert g == 3 * c_
    l = L_ST[c_]
    s = scalar_of(mpow(w, l))
    got_l.append(l)
    got_c.append(None if s is None else UNITS.get((s[0] // 2 ** (g * l), s[1] // 2 ** (g * l))) if (s[0] % 2 ** (g * l) == 0 and s[1] % 2 ** (g * l) == 0) else None)
    tr = trace(w)
    got_tr.append((tr[0] // 2 ** g, tr[1] // 2 ** g) if tr[0] % 2 ** g == 0 and tr[1] % 2 ** g == 0 else None)
check('Y5f ring, C = 3..7: the stored L(C)', got_l, [6, 6, 15, 12, 9])
check('Y5g ring, C = 3..7: tr W / 2^(3C)', got_tr, [(2, 0), (-1, 0), (-1, 0), (2, 0), (-1, 0)])
check('Y5h ring, C = 3..7: W^L is a scalar, and the scalar divided by 2^(3 C L)', got_c, ['1', '1', '1', '1', '1'])
print()

# ---------------------------------------------------------------- Y6
print('Y6  numbers of the report against the stored results   [PY6]')


def phase_formula(n):
    # the theorem on the phase of the chain, from the stored period
    t = TREC[n]
    k = ((3 * n + 1) * t + (4 if n % 6 == 0 else 0)) % 8
    return omega_k[k]


ph = {n: phase_formula(n) for n in range(2, 129)}
check('Y6a the sizes N <= 128 with the phase -i', [n for n in range(2, 129) if ph[n] == '-i'],
      [16, 24, 40, 42, 48, 54, 64, 76, 88, 90, 96, 108, 118, 126])
check('Y6b the counts of 1, i, -i for N = 2..128, and whether the phase is 1 exactly when 4 | T_rec',
      (sum(1 for n in ph if ph[n] == '1'), sum(1 for n in ph if ph[n] == 'i'), sum(1 for n in ph if ph[n] == '-i'),
       all((ph[n] == '1') == (TREC[n] % 4 == 0) for n in ph)), (85, 28, 14, True))
check('Y6c the stored T_rec(2..11)', [TREC[n] for n in range(2, 12)], [8, 12, 10, 48, 18, 24, 56, 60, 62, 96])
check('Y6d the stored L(47), L(49), T_rec(39), T_rec(40)', (L_ST[47], L_ST[49], TREC[39], TREC[40]), (25165821, 2097153, 240, 2097150))
big = [c for c in range(3, 131) if L_ST[c] > 12 * c]
check('Y6e the number of C = 3..130 with L(C) > 12 C, the first of them with its L, the largest L and its C',
      (len(big), big[0], L_ST[big[0]], max(L_ST[c] for c in range(3, 131)), max(range(3, 131), key=lambda c: L_ST[c])),
      (94, 15, 510, 108086391056891901, 121))
with open(os.path.join(TOP, 'audit', 'auditor4_files', 'od.json')) as fh:
    OD = {int(k): v for k, v in json.load(fh).items()}


def lcm(xs):
    r = 1
    for x in xs:
        r = r * x // gcd(r, x)
    return r


def p_formula(n):                          # Theorem 1, with the auditor's o(d)
    q, v = n + 1, 0
    while q % 2 == 0:
        q //= 2
        v += 1
    e = v + 2 if q % 3 == 0 else (v + 1 if q > 1 else v)
    return 2 ** e * lcm(([3] if v >= 1 else []) + [OD[d] for d in range(5, q + 1, 2) if q % d == 0])


def l_formula(c_):                         # Theorem 3, with the auditor's o(d)
    c, w = c_, 0
    while c % 2 == 0:
        c //= 2
        w += 1
    return lcm([3 * 2 ** max(w - 1, 0)] + ([2 ** (w + 1)] if c % 3 == 0 else []) + [2 ** w * OD[d] for d in range(5, c + 1, 2) if c % d == 0])


check('Y6f the odd d from 5 to 129 in the auditor\'s file of o(d)', sorted(OD) == list(range(5, 130, 2)), True)
check('Y6g sizes N = 2..128 where Theorems 1 and 2 with the auditor\'s o(d) do not give the stored T_rec',
      [n for n in range(2, 129) if (2 if (n + 1) % 3 == 0 else 1) * p_formula(n) != TREC[n]], [])
check('Y6h sizes C = 3..130 where Theorem 3 with the auditor\'s o(d) does not give the stored L', [c for c in range(3, 131) if l_formula(c) != L_ST[c]], [])
print()

# ---------------------------------------------------------------- Y7
print('Y7  the text   [PY7]')
d7 = rd('paper', 'T3_paper_d7.tex')
lem_labels = re.findall(r'\\begin\{lem\}(?:\[[^\]]*\])?\\label\{([^}]+)\}', d7)
check('Y7a draft 7: the places of the labels lem:residue and lem:ringS among the lemmas, and their number',
      (lem_labels.index('lem:residue') + 1, lem_labels.index('lem:ringS') + 1, len(lem_labels)), (7, 15, 17))
check('Y7b draft 7: "Lemma~\\ref{lem:residue} has a fixed vector" and "its own mirror image", each once',
      (d7.count(r'Lemma~\ref{lem:residue} has a fixed vector'), d7.count('its own mirror image')), (1, 1))
p8 = os.path.join(TOP, 'paper', 'T3_paper_d8.tex')
if not os.path.isfile(p8):
    warn('Y7c draft 8: the phrases objected to are absent', 'no file paper/T3_paper_d8.tex')
else:
    d8 = rd('paper', 'T3_paper_d8.tex')
    GONE = ['its own mirror image', 'has a fixed vector, so', 'contained in a result', 'therefore contained in that result',
            'had no knowledge of the proofs', 'asked for a critical reading', 'Before each group of computations', 'V^{T}', 'G_P', r'\tocheck']
    check('Y7c draft 8: number of occurrences of each phrase objected to, and of the open marks', [d8.count(x) for x in GONE], [0] * len(GONE))
    NEW = [r'the site $2N$ is the mirror image of the site $1$',
           r'$\rho(ux)=u^{-1}\rho(x)$',
           r'has no fixed vector other than zero',
           r'that no smaller power of $U_F$ is a multiple of the identity follows from the order $2(N+1)$ of the matrix',
           r'so $\operatorname{tr}V=a' + "'" + r'+b' + "'" + r'i$ with rational',
           r'let $V^{m}=c$ for an integer $m\ge1$',
           r'For the principal computations the expected outcome was written down and dated before the run',
           r'It proposed the statement of Theorem~\ref{thm:free} with numerical evidence',
           r'Four such audits were made']
    check('Y7d draft 8: the sentences that answer the findings, each once', [d8.count(x) for x in NEW], [1] * len(NEW))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
