# Lemma 13 / Lemma 14: order of M_C over each local factor R_f = F2[u]/(f^(2^w)), computed directly
import sys, math, time
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
out=[]
def rec(s): print(s,flush=True); out.append(s)
def ring_ops(F):
    mul=lambda a,b: pmulmod(a,b,F)
    return mul
def mat_mul(A,B,F):
    (a,b),(c,d)=A; (e,f),(g,h)=B
    m=lambda x,y: pmulmod(x,y,F)
    return ((m(a,e)^m(b,g), m(a,f)^m(b,h)),(m(c,e)^m(d,g), m(c,f)^m(d,h)))
def mat_pow(A,n,F):
    R=((1,0),(0,1)); B=A
    while n:
        if n&1: R=mat_mul(R,B,F)
        B=mat_mul(B,B,F); n>>=1
    return R
def pinv_mod(a,F):
    # inverse of u mod F via extended Euclid over F2[x]
    r0,r1=F,a; s0,s1=0,1
    while r1:
        q,r=pdivmod(r0,r1)
        r0,r1=r1,r
        s0,s1=s1,s0^pmul(q,s1)
    assert r0==1
    return pmod(s0,F)
bad=[]
for c in range(1,34,2):
    k=mult_order_mod(2,c) if c>1 else 1
    m=2*k
    Fd=GF(m,seed=c+7)
    eta=Fd.elem_of_order(c) if c>1 else 1
    seen=set()
    for i in range(c):
        if i in seen: continue
        coset=[]; j=i
        while j not in coset: coset.append(j); j=(2*j)%c
        seen|=set(coset)
        # minimal polynomial of eta^i over F2
        poly=[1]  # coefficients in GF, low->high
        for j in coset:
            r=Fd.pow(eta,j)
            new=[0]*(len(poly)+1)
            for t,cf in enumerate(poly):
                new[t+1]^=cf; new[t]^=Fd.mul(cf,r)
            poly=new
        assert all(cf in (0,1) for cf in poly)
        f=sum(cf<<t for t,cf in enumerate(poly))
        d=c//math.gcd(i,c)
        zeta=Fd.pow(eta,i)
        if d>3:
            T0=1^zeta^Fd.inv(zeta)
            lam=Fd.solve_quadratic(T0,1)[0]
            olam=Fd.order(lam)
        for w in range(0,5):
            if (len(poly)-1)*2**w>48: break
            F=1
            for _ in range(2**w): F=pmul(F,f)
            uinv=pinv_mod(2,F)
            T=1^pmod(2,F)^uinv
            M=((T,1),(1,0))
            n=len(poly)-1; Q=2**n
            K=(Q*Q-1)*(Q*Q-Q)*Q**(4*(2**w-1))
            Kf=factor(Q*Q-1); Kf2=factor(Q-1)
            Kfac={}
            for D in (Kf,Kf2,{2:n+4*n*(2**w-1)}):
                for p,e in D.items(): Kfac[p]=Kfac.get(p,0)+e
            ordM=element_order(lambda e: mat_pow(M,e,F), lambda X: X==((1,0),(0,1)), K, Kfac)
            if d==1: pred=3*2**max(w-1,0)
            elif d==3: pred=2**(w+1)
            else: pred=2**w*olam
            if ordM!=pred: bad.append((c,d,w,ordM,pred))
            rec(f"c={c} f={bin(f)} d={d} w={w}: order over R_f = {ordM}, Lemma 14 = {pred}")
rec(f"Lemma 14 failures: {bad}")
open('/home/claude/qe_t3_audit/audit_local_out.txt','w').write("\n".join(out)+"\n")
