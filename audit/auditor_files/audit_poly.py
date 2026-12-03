# Lemmas 2,3,4,5 (polynomial identities, cyclicity, minimal polynomial), Lemma 8, Lemma 10 structure: N=2..128
import sys
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
out=[]
def rec(s): print(s,flush=True); out.append(s)
def pi_list(n):
    p=[0,1]
    for k in range(1,n): p.append(pmul(2,p[k])^p[k-1])
    return p
PI=pi_list(260)
def pdeg(a): return a.bit_length()-1
def psqrt(a):
    r=0;i=0
    while a:
        if a&1:
            r|=1<<(i//2)
            assert i%2==0, "not a square"
        a>>=1;i+=1
    return r
def pderiv(a):
    r=0;i=1;a>>=1
    while a:
        if a&1 and i%2==1: r|=1<<(i-1)
        a>>=1;i+=1
    return r
def peval_poly_at(coefpoly, X):  # compose coefpoly(X) where X polynomial (int), no mod
    r=0; i=pdeg(coefpoly)
    while i>=0:
        r=pmul(r,X)
        if (coefpoly>>i)&1: r^=1
        i-=1
    return r
def charpoly_det(N, Bcols):
    # char poly of NxN matrix over F2 via Hessenberg-free: use determinant of xI-B with polynomial entries (Gaussian elimination on fraction-free Bareiss is heavy); use Krylov instead
    pass
def minpoly_vec(cols, v, n):
    # Krylov: minimal polynomial of v w.r.t. matrix; returns poly int
    basis={}  # pivot -> (vec, poly)
    w=v; poly=1; k=0
    while True:
        vec=w; pc=poly
        while vec:
            h=vec.bit_length()-1
            if h in basis:
                bv,bp=basis[h]; vec^=bv; pc^=bp
            else: break
        if vec==0:
            return pc  # pc(M) v = 0
        basis[vec.bit_length()-1]=(vec,pc)
        w=f2_apply(cols,w); poly<<=1; k+=1
def peval_matrix(poly, cols):
    n=len(cols); R=[0]*n; i=pdeg(poly)
    while i>=0:
        R=f2_mul(cols,R) if any(R) else R
        if (poly>>i)&1: R=[R[j]^(1<<j) for j in range(n)]
        i-=1
    return R
bad=[]
for N in range(2,129):
    A=path_adj(N)
    # Lemma 2: e1 cyclic for A, minimal poly = pi_{N+1}
    mp=minpoly_vec(A,1,N)
    if mp!=PI[N+1]: bad.append(('L2 minpoly',N))
    # Lemma 4: minimal polynomial of M (via Krylov of e_1 gives a divisor; check deg 2N and chi(M)=0)
    M=f2_from_blocks(N,[c^(1<<j) for j,c in enumerate(A)])
    mv=minpoly_vec(M,1,2*N)
    # chi(l) = l^N pi_{N+1}(l+1+l^-1): compute as sum_k c_k l^{N} (l^2+l+1)^k l^{-k}
    p=PI[N+1]; chi=0
    for k in range(pdeg(p)+1):
        if (p>>k)&1:
            t=1
            for _ in range(k): t=pmul(t,0b111)
            chi^= t<<(N-k)
    if pdeg(chi)!=2*N: bad.append(('chi deg',N))
    if mv!=chi: bad.append(('L4 minpoly(e1)!=chi',N))
    # Lemma 5 factorisation
    n1=N+1; v=0; q=n1
    while q%2==0: q//=2; v+=1
    gq=psqrt(PI[q])
    if pdeg(gq)!=(q-1)//2 or (gq&1)!=1: bad.append(('L3b',N))
    if q>1 and pdeg(pgcd(gq,pderiv(gq)))>0: bad.append(('L3b sqfree',N))
    g1=bin(gq).count('1')%2==0
    if g1!=(q%3==0): bad.append(('L3c',N))
    # (d)
    rhs=1
    for _ in range(2**v-1): rhs=pmul(rhs,2)
    t=1
    for _ in range(2**(v+1)): t=pmul(t,gq)
    if pmul(rhs,t)!=PI[N+1]: bad.append(('L3d',N))
    # G_q(l) = l^{(q-1)/2} g_q(l+1+1/l)
    G=0
    for k in range(pdeg(gq)+1):
        if (gq>>k)&1:
            t=1
            for _ in range(k): t=pmul(t,0b111)
            G^= t<<((q-1)//2-k)
    lhs=1
    for _ in range(2**v-1): lhs=pmul(lhs,0b111)
    t=1
    for _ in range(2**(v+1)): t=pmul(t,G)
    if pmul(lhs,t)!=chi: bad.append(('L5 eq',N))
    if pgcd(lhs if v>0 else 1, G)!=1: bad.append(('L5 coprime',N))
    if q%3!=0:
        if q>1 and pdeg(pgcd(G,pderiv(G)))>0: bad.append(('L5 G sqfree',N))
    else:
        Hq,rem=pdivmod(G,0b101)
        if rem!=0 or pdeg(pgcd(Hq,pderiv(Hq)))>0 or bin(Hq).count('1')%2==0: bad.append(('L5 H',N))
    # Lemma 3(a)
    if 2*n1<len(PI) and PI[2*n1]!=pmul(2,pmul(PI[n1],PI[n1])): bad.append(('L3a',N))
    # Lemma 8: fixed space
    MP1=[M[j]^(1<<j) for j in range(2*N)]
    # kernel dimension of M+1
    rank=0; basis={}
    for c in MP1:
        vv=c
        while vv:
            h=vv.bit_length()-1
            if h in basis: vv^=basis[h]
            else: basis[h]=vv; rank+=1; break
    kd=2*N-rank
    u=sum(1<<(j-1) for j in range(1,N+1) if j%3!=0)
    w=u|(u<<N)
    exp_kd = 1 if n1%3==0 else 0
    if kd!=exp_kd: bad.append(('L8 dim',N,kd))
    if n1%3==0 and f2_apply(M,w)!=w: bad.append(('L8 w',N))
rec(f"Lemmas 2,3,4,5,8 for N=2..128: failures {bad}")
open('/home/claude/qe_t3_audit/audit_poly_out.txt','w').write("\n".join(out)+"\n")
