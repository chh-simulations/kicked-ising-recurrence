"""Check the closed formula for the phase against the Gauss-sum values of s04_out.txt.

Formula (derived in the report):
  3 | N+1                : gamma = 1
  3 does not divide N+1  : gamma = i^{-W (kappa + 2N + 1)},  W = T_rec/2,  kappa = ceil(N/3)
equivalently gamma = 1 if 4 | T_rec, and gamma = Jacobi(3|N+1) * (-i)^{T_rec/2} if T_rec = 2 mod 4.
"""
import re
def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
bad = 0; cnt = 0
for line in open('s04_out.txt'):
    m = re.match(r"N=(\d+) Nmod8=\d+ T=(\d+) .*gamma=omega\^(\d)", line)
    if not m: continue
    N, T, g = int(m.group(1)), int(m.group(2)), int(m.group(3))
    W = T // 2
    if (N + 1) % 3 == 0:
        pred = 0
    else:
        kappa = -(-N // 3)
        pred = (2 * (-W * (kappa + 2 * N + 1))) % 8
    if T % 4 == 0:
        pred2 = 0
    else:
        j = jacobi(3, N + 1)
        # (-i)^W = omega^{-2W}
        pred2 = ((0 if j == 1 else 4) - 2 * W) % 8
    cnt += 1
    ok = (pred == g == pred2)
    bad += not ok
    if not ok: print("MISMATCH", N, T, g, pred, pred2)
print("checked", cnt, "values of N; mismatches:", bad)
