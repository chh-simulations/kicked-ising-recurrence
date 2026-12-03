# Auditor's own code (written before opening suite/). GF(2) checks.
import numpy as np, sys
def eye(n): return np.eye(n,dtype=np.int64)
def mm(a,b): return (a@b)&1
def mpow(a,n):
    r=eye(a.shape[0]); b=a.copy()
    while n:
        if n&1: r=mm(r,b)
        b=mm(b,b); n>>=1
    return r
def path(N):
    A=np.zeros((N,N),dtype=np.int64)
    for j in range(N-1): A[j,j+1]=A[j+1,j]=1
    return A
def blk(B):
    n=B.shape[0]; I=eye(n); Z=np.zeros((n,n),dtype=np.int64)
    return np.block([[B,I],[I,Z]])
def Mchain(N): return blk((eye(N)+path(N))&1)
def Tring(C):
    T=eye(C)
    for j in range(C): T[j,(j+1)%C]^=1; T[j,(j-1)%C]^=1
    return T
def Mring(C): return blk(Tring(C))
def primes(n):
    p=[];d=2
    while d*d<=n:
        if n%d==0:
            p.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: p.append(n)
    return p
def is_order(M,n):
    I=eye(M.shape[0])
    if not np.array_equal(mpow(M,n),I): return False
    return all(not np.array_equal(mpow(M,n//p),I) for p in primes(n))
# tables of the paper (draft 9, lines 253-286)
Trec={2:8,3:12,4:10,5:48,6:18,7:24,8:56,9:60,10:62,11:96,12:126,13:36,14:680,15:48,16:510,17:336,18:1026,19:120,20:4680,21:372,
22:4094,23:192,24:2050,25:252,26:4088,27:72,28:6554,29:4080,30:682,31:96,32:8184,33:1020,34:8190,35:672,36:7182,37:2052,38:32760,39:240,40:2097150,41:9360}
Ltab={2:3,3:6,4:6,5:15,6:12,7:9,8:12,9:42,10:30,11:93,12:24,13:63,14:18,15:510,16:24,17:255,18:84,19:513,20:60,21:1170,22:186,23:6141,24:48,25:3075,
26:126,27:3066,28:36,29:9831,30:1020,31:1023,32:48,33:2046,34:510,35:4095,36:168,37:3591,38:1026,39:8190,40:120,41:1048575,42:2340,43:16383,44:372,45:46410,46:12282,47:25165821,48:96,49:2097153}
P={N:(Trec[N]//2 if (N+1)%3==0 else Trec[N]) for N in Trec}
bad=[N for N in P if not is_order(Mchain(N),P[N])]
print("chain table orders wrong at:",bad)
bad=[C for C in Ltab if not is_order(Mring(C),Ltab[C])]
print("ring table orders wrong at:",bad)
from math import lcm
print("Cor3 L(2(N+1))=lcm(3,P(N)) fails at:",[N for N in P if 2*(N+1) in Ltab and Ltab[2*(N+1)]!=lcm(3,P[N])])
print("P(N) | L(2(N+1)) fails at:",[N for N in P if 2*(N+1) in Ltab and Ltab[2*(N+1)]%P[N]])
# embedding after Corollary 3: ring of 2(N+1) sites, sites 0..2N+1
def emb_check(N):
    C=2*(N+1); T=Tring(C)
    # basis of invariant vectors vanishing at 0 and N+1: e_j + e_{-j}, j=1..N
    E=np.zeros((C,N),dtype=np.int64)
    for j in range(1,N+1): E[j,j-1]=1; E[(-j)%C,j-1]=1
    TE=mm(T,E)
    ok_inv=all(TE[(-i)%C,k]==TE[i,k] for i in range(C) for k in range(N))
    ok_van=not TE[0].any() and not TE[N+1].any()
    ok_act=np.array_equal(TE[1:N+1,:],(eye(N)+path(N))&1)
    # M_C restricted to pairs: block diag embedding
    Z=np.zeros_like(E); EE=np.block([[E,Z],[Z,E]])
    ok_M=np.array_equal(mm(Mring(C),EE),mm(EE,Mchain(N)))
    # does the reflection j->-j alone (without vanishing) keep anything else? dimension of invariant space
    return ok_inv,ok_van,ok_act,ok_M
print("embedding fails at:",[N for N in range(2,61) if not all(emb_check(N))])
# Theorem 8: rho j->2N+1-j on ring 2N (sites 1..2N), restriction equals M'
def free_check(N):
    C=2*N; T=Tring(C)
    E=np.zeros((C,N),dtype=np.int64)
    for j in range(1,N+1): E[j%C,j-1]=1; E[(2*N+1-j)%C,j-1]=1
    Bp=path(N).copy()
    for j in range(1,N-1): Bp[j,j]=1
    Z=np.zeros_like(E); EE=np.block([[E,Z],[Z,E]])
    return np.array_equal(mm(Mring(C),EE),mm(EE,blk(Bp))), Bp
print("Thm8 restriction fails at:",[N for N in range(2,41) if not free_check(N)[0]])
print("Thm8 order L(2N) fails at:",[N for N in range(2,25) if not is_order(blk(free_check(N)[1]),Ltab[2*N])])
# fixed vectors of M (Lemma 8)
def nullity(Mx):
    a=Mx.copy()%2; r=0; rows,cols=a.shape
    for c in range(cols):
        piv=[i for i in range(r,rows) if a[i,c]]
        if not piv: continue
        a[[r,piv[0]]]=a[[piv[0],r]]
        for i in range(rows):
            if i!=r and a[i,c]: a[i]^=a[r]
        r+=1
    return cols-r
fx=[(N,nullity((Mchain(N)+eye(2*N))&1)) for N in range(2,61)]
print("Lemma 8 fixed-space dim wrong at:",[(N,d) for N,d in fx if d!=(1 if (N+1)%3==0 else 0)])
# Q vector fixed
def qvec(N):
    u=np.array([1 if j%3 else 0 for j in range(1,N+1)]); return np.concatenate([u,u])
print("q fixed fails:",[N for N in range(2,61) if (N+1)%3==0 and not np.array_equal(mm(Mchain(N),qvec(N)[:,None])[:,0],qvec(N))])
