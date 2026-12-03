#!/usr/bin/env python3
# facts3o_paper_tables.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# The numbers of the paper draft.  The script reads the stored results of two kept scripts
# (facts3_table.json from facts3_t3_pred.py, facts3b_ring_out.txt from facts3b_ring.py),
# recomputes the orders P(N) for N = 2 to 41 and L(C) for C = 2 to 130 by a second, short
# implementation (not the periods with their signs), checks the figures that the
# new text of the paper quotes, and writes the two tables as LaTeX.
#
# Usage:  python3 facts3o_paper_tables.py [facts3_table.json [facts3b_ring_out.txt [OUT.tex]]]
# Defaults: the two stored files in the current folder, output paper/tables_generated.tex.
# Standard library only.

import hashlib
import json
import math
import os
import re
import sys
import time

T0 = time.time()
RES = {'PASS': 0, 'WARN': 0, 'FAIL': 0}


def check(label, got, expected, tol=0):
    tag = 'PASS' if got == expected else 'FAIL'
    RES[tag] += 1
    print('[%s] %s: got %s, expected %s (tol %s)' % (tag, label, got, expected, tol))


# ---------------------------------------------------------------- second implementation

def chain_P_orbit(N):
    """Order of M = [[1+A,1],[1,0]] over F_2 as the period of the orbit of (e_1|0).
    The vector (e_1|0) is cyclic for M: an element p(B^)+r(B^)M of F_2[M] sends it to
    (p(B)e_1 + r(B)Be_1 | r(B)e_1), which is zero only for p(B)=r(B)=0, e_1 being cyclic for B=1+A."""
    mask = (1 << N) - 1
    x, z = 1, 0
    n = 0
    while True:
        x, z = (x ^ ((x << 1) & mask) ^ (x >> 1) ^ z), x
        n += 1
        if x == 1 and z == 0:
            return n


def rmul(a, b, C):
    """Product in F_2[u]/(u^C - 1); bit j is the coefficient of u^j."""
    mask = (1 << C) - 1
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a = ((a << 1) & mask) | (a >> (C - 1))
    return r


def mmul(X, Y, C):
    a, b, c, d = X
    e, f, g, h = Y
    return (rmul(a, e, C) ^ rmul(b, g, C), rmul(a, f, C) ^ rmul(b, h, C),
            rmul(c, e, C) ^ rmul(d, g, C), rmul(c, f, C) ^ rmul(d, h, C))


def mpow(X, n, C):
    R = (1, 0, 0, 1)
    while n:
        if n & 1:
            R = mmul(R, X, C)
        X = mmul(X, X, C)
        n >>= 1
    return R


def primes_of(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def ring_order_is(C, L):
    """True when the order of M_C = [[1+u+1/u,1],[1,0]] over F_2[u]/(u^C-1) is exactly L."""
    T = 1 ^ (1 << 1) ^ (1 << (C - 1))      # for C = 2 the two shifts cancel and T = 1
    M = (T, 1, 1, 0)
    one = (1, 0, 0, 1)
    if mpow(M, L, C) != one:
        return False
    return all(mpow(M, L // p, C) != one for p in primes_of(L))


# ---------------------------------------------------------------- input

args = sys.argv[1:]
f_chain = args[0] if len(args) > 0 else 'facts3_table.json'
f_ring = args[1] if len(args) > 1 else 'facts3b_ring_out.txt'
f_out = args[2] if len(args) > 2 else os.path.join('paper', 'tables_generated.tex')

print('facts3o_paper_tables.py   python %s' % sys.version.split()[0])
print('input: %s   %s' % (os.path.basename(f_chain), os.path.basename(f_ring)))
print()

with open(f_chain) as fh:
    chain = {int(k): r for k, r in json.load(fh).items()}

ring = {}
quoted = {}
pat = re.compile(r'^\s+(\d+)\s+exact (\d+)\s+formula (\d+)(?:\s+quoted (\d+))?\s*$')
with open(f_ring) as fh:
    for line in fh:
        m = pat.match(line)
        if m:
            C = int(m.group(1))
            ring[C] = (int(m.group(2)), int(m.group(3)))
            if m.group(4) is not None:
                quoted[C] = int(m.group(4))

NMAX_TAB = 41
CMAX_TAB = 49

# ---------------------------------------------------------------- S1 the chain

print('S1  the chain: stored results of facts3_t3_pred.py')
check('S1a stored sizes N', (min(chain), max(chain), len(chain)), (2, 128, 127))
agree = sum(1 for N in range(2, NMAX_TAB + 1) if chain_P_orbit(N) == chain[N]['P'])
check('S1b order of M by the orbit of a cyclic vector equals the stored P, N = 2 to %d' % NMAX_TAB,
      agree, NMAX_TAB - 1)
rule = sum(1 for N, r in chain.items() if r['T'] == r['P'] * (2 if (N + 1) % 3 == 0 else 1))
check('S1c stored period T equals 2P when 3 divides N+1 and P otherwise, N = 2 to 128', rule, 127)
check('S1d the nine values of Anand, Valluri and Ghose, N = 2 to 10',
      [chain[N]['T'] for N in range(2, 11)], [8, 12, 10, 48, 18, 24, 56, 60, 62])

fam = {'2^v, v>=2: 3(N+1)': [], '3*2^v, v>=1: 8(N+1)': [], '5*2^v, v>=1: 6(N+1)': [],
       '7*2^v, v>=1: 18(N+1)/7': []}
for N, r in sorted(chain.items()):
    n1 = N + 1
    v = (n1 & -n1).bit_length() - 1
    q = n1 >> v
    if q == 1 and v >= 2:
        fam['2^v, v>=2: 3(N+1)'].append(r['T'] == 3 * n1)
    if q == 3 and v >= 1:
        fam['3*2^v, v>=1: 8(N+1)'].append(r['T'] == 8 * n1)
    if q == 5 and v >= 1:
        fam['5*2^v, v>=1: 6(N+1)'].append(r['T'] == 6 * n1)
    if q == 7 and v >= 1:
        fam['7*2^v, v>=1: 18(N+1)/7'].append(7 * r['T'] == 18 * n1)
check('S1e the four families of the corollary on the stored periods (sizes, all true)',
      [(k, len(vv), all(vv)) for k, vv in fam.items()],
      # first run: the number of sizes of the first family was typed as 5 and the check failed on that
      # count alone; N+1 = 4, 8, 16, 32, 64, 128 are six sizes.  The expectation is corrected here.
      [('2^v, v>=2: 3(N+1)', 6, True), ('3*2^v, v>=1: 8(N+1)', 5, True),
       ('5*2^v, v>=1: 6(N+1)', 4, True), ('7*2^v, v>=1: 18(N+1)/7', 4, True)])
check('S1f the two neighbouring periods quoted in the text, N = 39 and N = 40',
      (chain[39]['T'], chain[40]['T']), (240, 2097150))
print('      largest period in the printed range N = 2 to %d: %d at N = %d'
      % (NMAX_TAB, max(chain[N]['T'] for N in range(2, NMAX_TAB + 1)),
         max(range(2, NMAX_TAB + 1), key=lambda N: chain[N]['T'])))
print()

# ---------------------------------------------------------------- S2 the ring

print('S2  the ring: stored results of facts3b_ring.py')
check('S2a stored circumferences C, and exact order equal to the formula at each',
      (min(ring), max(ring), len(ring), sum(1 for e, f in ring.values() if e == f)),
      (2, 130, 129, 129))
TABLE1 = [3, 6, 12, 12, 30, 24, 18, 24, 84, 60, 186, 48, 126, 36, 1020, 48, 510, 168, 1026, 120,
          2340, 372, 12282, 96]
check('S2b the 24 values of Table 1 of Stephen et al. sit at the even C from 2 to 48',
      (sorted(quoted) == list(range(2, 49, 2)), [quoted[C] for C in sorted(quoted)] == TABLE1,
       all(ring[C][0] == quoted[C] for C in quoted)), (True, True, True))
# The range of S2c was C = 2 to 49 until the third audit (finding U1): the figures quoted in the text
# beyond the printed table (3C/2 at 64 and 128, the 94 sizes, the largest order) were then read from
# the stored results only.  The second implementation now covers every C to 130.
agree = sum(1 for C in range(2, 131) if ring_order_is(C, ring[C][0]))
check('S2c M^L = 1 and M^(L/p) not 1 for every prime p of L, with L the stored order, C = 2 to 130',
      agree, 129)
check('S2d L(C) at C = 4, 8, 16, 32, 64, 128 (3C/2)',
      [ring[C][0] for C in (4, 8, 16, 32, 64, 128)], [6, 12, 24, 48, 96, 192])
above = [C for C in range(3, 131) if ring[C][0] > 12 * C]
check('S2e sizes 3 to 130 with L(C) above 12 C: number, first, L at the first',
      (len(above), above[0], ring[above[0]][0]), (94, 15, 510))
cor = sum(1 for N in range(2, 65)
          if ring[2 * (N + 1)][0] == math.lcm(3, chain[N]['P']))
check('S2f L(2(N+1)) = lcm(3, P(N)) on the stored values, N = 2 to 64', cor, 63)
check('S2g the two neighbouring orders quoted in the text, C = 47 and C = 48',
      (ring[47][0], ring[48][0]), (25165821, 96))
cols = 0
for C in range(3, 13):
    T = 1 ^ (1 << 1) ^ (1 << (C - 1))
    bm = (1, 0, 1, 1)                                   # the matrix b = [[1,0],[1,1]], its own inverse
    a11, a12, a21, a22 = mmul(mmul(bm, (T, 1, 1, 0), C), bm, C)
    if (a11, a21) == ((1 << 1) ^ (1 << (C - 1)), T) and (a12, a22) == (1, 1):
        cols += 1
check('S2i b M_C b^-1 has the first column (u + 1/u | 1 + u + 1/u) and the second column (1 | 1), C = 3 to 12',
      cols, 10)
big = max(range(3, 131), key=lambda C: ring[C][0])
check('S2h the largest order for C = 3 to 130 (the size and the order), quoted in the section on earlier work',
      (big, ring[big][0]), (121, 108086391056891901))
print('      largest order in the printed range C = 2 to %d: %d at C = %d'
      % (CMAX_TAB, max(ring[C][0] for C in range(2, CMAX_TAB + 1)),
         max(range(2, CMAX_TAB + 1), key=lambda C: ring[C][0])))
print()

# ---------------------------------------------------------------- S3 the tables

print('S3  the tables')


def block_table(cells, nblocks, head):
    rows = len(cells) // nblocks
    out = [r'\begin{tabular}{' + r'@{\qquad}'.join(['rr'] * nblocks) + '}', r'\hline',
           ' & '.join([head] * nblocks) + r'\\', r'\hline']
    for i in range(rows):
        out.append(' & '.join('%s & %s' % cells[i + b * rows] for b in range(nblocks)) + r'\\')
    out.append(r'\hline')
    out.append(r'\end{tabular}')
    return out


chain_cells = []
for N in range(2, NMAX_TAB + 1):
    t = str(chain[N]['T'])
    chain_cells.append((str(N), '$%s^{\\dagger}$' % t if (N + 1) % 3 == 0 else '$%s$' % t))
ring_cells = [(str(C), '$%d$' % ring[C][0]) for C in range(2, CMAX_TAB + 1)]

tex = [r'% tables_generated.tex   written by facts3o_paper_tables.py; not to be edited by hand',
       r'\begin{table}[t]', r'\centering']
tex += block_table(chain_cells, 4, r'$N$ & $\Trec$')
tex += [r'\caption{The recurrence period $\Trec(N)$ of the chain \eqref{eq:model} at $J=g=h=b_1=b_N=\pi/4$, '
        r'from Theorems~\ref{thm:A} and \ref{thm:B}. A dagger marks the sizes with $3\mid N+1$, where the period is '
        r'$2P(N)$; at the other sizes it is $P(N)$. The values for $N=2$ to $10$ are those of Ref.~\cite{AVG}.}',
        r'\label{tab:chain}', r'\end{table}', '',
        r'\begin{table}[t]', r'\centering']
tex += block_table(ring_cells, 4, r'$C$ & $L(C)$')
tex += [r'\caption{The order $L(C)$ of the matrix $M_C$, from Theorem~\ref{thm:C}. For $C\ge3$ it is the recurrence '
        r'period of the ring \eqref{eq:ring} (Theorem~\ref{thm:D}). The values at the even $C$ from $2$ to $48$ are '
        r'those of Table~1 of Ref.~\cite{SNBER}.}',
        r'\label{tab:ring}', r'\end{table}', '']
body = '\n'.join(tex)

check('S3a cells of the two tables (chain, ring), four blocks each',
      (len(chain_cells), len(ring_cells), len(chain_cells) % 4, len(ring_cells) % 4), (40, 48, 0, 0))
check('S3b daggers in the chain table equal the sizes with 3 dividing N+1',
      body.count(r'\dagger}$'), sum(1 for N in range(2, NMAX_TAB + 1) if (N + 1) % 3 == 0))
os.makedirs(os.path.dirname(f_out) or '.', exist_ok=True)
with open(f_out, 'w') as fh:
    fh.write(body)
print('      written: %s   md5 %s   %d bytes'
      % (f_out, hashlib.md5(body.encode()).hexdigest(), len(body.encode())))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   (%.0f s)'
      % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
sys.exit(1 if RES['FAIL'] else 0)
