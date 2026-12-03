# Lemma 10 (sum over a period, chain), sums in Theorem G(a),(c),(d); c_k identities of G(d)
import sys, re
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
exec(open('/home/claude/qe_t3_audit/audit_ring.py').read().split("badC=[]")[0].split("CMAX=int")[0])
out=[]
def rec(s): print(s,flush=True); out.append(s)
OD={}
for line in open('/home/claude/qe_t3_audit/audit_od_out.txt'):
    m=re.match(r"d=(\d+) o\(d\)=(\d+)",line)
    if m: OD[int(m.group(1))]=int(m.group(2))
def P_pred(N):
    n1=N+1; v=0; q=n1
    while q%2==0: q//=2; v+=1
    e = v+2 if q%3==0 else (v+1 if q>1 else v)
    items=[3] if v>=1 else []
    items+= [OD[d] for d in range(5,q+1,2) if q%d==0]
    return 2**e*lcm(*items)
def sum_pow(M,n):
    if n==0: return [0]*len(M), f2_id(len(M))
    if n%2==0:
        S,Mh=sum_pow(M,n//2)
        return [a^b for a,b in zip(S,f2_mul(Mh,S))], f2_mul(Mh,Mh)
    S,Mn=sum_pow(M,n-1)
    return [a^b for a,b in zip(S,Mn)], f2_mul(M,Mn)
def symp(a,b,n):
    m=(1<<n)-1
    return (((a&m)&(b>>n)).bit_count()+((a>>n)&(b&m)).bit_count())&1
bad=[]
for N in range(2,101):
    M=f2_from_blocks(N,[c^(1<<j) for j,c in enumerate(path_adj(N))])
    P=P_pred(N); S,_=sum_pow(M,P)
    u=sum(1<<(j-1) for j in range(1,N+1) if j%3!=0); w=u|(u<<N)
    for j in range(2*N):
        a=1<<j
        want = (w if symp(a,w,N) else 0) if (N+1)%3==0 else 0
        if f2_apply(S,a)!=want: bad.append(('L10',N)); break
    # G(a): M0
    M0=f2_from_blocks(N,path_adj(N))
    S0,ML=sum_pow(M0,2*(N+1))
    if any(S0) or ML!=f2_id(2*N): bad.append(('Ga',N))
    # G(c): M1
    B1=path_adj(N); B1[0]^=1; B1[N-1]^=1<<(N-1)
    M1=f2_from_blocks(N,B1)
    S1,ML=sum_pow(M1,2*N)
    w1=((1<<N)-1)|(((1<<N)-1)<<N)
    for j in range(2*N):
        a=1<<j
        if f2_apply(S1,a)!=(w1 if symp(a,w1,N) else 0): bad.append(('Gc',N)); break
rec(f"Lemma 10, G(a) sum, G(c) sum (N=2..100): failures {bad}")
# G(d): c_k, sigma, S
bad=[]
for C in range(3,131):
    Mg=f2_from_blocks(C,ring_adj(C))
    Lg = C if C%2==0 else 2*C
    if not check_exact_order(lambda k: f2_pow(Mg,k), lambda A: A==f2_id(2*C), Lg): bad.append(('Lg',C))
    S,_=sum_pow(Mg,Lg)
    if C%2==0:
        # multiplicities in sigma = sum_{k=1}^{C-1} c_k, c_k = sum_{i=0}^{k-1} u^{k-1-2i}
        cnt=[0]*C
        for k in range(1,C):
            for i in range(k): cnt[(k-1-2*i)%C]+=1
        if any(cnt[r]!=(C//2 if r%2==0 else C//2-1) for r in range(C)): bad.append(('mult',C,cnt[:4]))
        # S v(X_j) = (sigma u^j | sigma u^j)
        E=sum(1<<r for r in range(0,C,2))
        sigma = E if C%4==2 else (E<<1)
        for j in range(C):
            sv=f2_apply(S,1<<j)
            sj=((sigma<<j)|(sigma>>(C-j)))&((1<<C)-1)
            if sv!=(sj|(sj<<C)): bad.append(('SvX',C,j)); break
    else:
        Om=(1<<C)-1; wv=Om|(Om<<C)
        for j in range(2*C):
            a=1<<j
            if f2_apply(S,a)!=(wv if symp(a,wv,C) else 0): bad.append(('Sodd',C)); break
rec(f"Theorem G(d): order of M_g, multiplicities in sigma, S v(X_j), odd-C sum (C=3..130): failures {bad}")
open('/home/claude/qe_t3_audit/audit_sums_out.txt','w').write("\n".join(out)+"\n")
