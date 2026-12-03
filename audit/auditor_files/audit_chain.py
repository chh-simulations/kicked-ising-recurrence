# Theorem A (F2 order, N=2..NMAX_F2), Theorem B and Lemmas 10, 11 with exact signs (N=2..NMAX_TAB),
# Corollaries 1, 2; Theorem G(a),(b),(c) with signs.
import sys, re, time, random
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
NMAX_F2=int(sys.argv[1]) if len(sys.argv)>1 else 100
NMAX_TAB=int(sys.argv[2]) if len(sys.argv)>2 else 30
out=[]
def rec(s): print(s,flush=True); out.append(s)
OD={}
for line in open('/tmp/od_copy.txt'):
    m=re.match(r"d=(\d+) o\(d\)=(\d+)",line)
    if m: OD[int(m.group(1))]=int(m.group(2))
def o(d):
    if d not in OD: OD[d]=o_of_d(d)[0]
    return OD[d]
def P_pred(N):
    n1=N+1; v=0; q=n1
    while q%2==0: q//=2; v+=1
    if q%3==0: e=v+2
    elif q>1: e=v+1
    else: e=v
    items=[3] if v>=1 else []
    items+= [o(d) for d in range(5,q+1,2) if q%d==0]
    return 2**e*lcm(*items)
def chainM(N): return f2_from_blocks(N,[c^(1<<j) for j,c in enumerate(path_adj(N))])
idcache={}
def f2_isid(A): return A==f2_id(len(A))
rec(f"Theorem A: exact order of M equals formula, N=2..{NMAX_F2}:")
badA=[]
Ps={}
for N in range(2,NMAX_F2+1):
    P=P_pred(N); Ps[N]=P
    M=chainM(N)
    ok=check_exact_order(lambda k: f2_pow(M,k), f2_isid, P)
    if not ok: badA.append(N)
rec(f"  failures: {badA}")
rec("  P(N), N=2..30: "+", ".join(f"{N}:{Ps[N]}" for N in range(2,31)))
# Corollary 1: ratios
rec("Corollary 1: P(N)/(N+1) and predicted T_rec/(N+1) for N+1=2^v q:")
for q in [1,3,5,7]:
    vals=[]
    for v in range(1,8):
        N=2**v*q-1
        if N<2 or N>NMAX_F2: continue
        T = 2*Ps[N] if (N+1)%3==0 else Ps[N]
        vals.append(f"N={N}: T/(N+1)={T/(N+1):.6g}")
    rec(f"  q={q}: "+"; ".join(vals))
# Theorem B with exact signs
def Qstr(N):
    u=sum(1<<(j-1) for j in range(1,N+1) if j%3!=0)
    return (u,u,(u.bit_count())%4)   # prod Y_j = i^{#} X^u Z^u
def pauli_tab(N,p):
    # conjugation by Pauli p: g -> ±g
    return Tab(N,[ (g[0],g[1],(g[2]+2*anticomm(p,g))%4) for g in Tab(N).rows])
def sign_of_conj(T,p):
    img=T.apply(p)
    if img[:2]!=p[:2]: return None
    return 1 if img[2]==p[2] else (-1 if (img[2]-p[2])%4==2 else 'phase')
def residue_is(Tpow, p):
    """Tpow = U^P (sign-only map). check Tpow equals conjugation by p (i.e. U^P ∝ p)"""
    return Tpow.rows==pauli_tab(Tpow.n,p).rows
rng=random.Random(5)
rec(f"Theorem B, Lemma 11, Corollary 2 with exact signs, N=2..{NMAX_TAB}:")
badB=[]
for N in range(2,NMAX_TAB+1):
    t=time.time()
    P=Ps[N]
    U=tab_from_terms(N,chain_terms(N),1)
    UP=U.power(P)
    Q=Qstr(N)
    if (N+1)%3==0:
        eps=sign_of_conj(U,Q)
        if eps!=1: badB.append(('L11',N,eps))
        if not residue_is(UP,Q): badB.append(('R!=Q',N))
        Tpred=2*P
    else:
        if not UP.is_identity(): badB.append(('R!=1',N))
        Tpred=P
    ok=check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), Tpred)
    if not ok: badB.append(('Trec',N))
    # Theorem B for other U with matrix M: U' = p U for random Pauli p
    for trial in range(3):
        p=(rng.getrandbits(N),rng.getrandbits(N),0)
        p=(p[0],p[1],(p[0]&p[1]).bit_count()%4)
        V=pauli_tab(N,p).compose(U)
        VP=V.power(P)
        if (N+1)%3==0:
            eps=sign_of_conj(V,Q)
            want = 2*P if eps==1 else P
            if eps==1 and not residue_is(VP,Q): badB.append(('Bii R',N))
            if eps==-1 and not VP.is_identity(): badB.append(('Bii eps-1',N))
        else:
            want=P
            if not VP.is_identity(): badB.append(('Bi',N))
    # Corollary 2: reversed g at each site s, reversed b1
    for s in range(1,N+1):
        sm=[1]*N; sm[s-1]=-1
        Us=tab_from_terms(N,chain_terms(N,site_m=sm),1)
        want=2*P if ((N+1)%3==0 and s%3==0) else P
        if not check_exact_order(lambda k: Us.power(k), lambda T: T.is_identity(), want): badB.append(('Cor2 s',N,s))
    Ub=tab_from_terms(N,chain_terms(N,mb1=-1),1)
    if not check_exact_order(lambda k: Ub.power(k), lambda T: T.is_identity(), P): badB.append(('Cor2 b1',N))
    rec(f"  N={N}: P={P} T_rec={Tpred} ({time.time()-t:.1f}s)")
rec(f"  failures: {badB}")
rec("Published values check (N=2..10): "+str([2*Ps[N] if (N+1)%3==0 else Ps[N] for N in range(2,11)]))
# Theorem G (a),(b),(c)
rec(f"Theorem G(a),(b),(c) with exact signs, N=2..{NMAX_TAB}:")
badG=[]
for N in range(2,NMAX_TAB+1):
    for mg in (0,2):
        U=tab_from_terms(N,chain_terms(N,mg=mg),1)
        if not check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), 2*(N+1)): badG.append(('a',N,mg))
    U=tab_from_terms(N,chain_terms(N,mg=3),1)
    want=2*Ps[N] if (N+1)%3==0 else Ps[N]
    if not check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), want): badG.append(('b',N))
    U=tab_from_terms(N,chain_terms(N,mg=0,mb1=0,mbN=0),1)
    if not check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), 4*N): badG.append(('c',N))
    Pi=((1<<N)-1,(1<<N)-1,N%4)
    if not residue_is(U.power(2*N),Pi): badG.append(('c Pi',N))
rec(f"  failures: {badG}")
open(f'/home/claude/qe_t3_audit/audit_chain_out.txt','w').write("\n".join(out)+"\n")
