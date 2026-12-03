"""
Growth of the periods, from the list of (N, P, T) in s03_out.txt (N<=100).
 (a) lower bound T_rec(N) >= 2(N+1); equality cases.
 (b) sup of T_rec(N) / 2^{N/2}.
 (c) primes p=N+1 for which <2,-1> is the whole group (Z/p)^*:  T_rec(N) divides 2(2^{N/2} - (3|p)).
 (d) the equality condition for the lower bound, pi_{N+1}(x+1) = pi_{N+1}(x), tested directly up to N=4000.
 (e) the smallest ratios T_rec/(N+1).
"""
from lib_cliff import *
rows = [tuple(int(v) for v in line.split()[:3]) for line in open('s03_out.txt') if line.strip()]
def legendre3(p):
    return 1 if p % 12 in (1, 11) else -1
print("(a) N with T_rec < 2(N+1):", [N for N, P, T in rows if T < 2 * (N + 1)], " equality at N =", [N for N, P, T in rows if T == 2 * (N + 1)])
r = sorted(((T / 2 ** (N / 2), N, T) for N, P, T in rows), reverse=True)[:6]
print("(b) largest T/2^(N/2):", [(round(a, 3), N, T) for a, N, T in r])
r = sorted(((T / 2 ** (N / 2), N, T) for N, P, T in rows if N >= 30), reverse=True)[:8]
print("    for N>=30:", [(round(a, 3), N, T) for a, N, T in r])
print("(c) primes p = N+1 with single orbit:")
for N, P, T in rows:
    p = N + 1
    if p > 3 and is_prime(p):
        o = mult_order(2, p)
        single = (o == p - 1) or (o == (p - 1) // 2 and o % 2 == 1)     # <2,-1> = whole group
        if single:
            k = (p - 1) // 2
            bound = 2 * (2 ** k - legendre3(p))
            print(f"    N={N} p={p} (3|p)={legendre3(p):+d}  T={T}  2(2^(N/2)-(3|p))={bound}  divides: {bound % T == 0}  quotient {bound // T}")
            assert bound % T == 0
print("(d) pi_{n}(x+1) == pi_{n}(x) for n = N+1 up to 4001:")
def shift1(f):
    # f(x+1) over F2
    res = 0
    d = f.bit_length() - 1
    for i in range(d, -1, -1):
        res = (res << 1) ^ res          # res *= (x+1)
        if f >> i & 1:
            res ^= 1
    return res
a, b = 0, 1
hits = []
for n in range(1, 4002):
    # b = pi_n
    if n >= 3 and shift1(b) == b:
        hits.append(n - 1)
    a, b = b, (b << 1) ^ a
print("    N with pi_{N+1}(x+1)=pi_{N+1}(x), 2<=N<=4000:", hits)
r = sorted(((T / (N + 1), N, T) for N, P, T in rows))[:10]
print("(e) smallest T/(N+1):", [(round(a, 4), N, T) for a, N, T in r])
