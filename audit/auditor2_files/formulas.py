from lib import *
from functools import lru_cache
@lru_cache(None)
def cyclo_poly(d):
    f=(1<<d)|1
    for e in range(1,d):
        if d%e==0:
            q,r=pdivmod(f,cyclo_poly(e)); assert r==0; f=q
    return f
def sym_to_x(p):
    D=pdeg(p); assert D%2==0; m=D//2; h=0
    for j in range(m,-1,-1):
        if (p>>(m+j))&1:
            h|=1<<j; t=1
            for _ in range(j): t=pmulp(t,0b101)
            p^=t<<(m-j)
    assert p==0; return h
@lru_cache(None)
def Fd(d):
    h=sym_to_x(cyclo_poly(d)); m=pdeg(h); F=0
    for j in range(m+1):
        if (h>>j)&1:
            t=1
            for _ in range(j): t=pmulp(t,0b111)
            F^=t<<(m-j)
    return F
@lru_cache(None)
def o(d):
    assert d%2==1 and d>3
    return poly_order(Fd(d))
def lcm(*a):
    r=1
    for x in a: r=r*x//math.gcd(r,x)
    return r
def split2(n):
    v=0
    while n%2==0: n//=2; v+=1
    return v,n
def P_formula(N):
    v,q=split2(N+1)
    e = v+2 if q%3==0 else (v+1 if q>1 else v)
    s=[3] if v>=1 else []
    s+=[o(d) for d in range(5,q+1) if q%d==0]
    return 2**e*lcm(*s)
def Trec_formula(N):
    return 2*P_formula(N) if (N+1)%3==0 else P_formula(N)
def L_formula(C):
    w,c=split2(C)
    s=[3*2**max(w-1,0)]
    if c%3==0: s.append(2**(w+1))
    s+=[2**w*o(d) for d in range(5,c+1) if c%d==0]
    return lcm(*s)
