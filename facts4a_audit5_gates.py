#!/usr/bin/env python3
# facts4a_audit5_gates.py   (quantum-emergence session, topic T3, 3 December 2026)
#
# The findings of the fifth audit (audit/AUDIT5_T3_paper_report.md, of draft 9), recomputed before
# draft 10 was written.
#
#   A1  E1, I3: the matrix of Eq. (9) of Ref. [13] and the coordinates
#   A2  U1, I1, G2: the chain with g = 0: the circuit, the power N+1 of the transition function,
#       the period and the phase
#   A3  E2: the operator for g = 3 pi/4 and the order of the factors
#   A4  G1: the embedding of the chain in the ring of 2(N+1) sites, with the missing step
#   A5  G2: what the appendix of Ref. [13] proves
#   A6  G3: the greatest cycle length is the order of the matrix
#   A7  U3: the two forms of the rule for the phase, and the record of who gave which
#   A8  U4: the list of the checks made without a dated prediction
#   A9  part 7 of the report: the supplements of drafts 8 and 9 rebuilt from the change lists
#   A10 the text of draft 10
#
# Usage: python3 -I facts4a_audit5_gates.py TOP TABLE.json RING_OUT.txt [RAUSSENDORF.pdf|-] [BOARD.md|-]
#   TOP: the folder with paper/ and predictions_T3_paper_stage.md.  The PDF file is data and is only
#   read, through pdftotext.  Without the PDF file or without the board the checks that need them
#   print WARN.
# Standard library only.  Coordinates of the paper: the vector of a Pauli string is (x|z), x part
# first; the matrix of a Clifford unitary U sends the vector of p to that of U p U^(-1).
# Sites are numbered from 1; site j is the bit j-1 of the index of a basis state.
#
# Predictions: PA1 to PA9, board, Entry 8, section 5, written before this script existed;
# PA10, Entry 8, section 7, written before part A10 existed.

import cmath
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}
PI4 = math.pi / 4
OMEGA = cmath.exp(1j * PI4)
TOL = 1e-9
NL = '\n'


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol), flush=True)


def warn(label, why):
    RES['WARN'] += 1
    print('[WARN] %s: got %s, expected a file (tol 0)' % (label, why), flush=True)


if len(sys.argv) not in (4, 5, 6):
    print('usage: python3 -I facts4a_audit5_gates.py TOP TABLE.json RING_OUT.txt [RAUSSENDORF.pdf|-] [BOARD.md|-]')
    sys.exit(2)
TOP = sys.argv[1]
with open(sys.argv[2]) as fh:
    TAB = json.load(fh)
TREC = {n: TAB[str(n)]['T'] for n in range(2, 129)}
P_ST = {n: (TREC[n] // 2 if (n + 1) % 3 == 0 else TREC[n]) for n in TREC}      # Theorem 2
L_ST = {}
with open(sys.argv[3]) as fh:
    for line in fh:
        mm = re.match(r'\s+(\d+)\s+exact (\d+)\s+formula (\d+)', line)
        if mm:
            L_ST[int(mm.group(1))] = int(mm.group(2))
PDF13 = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != '-' else None
BOARD = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != '-' else None


def rd(*parts):
    with open(os.path.join(TOP, *parts), encoding='utf-8') as fh:
        return fh.read()


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def popc(r):
    return bin(r).count('1')


# ---------------------------------------------------------------- dense operators by state vectors

def diag_phases(N, g, b1=PI4, bN=PI4, J=PI4):
    out = []
    for r in range(1 << N):
        s = [1 - 2 * ((r >> j) & 1) for j in range(N)]
        e = J * sum(s[j] * s[j + 1] for j in range(N - 1)) + g * sum(s) + b1 * s[0] + bN * s[N - 1]
        out.append(cmath.exp(-1j * e))
    return out


def kick(v, N, h=PI4):
    # exp(-i h Y) on every site; in the basis |0>, |1> it is [[cos h, -sin h], [sin h, cos h]]
    c, s = math.cos(h), math.sin(h)
    for j in range(N):
        m = 1 << j
        for r in range(len(v)):
            if not r & m:
                a, b = v[r], v[r | m]
                v[r] = c * a - s * b
                v[r | m] = s * a + c * b
    return v


def step_def(v, N, ph):
    # U_F = U_h exp(-iH), from the definition
    return kick([ph[r] * v[r] for r in range(len(v))], N)


def columns_def(N, g):
    ph = diag_phases(N, g)
    cols = []
    for r in range(1 << N):
        v = [0j] * (1 << N)
        v[r] = 1 + 0j
        cols.append(step_def(v, N, ph))
    return cols, ph


def hadamard_all(v, N, norm):
    # H on every site (norm = 1/sqrt 2), or the integer matrix H' = [[1,1],[1,-1]] (norm = None)
    for j in range(N):
        m = 1 << j
        for base in range(0, len(v), 2 * m):
            lo = v[base:base + m]
            hi = v[base + m:base + 2 * m]
            if norm is None:
                v[base:base + m] = [a + b for a, b in zip(lo, hi)]
                v[base + m:base + 2 * m] = [a - b for a, b in zip(lo, hi)]
            else:
                v[base:base + m] = [norm * (a + b) for a, b in zip(lo, hi)]
                v[base + m:base + 2 * m] = [norm * (a - b) for a, b in zip(lo, hi)]
    return v


def cz_signs(N):
    return [1 - 2 * (popc(r & (r >> 1)) & 1) for r in range(1 << N)]


def rev(r, N):
    return int(format(r, '0%db' % N)[::-1], 2)


def scalar_of(cols):
    # the number c if the matrix with these columns is c times the identity, else None
    c = cols[0][0]
    if abs(abs(c) - 1) > TOL:
        return None
    for r, col in enumerate(cols):
        for k, a in enumerate(col):
            if abs(a - (c if k == r else 0)) > TOL:
                return None
    return c


def conj_is(cols, N, p, q):
    # True if U p U^(-1) is a multiple of q; p = (x, z) and q = (x', z') as bit masks.
    # U p e_r = (-1)^(z.r) U e_(r^x), and q acts on a vector w by (q w)[k^x'] = (-1)^(z'.k) w[k].
    x, z = p
    xq, zq = q
    c = None
    for r in range(1 << N):
        left = cols[r ^ x]
        sl = 1 - 2 * (popc(z & r) & 1)
        w = cols[r]
        for k in range(1 << N):
            a = sl * left[k ^ xq]
            b = (1 - 2 * (popc(zq & k) & 1)) * w[k]
            if c is None:
                if abs(b) > TOL:
                    c = a / b
                    if abs(abs(c) - 1) > TOL:
                        return False
                elif abs(a) > TOL:
                    return False
            elif abs(a - c * b) > TOL:
                return False
    return True


def nb(j, N):
    # the bit mask of A e_j for the path of N sites (sites from 0 here)
    m = 0
    if j > 0:
        m |= 1 << (j - 1)
    if j < N - 1:
        m |= 1 << (j + 1)
    return m


print('facts4a_audit5_gates.py: the findings of the fifth audit')
print()

# ---------------------------------------------------------------- A1
print('A1  E1, I3: the matrix of Eq. (9) of Ref. [13] and the coordinates')
ok_u, ok_t, ok_u_alt, ok_t_alt = [], [], [], []
for N in range(2, 7):
    cols_u, _ = columns_def(N, 0.0)
    cz = cz_signs(N)
    cols_t = []
    for r in range(1 << N):
        v = [0] * (1 << N)
        v[r] = 1
        v = hadamard_all(v, N, None)
        cols_t.append([complex(cz[k] * v[k]) / 2 ** (N / 2) for k in range(1 << N)])
    a = b = True
    for j in range(N):
        e = 1 << j
        # M_0 = [[A,1],[1,0]] on (x|z): X_j -> (A e_j | e_j), Z_j -> (e_j | 0)
        a = a and conj_is(cols_u, N, (e, 0), (nb(j, N), e)) and conj_is(cols_u, N, (0, e), (e, 0))
        # [[0,1],[1,A]] on (x|z): X_j -> (0 | e_j), Z_j -> (e_j | A e_j)
        b = b and conj_is(cols_t, N, (e, 0), (0, e)) and conj_is(cols_t, N, (0, e), (e, nb(j, N)))
    ok_u.append(a)
    ok_t.append(b)
    # the other assignment fails already on X_1
    ok_u_alt.append(conj_is(cols_u, N, (1, 0), (0, 1)))
    ok_t_alt.append(conj_is(cols_t, N, (1, 0), (nb(0, N), 1)))
check('A1a U_F with g = 0 (from the definition) acts on (x|z) by M_0 = [[A,1],[1,0]], N = 2..6', ok_u, [True] * 5)
check('A1b T = (CZ on bonds)(H on sites) acts on (x|z) by [[0,1],[1,A]], that is on (z|x) by C = [[A,1],[1,0]], N = 2..6', ok_t, [True] * 5)
check('A1c the exchanged assignments hold (U_F by [[0,1],[1,A]], T by [[A,1],[1,0]] on (x|z)), N = 2..6', [ok_u_alt, ok_t_alt], [[False] * 5, [False] * 5])


def mat_mul(X, Y, n):
    # matrices over F_2 as lists of row bit masks (bit k of row i is the entry (i, k))
    out = []
    for i in range(n):
        row, acc, k = X[i], 0, 0
        while row:
            if row & 1:
                acc ^= Y[k]
            row >>= 1
            k += 1
        out.append(acc)
    return out


inv_ok, differs = [], []
for N in range(2, 65):
    A = [nb(j, N) for j in range(N)]
    M0 = [A[j] | (1 << (N + j)) for j in range(N)] + [1 << j for j in range(N)]              # [[A,1],[1,0]]
    FMF = [1 << (N + j) for j in range(N)] + [(1 << j) | (A[j] << N) for j in range(N)]      # [[0,1],[1,A]]
    ident = [1 << i for i in range(2 * N)]
    inv_ok.append(mat_mul(M0, FMF, 2 * N) == ident and mat_mul(FMF, M0, 2 * N) == ident)
    differs.append(FMF != M0)
check('A1d over F_2, N = 2..64: M_0 with the halves exchanged is the inverse of M_0 [all, number of sizes]', [all(inv_ok), len(inv_ok)], [True, 63])
check('A1e over F_2, N = 2..64: M_0 with the halves exchanged differs from M_0 [all]', all(differs), True)
print()

# ---------------------------------------------------------------- A2
print('A2  U1, I1, G2: the chain with g = 0')
dev, periods, phases, phase_want = [], [], [], []
for N in range(2, 8):
    cols_u, ph = columns_def(N, 0.0)
    cz = cz_signs(N)
    worst = 0.0
    for r in range(1 << N):
        v = [0j] * (1 << N)
        v[r] = cz[r] + 0j                              # CZ on every bond
        v = hadamard_all(v, N, 1 / math.sqrt(2))       # then H on every site
        f = OMEGA ** (-(N + 1))
        worst = max(worst, max(abs(f * v[k] - cols_u[r][k]) for k in range(1 << N)))
    dev.append(worst < TOL)
    cols = [list(c) for c in cols_u]
    least, cval = None, None
    for n in range(1, 2 * (N + 1) + 1):
        if n > 1:
            cols = [step_def(c, N, ph) for c in cols]
        c = scalar_of(cols)
        if c is not None:
            least, cval = n, c
            break
    periods.append(least)
    want = (-1j) ** ((N + 1) ** 2)
    phase_want.append('1' if abs(want - 1) < TOL else '-i' if abs(want + 1j) < TOL else '?')
    phases.append(abs(cval - want) < TOL if cval is not None else False)
check('A2a U_F with g = 0 from the definition equals omega^(-(N+1)) (H on sites)(CZ on bonds), N = 2..7', dev, [True] * 6, TOL)
check('A2d least n with U_F^n a multiple of the identity (g = 0, from the definition), N = 2..7', periods, [2 * (N + 1) for N in range(2, 8)])
check('A2d the multiple is (-i)^((N+1)^2), N = 2..7', phases, [True] * 6, TOL)
check('A2d its values: -i for even N, 1 for odd N', phase_want, ['-i', '1', '-i', '1', '-i', '1'])

signs = []
for N in range(2, 9):
    cz = cz_signs(N)
    good = True
    sg = set()
    for r in range(1 << N):
        v = [0] * (1 << N)
        v[r] = 1
        for _ in range(N + 1):
            v = hadamard_all(v, N, None)
            v = [cz[k] * v[k] for k in range(1 << N)]
        t = rev(r, N)
        val = v[t]
        if abs(val) != 2 ** (N * (N + 1) // 2) or any(v[k] for k in range(1 << N) if k != t):
            good = False
        sg.add(1 if val > 0 else -1)
    signs.append([good, sorted(sg)])
check('A2b exact integers: ((CZ on bonds)(H\' on sites))^(N+1) = + 2^(N(N+1)/2) R, N = 2..8 [exact, signs found]', signs, [[True, [1]]] * 7)
single = []
for N in range(9, 17):
    cz = cz_signs(N)
    v = [0] * (1 << N)
    v[0] = 1
    for _ in range(N + 1):
        v = hadamard_all(v, N, None)
        v = [cz[k] * v[k] for k in range(1 << N)]
    single.append(v[0] == 2 ** (N * (N + 1) // 2) and not any(v[1:]))
check('A2c exact integers: the same power sends |0...0> to + 2^(N(N+1)/2) |0...0>, N = 9..16', single, [True] * 8)
check('A2e the reflection is not the identity: it moves the basis state with one qubit raised at site 1, N = 2..16', [rev(1, N) != 1 for N in range(2, 17)], [True] * 15)
print()

# ---------------------------------------------------------------- A3
print('A3  E2: the operator for g = 3 pi/4')
eq_left, eq_z, prop_right = [], [], []
for N in range(2, 8):
    cols_f, _ = columns_def(N, PI4)
    cols_3, _ = columns_def(N, 3 * PI4)
    full = (1 << N) - 1
    f = (-1j) ** N
    w1 = w2 = 0.0
    for r in range(1 << N):
        for k in range(1 << N):
            w1 = max(w1, abs(cols_3[r][k] - f * cols_f[r][k ^ full]))                        # (prod X) U_F
            w2 = max(w2, abs(cols_3[r][k] - f * (1 - 2 * (popc(r) & 1)) * cols_f[r][k]))      # U_F (prod Z)
    eq_left.append(w1 < TOL)
    eq_z.append(w2 < TOL)
    # is it a multiple of U_F (prod X)?  (U_F prod X) e_r = U_F e_(r ^ full)
    c, prop = None, True
    for r in range(1 << N):
        for k in range(1 << N):
            a, b = cols_3[r][k], cols_f[r ^ full][k]
            if c is None and abs(b) > TOL:
                c = a / b
            if c is not None and abs(a - c * b) > TOL:
                prop = False
                break
        if not prop:
            break
    prop_right.append(prop)
check('A3a the operator for g = 3 pi/4 equals (-i)^N (prod X) U_F, N = 2..7', eq_left, [True] * 6, TOL)
check('A3b it equals (-i)^N U_F (prod Z), N = 2..7', eq_z, [True] * 6, TOL)
check('A3c it is a multiple of U_F (prod X), N = 2..7', prop_right, [False] * 6, TOL)
fixed = []
for N in range(2, 65):
    ones = (1 << N) - 1
    img_x = ones
    for j in range(N):
        img_x ^= nb(j, N)                # (1 + A) applied to the vector of ones
    fixed.append((img_x, ones) == (ones, 0))
check('A3d over F_2, N = 2..64: M fixes the vector of prod X [any]', any(fixed), False)
print()

# ---------------------------------------------------------------- A4
print('A4  G1: the embedding of the chain in the ring of 2(N+1) sites')
bad = 0
count = 0
for N in range(2, 65):
    n = 2 * (N + 1)
    mask = (1 << n) - 1
    for j in range(1, N + 1):
        w = (1 << j) | (1 << (n - j))
        y = w ^ ((w << 1) & mask) ^ (w >> (n - 1)) ^ (w >> 1) ^ ((w & 1) << (n - 1))
        inv = all(((y >> k) & 1) == ((y >> ((n - k) % n)) & 1) for k in range(n))
        ends = ((y >> 0) & 1, (y >> (N + 1)) & 1) == (0, 0)
        want = {j} | ({j - 1} if j > 1 else set()) | ({j + 1} if j < N else set())
        inner = {k for k in range(1, N + 1) if (y >> k) & 1} == want
        count += 1
        if not (inv and ends and inner):
            bad += 1
check('A4a N = 2..64: the images of the vectors e_j + e_(-j) under 1 + u + 1/u are invariant, vanish at 0 and N+1, and have the entries of (1 + A) e_j at the sites 1..N [failures, vectors]', [bad, count], [0, sum(range(2, 65))])
print()

# ---------------------------------------------------------------- A5
print('A5  G2: what the appendix of Ref. [13] proves')
if PDF13 is None:
    warn('A5a the appendix of Ref. [13] states what it proves as the action on X and Z', 'no file')
else:
    txt = re.sub(r'\s+', '', subprocess.run(['pdftotext', PDF13, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace'))
    check('A5a the file of Ref. [13] has "What needs to be shown is" [count]', txt.count('Whatneedstobeshownis'), 1)
print()

# ---------------------------------------------------------------- A6
print('A6  G3: the greatest cycle length is the order of the matrix')


def max_cycle(nbits, step):
    seen = bytearray(1 << nbits)
    best = 0
    for s in range(1 << nbits):
        if seen[s]:
            continue
        n, t = 0, s
        while not seen[t]:
            seen[t] = 1
            t = step(t)
            n += 1
        best = max(best, n)
    return best


ring_got, glid_got, chain_got = [], [], []
for C in range(3, 10):
    m = (1 << C) - 1

    def rot(x, C=C, m=m):
        return (((x << 1) & m) | (x >> (C - 1))) ^ ((x >> 1) | ((x & 1) << (C - 1)))

    ring_got.append(max_cycle(2 * C, lambda s, C=C, m=m: (((s >> C) ^ rot(s >> C) ^ (s & m)) << C) | (s >> C)))
    glid_got.append(max_cycle(2 * C, lambda s, C=C, m=m: ((rot(s >> C) ^ (s & m)) << C) | (s >> C)))
for N in range(2, 10):
    m = (1 << N) - 1
    chain_got.append(max_cycle(2 * N, lambda s, N=N, m=m: ((((s >> N) ^ (((s >> N) << 1) & m) ^ ((s >> N) >> 1)) ^ (s & m)) << N) | (s >> N)))
check('A6a ring rule, C = 3..9: greatest cycle length over all states against the stored order L(C)', ring_got, [L_ST[C] for C in range(3, 10)])
check('A6b rule with u + 1/u, C = 3..9: greatest cycle length against C (even C), 2C (odd C)', glid_got, [C if C % 2 == 0 else 2 * C for C in range(3, 10)])
check('A6c chain, N = 2..9: greatest cycle length against the stored order P(N)', chain_got, [P_ST[N] for N in range(2, 10)])
print()

# ---------------------------------------------------------------- A7
print('A7  U3: the two forms of the rule for the phase')


def jacobi(a, n):
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


agree, units = 0, 0
for N in range(2, 129):
    T = TREC[N]
    k1 = ((3 * N + 1) * T + (4 if N % 6 == 0 else 0)) % 8        # (-1)^[6 | N] omega^((3N+1) T)
    if T % 4 == 0:
        k2 = 0
    else:
        jc = jacobi(3, N + 1)
        units += 1 if jc in (1, -1) else 0
        k2 = (-T + (0 if jc == 1 else 4)) % 8                    # (3 | N+1) (-i)^(T/2)
    agree += 1 if k1 == k2 else 0
check('A7a N = 2..128: the form (-1)^[6 | N] omega^((3N+1) T) equals the form with the Jacobi symbol [sizes that agree, sizes with T = 2 mod 4 and a symbol +-1]', [agree, units], [127, sum(1 for N in range(2, 129) if TREC[N] % 4 == 2)])
NEEDLES = ['### 12. The phase: result of the gate facts3w (written at 21:09 by the clock of the script)',
           'U_F^T_rec = (-1)^[6 | N] omega^((3N+1) T_rec)',
           '### 15. The report of the fresh agent arrived at 21:31',
           'with the form gamma = (3 | N+1) (-i)^(T/2) (Jacobi symbol)',
           'now with the Jacobi form that the agent proposed']
if BOARD is None:
    for k in range(3):
        warn('A7%s the record: the form of the session at 21:09, the form of the agent at 21:31, the form taken into the paper' % 'bcd'[k], 'no board')
else:
    with open(BOARD, encoding='utf-8') as fh:
        bt = fh.read()
    e6 = bt[bt.index('## Entry 6 ('):bt.index('## Entry 7 (')]
    s12 = e6[e6.index(NEEDLES[0]):e6.index('### 13. ')]
    s15 = e6[e6.index(NEEDLES[2]):e6.index('### 16. ')]
    s18 = e6[e6.index('### 18. '):e6.index('### 19. ')]
    check('A7b the record, Entry 6, section 12 (21:09): the rule in the form of the session [count]', s12.count(NEEDLES[1]) >= 1, True)
    check('A7c the record, Entry 6, section 15 (21:31): the report of the agent with the Jacobi form [count]', s15.count(NEEDLES[3]), 1)
    check('A7d the record, Entry 6, section 18: the form taken into the paper is that of the agent [count]', s18.count(NEEDLES[4]), 1)
print()

# ---------------------------------------------------------------- A8
print('A8  U4: the list of the checks made without a dated prediction')
pred = rd('predictions_T3_paper_stage.md')
check('A8a the extract of the predictions has a part B with these checks [count of the heading]', pred.count('## B. Checks that were added and run without a dated prediction'), 1)
print()

# ---------------------------------------------------------------- A9
print('A9  the supplements of drafts 8 and 9 rebuilt from the change lists')


def bibblock(t):
    return t[t.index(r'\begin{thebibliography}'):t.index(r'\end{thebibliography}') + len(r'\end{thebibliography}')]


def supplement_entries(listing):
    lines = listing.split(NL)
    k = lines.index('SUPPLEMENT')
    out = []
    while k < len(lines):
        mm = re.match(r'S(\d+)\. (.*)$', lines[k])
        if mm:
            places = re.search(r'\[(\d+) places\]$', lines[k])
            assert lines[k + 1].startswith('   old: ') and lines[k + 2].startswith('   new: ')
            old = lines[k + 1][len('   old: '):].replace(r' \n ', NL)
            new = lines[k + 2][len('   new: '):].replace(r' \n ', NL)
            out.append((old, new, int(places.group(1)) if places else 1))
            k += 3
        else:
            k += 1
    return out


def rebuild(sup_old, paper_new, listing):
    t = rd('paper', sup_old)
    ent = supplement_entries(rd('paper', listing))
    counts = []
    for old, new, n in ent:
        counts.append(t.count(old) == n)
        t = t.replace(old, new)
    t = t.replace(bibblock(t), bibblock(rd('paper', paper_new)))
    return len(ent), all(counts), md5(t)


n8, c8, m8 = rebuild('T3_supplement_d7.tex', 'T3_paper_d8.tex', 'changes_d7_to_d8.txt')
n9, c9, m9 = rebuild('T3_supplement_d8.tex', 'T3_paper_d9.tex', 'changes_d8_to_d9.txt')
check('A9a supplement of draft 8 from that of draft 7 by the list [entries, each old text found the stated number of times, md5]', [n8, c8, m8], [5, True, '9e80aa3b4cbe37ec0a465f5f688a1e68'])
check('A9b supplement of draft 9 from that of draft 8 by the list [entries, each old text found the stated number of times, md5]', [n9, c9, m9], [4, True, 'adc1cb9b389f483bd7cf6a1c4726a168'])
check('A9c the files of drafts 8 and 9 in paper/ have these md5 sums', [md5(rd('paper', 'T3_supplement_d8.tex')), md5(rd('paper', 'T3_supplement_d9.tex'))], ['9e80aa3b4cbe37ec0a465f5f688a1e68', 'adc1cb9b389f483bd7cf6a1c4726a168'])
print()

# ---------------------------------------------------------------- A10
print('A10 the text of draft 10')
URL = 'https://github.com/chh-simulations/kicked-ising-recurrence'
d9, d10 = rd('paper', 'T3_paper_d9.tex'), rd('paper', 'T3_paper_d10.tex')
s10 = rd('paper', 'T3_supplement_d10.tex')
NEW = ['Entry for entry it is the matrix of Eq.~(9)',
       r'is, up to a phase, the product $\bigl(\prod_jX_j\bigr)U_F$',
       r'so this phase is $1$ or $-1$ and $T^{2(N+1)}$ is the identity',
       r'is not a multiple of the identity for $N\ge2$',
       'Indeed, the multiplication commutes with the reflection',
       'the maximal cycle length is the order of the map',
       r'The Jacobi symbol $\bigl(\tfrac{3}{N+1}\bigr)$ is $1$ if',
       'with a list of the checks that were made without one',
       'Five such audits were made',
       r'the form of Theorem~\ref{thm:phase} with the Jacobi symbol is the one that agent gave',
       r'and for $g=0$ (Sec.~\ref{sec:related})',
       URL]
check('A10a draft 10: the sentences that answer the findings and the address of the repository, each once', [d10.count(x) for x in NEW], [1] * len(NEW))
GONE = ['with the two halves of the coordinates exchanged it is the matrix', r'that for $g=\pi/4$ times the Pauli string',
        r'\eqref{eq:g0} adds the phase', 'Four such audits', 'the four audits', 'and not for the other fields of',
        '2 December 2026', r'\tocheck']
check('A10b draft 10: phrases of draft 9 that are replaced, the old date and open marks', [d10.count(x) for x in GONE], [0] * len(GONE))
SNEW = ['draft 10, 3 December 2026', 'changed by the patches d7 to d10', 'The five auditors', r'audit/auditor5\_files', URL]
SGONE = ['2 December 2026', 'The four auditors', 'the four audits']
check('A10c supplement of draft 10: new phrases once each, the gate named at least twice, old phrases gone',
      [[s10.count(x) for x in SNEW], s10.count(r'\texttt{facts4a}') >= 2, [s10.count(x) for x in SGONE]], [[1] * len(SNEW), True, [0] * len(SGONE)])


def envs(t):
    return [t.count(r'\begin{%s}' % e) for e in ('thm', 'lem', 'cor', 'rem')]


def labels(t):
    return re.findall(r'\\label\{([^}]+)\}', t)


check('A10d draft 10: numbers of theorems, lemmas, corollaries, remarks; labels and reference list as in draft 9; entries of the list',
      [envs(d10), labels(d10) == labels(d9), bibblock(d10) == bibblock(d9), bibblock(d10).count(r'\bibitem{')], [[10, 17, 4, 4], True, True, 19])
lst = rd('paper', 'changes_d9_to_d10.txt')
check('A10e the change list of draft 10: replacements in the paper and in the supplement, and the md5 sums of the two drafts as the files have them',
      [len(re.findall(r'(?m)^\d+\. ', lst)), len(re.findall(r'(?m)^S\d+\. ', lst)), md5(d10) in lst, md5(s10) in lst], [17, 7, True, True])
print()


print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
