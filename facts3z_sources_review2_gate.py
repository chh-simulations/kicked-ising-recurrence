#!/usr/bin/env python3
# facts3z_sources_review2_gate.py   (quantum-emergence session, topic T3, 2 December 2026)
#
# The two sources that the author supplied as files on 2 December, and the points of the second
# review (audit/REVIEW2_T3_paper_draft8_review.txt), recomputed before draft 9 was written.
#
#   Z1  Martin, Odlyzko and Wolfram (1984): the passages of Secs. 4E and 4F that the paper uses
#   Z2  Raussendorf (2005), arXiv:quant-ph/0505122v2: the passages that the paper uses
#   Z3  his remark 2 (the signal of the total spin), recomputed, and what it gives for the period
#   Z4  his Eq. (9), the matrix of the transition function
#   Z5  the rule with x + 1/x on a ring, the statement of 1984 for two values per site
#   Z6  the embedding of the chain in the ring of 2N + 2 sites
#   Z7  the points of the second review
#   Z8  the text of draft 9
#
# Usage: python3 -I facts3z_sources_review2_gate.py TOP TABLE.json RING_OUT.txt MOW.pdf RAUSSENDORF.pdf
#   TOP: the folder with clifford.py and paper/.  The two PDF files are data and are only read,
#   through pdftotext.  The file of 1984 is a scan: its text layer has errors of recognition
#   (for instance "IIN" for the maximal cycle length), so the needles avoid the formulas; the
#   formula for the rule with x + 1/x was read on the page image (board, Entry 7, section 2).
# Standard library and clifford.py.
#
# Predictions: PZ1 to PZ8, board, Entry 7, section 5, written before this script existed.

import importlib.util
import json
import os
import re
import subprocess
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


if len(sys.argv) != 6:
    print('usage: python3 -I facts3z_sources_review2_gate.py TOP TABLE.json RING_OUT.txt MOW.pdf RAUSSENDORF.pdf')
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
P_ST = {n: (TREC[n] // 2 if (n + 1) % 3 == 0 else TREC[n]) for n in TREC}      # Theorem 2


def squash(path):
    out = subprocess.run(['pdftotext', path, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    return re.sub(r'\s+', '', out)


def counts(text, needles):
    return [text.count(x) for x in needles]


print('facts3z_sources_review2_gate.py: two sources supplied as files, and the second review')
print()

# ---------------------------------------------------------------- Z1
print('Z1  Martin, Odlyzko and Wolfram, Commun. Math. Phys. 93, 219 (1984), text layer with white space removed   [PZ1]')
mow = squash(sys.argv[4])
N1 = ['E.HigherOrderCellularAutomata', 'isreversibleforallNandk', 'proofisstraightforwardwhenk=2', 'asomewhatinvolvedanalysisnotperformedhere',
      'between3and30are:', 'F.OtherBoundaryConditions', '2N+2systemwithperiodicboundaryconditions', 'sothatonemusthave']
check('Z1a the heading of Sec. 4E; "is reversible for all N and k"; "(The proof is straightforward when k=2.)"; "a somewhat involved analysis not '
      'performed here"; "between 3 and 30 are:"; the heading of Sec. 4F; "2N + 2 system with periodic boundary conditions"; "so that one must have": each once',
      counts(mow, N1), [1] * len(N1))
a, b = mow.index('between3and30are:') + len('between3and30are:'), mow.index('F.OtherBoundaryConditions')
nums = [int(x) for x in re.findall(r'\d+', mow[a:b])]
check('Z1b the numbers between "between 3 and 30 are:" and the heading of Sec. 4F: how many, and whether they are the stored L(3) to L(30)',
      (len(nums), nums == [L_ST[c] for c in range(3, 31)]), (28, True))
check('Z1c the order of the passages: Sec. 4E, the reversible second-order rules, the proof for k = 2, the list, Sec. 4F, the embedding',
      [mow.index(x) for x in ('E.HigherOrderCellularAutomata', 'isreversibleforallNandk', 'proofisstraightforwardwhenk=2', 'between3and30are:',
                              'F.OtherBoundaryConditions', '2N+2systemwithperiodicboundaryconditions')] ==
      sorted(mow.index(x) for x in ('E.HigherOrderCellularAutomata', 'isreversibleforallNandk', 'proofisstraightforwardwhenk=2', 'between3and30are:',
                                    'F.OtherBoundaryConditions', '2N+2systemwithperiodicboundaryconditions')), True)
print()

# ---------------------------------------------------------------- Z2
print('Z2  Raussendorf, arXiv:quant-ph/0505122v2, text layer with white space removed   [PZ2]')
rau = squash(sys.argv[5])
N2 = ['arXiv:quant-ph/0505122v211Nov2005',
      'LetusfirstobservethatTN+1=R,(3)whereRisthereflectionoperatorthatsendsthestateofthequbitchainintoitsmirrorimage',
      'Aproofof(3)isgivenintheappendix',
      'constituteshalfaclockcycleoftheautomaton',
      'takes2(N+1)timestepswhereNisthelengthofthechain',
      'ThisQCAtransitionfunctionhaspreviouslybeendiscussedin[9]',
      'istheadjacencymatrixoftheinteractiongraph(thelinegraph)',
      'carriesacharacteristicsignatureofN,namely',
      '(tmodN+1)',
      'obeystherecursionrelation(A1)',
      'tothespaceinterval[0,N+1]',
      'B.SchumacherandR.F.Werner,quant-ph/0405174']
check('Z2a the arXiv stamp; Eq. (3) with the words on the reflection; "A proof of (3) is given in the appendix"; "constitutes half a clock cycle of the '
      'automaton"; "takes 2(N + 1) time steps where N is the length of the chain"; "This QCA transition function has previously been discussed in [9]"; '
      '"is the adjacency matrix of the interaction graph (the line graph)"; "carries a characteristic signature of N, namely"; "(t mod N + 1)"; '
      '"obeys the recursion relation (A1)"; "to the space interval [0, N + 1]"; its reference [9]: each once', counts(rau, N2), [1] * len(N2))
check('Z2b the title "Quantum computation via translation-invariant operations on a chain of qubits" and the name Raussendorf at the head of the text',
      ('Quantumcomputationviatranslation-invariantoperationsonachainofqubits' in rau[:400], 'RobertRaussendorf' in rau[:400]), (True, True))
check('Z2c the words "Phys. Rev." with the number 052301 in the file itself (it prints no journal reference of its own)', rau.count('052301'), 0)
print()

# ---------------------------------------------------------------- Z3
print('Z3  his remark 2: the chain starts in |0...0>, T is applied t times, S_Z is the sum of the Z_i; N = 2..64, t = 0..2(N+1)   [PZ3]')


def raussendorf(n):
    # T = (CZ on every bond)(H on every site): the Hadamard gates act first
    return cl.compose_all([cl.conj_H(n, j) for j in range(n)] + [cl.conj_CZ(n, j, j + 1) for j in range(n - 1)])


def expectation_in_zero_state(p):
    # the expectation of the Pauli string i^k X^x Z^z in |0...0>
    x, z, k = p
    if x != 0:
        return 0
    return {0: 1, 2: -1}[k]


bad_cycle, bad_signal, small = [], [], []
for n in range(2, 65):
    t = raussendorf(n)
    full = t.power(2 * (n + 1))
    if not full.is_identity():
        bad_cycle.append(n)
        continue
    tinv = t.power(2 * (n + 1) - 1)                       # the map of the inverse of T
    w = cl.Clifford(n)
    for s in range(0, 2 * (n + 1) + 1):
        sz = sum(expectation_in_zero_state(w.imgZ[i]) for i in range(n))     # <0| T^-s Z_i T^s |0>, summed over i
        if sz != (n if s % (n + 1) == 0 else 0):
            bad_signal.append((n, s, sz))
        if 0 < s < 2 * (n + 1) and w.is_identity():
            small.append((n, s))
        w = tinv.after(w)
check('Z3a sizes where T^(2(N+1)) is not the identity map with every sign +', bad_cycle, [])
check('Z3b triples (N, t, value) where the sum of the expectations of Z_i after t steps is not N for t a multiple of N + 1 and 0 otherwise', bad_signal, [])
check('Z3c pairs (N, t) with 0 < t < 2(N+1) and T^t a multiple of the identity', small, [])
print('      so: a power T^t that is a multiple of the identity has the signal N, hence N + 1 divides t; T^(N+1) is the reflection; the least t is 2(N+1)')
print()

# ---------------------------------------------------------------- Z4
print('Z4  his Eq. (9): on the vectors (z over x) one step is [[Gamma, I], [I, 0]], Gamma the adjacency matrix of the path; N = 2..64   [PZ4]')
bad = []
for n in range(2, 65):
    t = raussendorf(n)
    for j in range(n):
        nb = (1 << (j - 1) if j > 0 else 0) | (1 << (j + 1) if j < n - 1 else 0)
        # a string with the vector (z = e_j, x = 0) goes to (z = Gamma e_j, x = e_j); one with (z = 0, x = e_j) goes to (z = e_j, x = 0)
        if t.imgZ[j][:2] != (1 << j, nb) or t.imgX[j][:2] != (0, 1 << j):
            bad.append(n)
            break
check('Z4a sizes where the tableau of T does not act on the bits by z -> Gamma z + x, x -> z', bad, [])
print()

# ---------------------------------------------------------------- Z5
print('Z5  the rule with x + 1/x on a ring of C sites, two values per site: the order of [[u + 1/u, 1], [1, 0]], C = 3..130   [PZ5]')


def ring_order(c, with_one):
    mask = (1 << c) - 1

    def rot(x, s):
        return ((x << s) | (x >> (c - s))) & mask

    def step(x, z):
        return rot(x, 1) ^ rot(x, c - 1) ^ (x if with_one else 0) ^ z, x
    start = [(1, 0), (0, 1)]                              # the translates of these two pairs span all pairs
    cur, n = list(start), 0
    while True:
        cur = [step(x, z) for x, z in cur]
        n += 1
        if cur == start:
            return n
        if n > 10 ** 6:
            return None


ORD_GL = {c: ring_order(c, False) for c in range(3, 131)}
check('Z5a sizes where this order is not C for even C and 2C for odd C', [c for c in ORD_GL if ORD_GL[c] != (c if c % 2 == 0 else 2 * c)], [])
check('Z5b the same iteration with the rule x + 1 + 1/x against the stored L(C), for the C = 3..30 of the list of 1984',
      [c for c in range(3, 31) if ring_order(c, True) != L_ST[c]], [])
print()

# ---------------------------------------------------------------- Z6
print('Z6  the chain of N sites in the ring of 2N + 2 sites (sites 0..2N+1, reflection j -> -j), N = 2..40   [PZ6]')


def path_apply(xs, n, with_one):
    out = []
    for j in range(n):
        v = xs[j] if with_one else 0
        if j > 0:
            v ^= xs[j - 1]
        if j < n - 1:
            v ^= xs[j + 1]
        out.append(v)
    return out


bad_emb = []
for n in range(2, 41):
    c = 2 * n + 2
    mask = (1 << c) - 1
    rot = lambda x, s: ((x << s) | (x >> (c - s))) & mask
    refl = lambda x: sum(1 << ((-j) % c) for j in range(c) if x >> j & 1)
    basis = [(1 << j) | (1 << (c - j)) for j in range(1, n + 1)]      # e_j + e_(-j): invariant, zero at the sites 0 and N+1
    for with_one in (True, False):
        for x in basis:
            y = rot(x, 1) ^ rot(x, c - 1) ^ (x if with_one else 0)
            xs = [x >> j & 1 for j in range(1, n + 1)]
            ok = (refl(y) == y and not (y & 1) and not (y >> (n + 1) & 1)
                  and [y >> j & 1 for j in range(1, n + 1)] == path_apply(xs, n, with_one))
            if not ok:
                bad_emb.append((n, with_one))
                break
check('Z6a pairs (N, rule) where an invariant vector that vanishes at the sites 0 and N+1 is not sent to such a vector, or where the action on the '
      'sites 1..N is not 1 + A (rule x + 1 + 1/x) or A (rule x + 1/x)', bad_emb, [])
check('Z6b sizes N = 2..64 where the stored P(N) does not divide the stored L(2N+2)', [n for n in range(2, 65) if L_ST[2 * n + 2] % P_ST[n] != 0], [])
check('Z6c sizes N = 2..64 where the order of the ring of 2N+2 sites for the rule x + 1/x is not 2(N+1), the order of M_0',
      [n for n in range(2, 65) if ORD_GL[2 * n + 2] != 2 * (n + 1)], [])
print()

# ---------------------------------------------------------------- Z7
print('Z7  the points of the second review   [PZ7]')
check('Z7a L(41)/41 and L(47)/47 (the review has "about 25575" and "about 535")', (L_ST[41] // 41, L_ST[41] % 41, L_ST[47] // 47, L_ST[47] % 47), (25575, 0, 535443, 0))
big = [c for c in range(3, 131) if L_ST[c] > 12 * c]
check('Z7b the number of C = 3..130 with L(C) > 12 C, and the first', (len(big), big[0]), (94, 15))
lcm = lambda x, y: x * y // gcd(x, y)
check('Z7c sizes N = 2..64 where L(2(N+1)) is not lcm(3, P(N)) (Corollary 3)', [n for n in range(2, 65) if L_ST[2 * n + 2] != lcm(3, P_ST[n])], [])
check('Z7d T_rec(100) = 2(2^50 + 1), and 2^50 modulo 101', (TREC[100] == 2 * (2 ** 50 + 1), pow(2, 50, 101)), (True, 100))
printed = []
for k in (3, 4, 5):
    m = 2 ** k
    wper = 2 ** (k - 1) * 3                               # formula (7) of Sutner (2000) as printed, at m = 2^k (D = 1)
    printed.append(2 * wper if m % 6 in (2, 4) else wper)
check('Z7e at 8, 16, 32 sites: the period by the printed formula of Sutner; the stored L; the list of 1984 at 8 and 16',
      (printed, [L_ST[8], L_ST[16], L_ST[32]], [nums[8 - 3], nums[16 - 3]]), ([24, 48, 96], [12, 24, 48], [12, 24]))
d8 = open(os.path.join(TOP, 'paper', 'T3_paper_d8.tex'), encoding='utf-8').read()
i = d8.index(r'\begin{gathered}')
disp = d8[i:d8.index(r'\label{eq:intro}')]
check('Z7f draft 8: the display with the label eq:intro holds the cases of T_rec and the formula P(N) = 2^e lcm{...}',
      (r'\Trec(N)=\begin{cases}2P(N)' in disp, r'P(N)=2^{e}\,\lcm' in disp), (True, True))
pb = d8[d8.index(r'\begin{proof}[Proof of Theorem~\ref{thm:B}]'):]
pb = pb[:pb.index(r'\end{proof}')]
check('Z7g draft 8: the lemma on the fixed vectors exists with a proof, and the proof of Theorem 2 cites it',
      (d8.count(r'\begin{lem}[fixed vectors]\label{lem:fix}'), r'\ref{lem:fix}' in pb), (1, True))
check('Z7h draft 8: the sentence on the classes of g after Theorem 7, and the reason for g = 3 pi/4 in the proof of part (b)',
      (d8.count(r'since $g$ and $g+\pi$ give the same operator up to a phase'), d8.count(r'(-i)^N\bigl(\prod_jX_j\bigr)U_F')), (1, 1))
print()

# ---------------------------------------------------------------- Z8
print('Z8  the text of draft 9   [PZ8]')
p9 = os.path.join(TOP, 'paper', 'T3_paper_d9.tex')
if not os.path.isfile(p9):
    warn('Z8a draft 9: the new sentences', 'no file paper/T3_paper_d9.tex')
else:
    d9 = open(p9, encoding='utf-8').read()
    NEW = [r'is in substance in a paper of Raussendorf',
           r'takes $2(N+1)$ steps',
           r'is the matrix of Eq.~(9) of Ref.~\cite{Raussendorf}',
           r'as $N$ for even $N$ and $2N$ for odd $N$',
           r'as stated in Refs.~\cite{SNBER,MOW}',
           r'That $P(N)$ divides $L(2(N+1))$ can be seen without the formulas',
           r'were pointed out by the second agent; the author then supplied their files',
           r'and otherwise it is $\bigl(\tfrac{3}{N+1}\bigr)(-i)^{\Trec(N)/2}$',
           r'Parts (i) and (ii) rest on the fixed vectors of $M$',
           r'which is why part (b) repeats Theorem~\ref{thm:B}',
           r'of two reviews']
    check('Z8a draft 9: the sentences that answer (a) to (e) of the decision, each once', [d9.count(x) for x in NEW], [1] * len(NEW))
    GONE = ['read on the web', 'follows from a result of Raussendorf', 'of one review', r'\tocheck']
    check('Z8b draft 9: phrases of draft 8 that are replaced, and open marks', [d9.count(x) for x in GONE], [0] * len(GONE))
print()
print('SUMMARY: %d PASS, %d WARN, %d FAIL   [%.0f s]' % (RES['PASS'], RES['WARN'], RES['FAIL'], time.time() - T0))
