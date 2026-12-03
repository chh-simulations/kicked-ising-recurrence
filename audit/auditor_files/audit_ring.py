# Theorem C (L(C) by F2), Theorem D, E (signed tableaux), Theorem F, Lemma 15, Corollary 3, Theorem G(d), Lemma 10 (chain S)
import sys, re, time
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
CMAX=int(sys.argv[1]); CTAB=int(sys.argv[2])
out=[]
def rec(s): print(s,flush=True); out.append(s)
OD={}
for line in open('/tmp/od_copy.txt'):
    m=re.match(r"d=(\d+) o\(d\)=(\d+)",line)
    if m: OD[int(m.group(1))]=int(m.group(2))
def o(d):
    if d not in OD: OD[d]=o_of_d(d)[0]
    return OD[d]
def L_pred(C):
    w=0;c=C
    while c%2==0: c//=2; w+=1
    items=[3*2**max(w-1,0)]
    if c%3==0: items.append(2**(w+1))
    items+=[2**w*o(d) for d in range(5,c+1,2) if c%d==0]
    return lcm(*items)
def ringM(C): return f2_from_blocks(C,[c^(1<<j) for j,c in enumerate(ring_adj(C))])
def isid(A): return A==f2_id(len(A))
def shift_scalar(C,d):
    # u^d * 1 acting on (x|z): x -> u^d x
    cols=[]
    for half in range(2):
        for j in range(C): cols.append(1<<(((j+d)%C)+half*C))
    return cols
def sum_pow(M,n):
    if n==0: return [0]*len(M), f2_id(len(M))
    if n%2==0:
        S,Mh=sum_pow(M,n//2)
        S2=[a^b for a,b in zip(S,f2_mul(Mh,S))]
        return S2, f2_mul(Mh,Mh)
    S,Mn=sum_pow(M,n-1)
    return [a^b for a,b in zip(S,Mn)], f2_mul(M,Mn)
def symp(a,b,n):
    m=(1<<n)-1
    return (((a&m)&(b>>n)).bit_count()+((a>>n)&(b&m)).bit_count())&1
def rank_and_basis(cols):
    basis={}
    for c in cols:
        v=c
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    return list(basis.values())
badC=[];badF=[];badS=[]
Ls={}
for C in range(2,CMAX+1):
    L=L_pred(C); Ls[C]=L
    M=ringM(C) if C>=3 else None
    if C==2:
        # R_2: 1+u+u^-1 = 1 ; build M over F2[u]/(u^2-1) directly: B = 1 (identity on F2^2)
        M=f2_from_blocks(2,[1,2])
    if not check_exact_order(lambda k: f2_pow(M,k), isid, L): badC.append(C)
    # Theorem F
    for p in factor(L):
        Mp=f2_pow(M,L//p)
        if any(Mp==shift_scalar(C,d) for d in range(C)): badF.append((C,p))
    # Lemma 15
    S,ML=sum_pow(M,L)
    if C%3!=0:
        if any(S): badS.append(('S!=0',C))
    else:
        img=rank_and_basis(S)
        fixed=[]
        # fixed space: kernel of M+1
        MP1=[M[j]^(1<<j) for j in range(2*C)]
        # compute kernel by brute linear algebra: solve via elimination tracking combos
        basis={}; ker=[]
        for j,c in enumerate(MP1):
            v=c; comb=1<<j
            while v:
                h=v.bit_length()-1
                if h in basis: bv,bc=basis[h]; v^=bv; comb^=bc
                else: basis[h]=(v,comb); break
            if v==0: ker.append(comb)
        if len(img)!=2 or len(ker)!=2: badS.append(('dims',C,len(img),len(ker)))
        # image == fixed space
        if not (len(rank_and_basis(img+ker))==len(ker)==len(img)) : badS.append(('img!=fix',C))
        # fixed vectors (x|x) with (u^2+u+1)x=0
        for k in ker:
            x=k&((1<<C)-1); z=k>>C
            if x!=z: badS.append(('fix not x=z',C))
        # kernel of S = orthogonal of fixed
        for j in range(2*C):
            a=1<<j
            inker = f2_apply(S,a)==0
            orth = all(symp(a,b,C)==0 for b in ker)
            if inker!=orth: badS.append(('ker',C)); break
rec(f"Theorem C (C=2..{CMAX}) failures: {badC}")
rec("  L(C), C=2..40: "+", ".join(f"{C}:{Ls[C]}" for C in range(2,41)))
rec(f"Theorem F (no M^(L/p) of the form u^d 1), C=2..{CMAX}: failures {badF}")
rec(f"Lemma 15 (S=0 if 3∤C; image=fixed dim 2; kernel=orthogonal), C=3..{CMAX}: failures {badS}")
# M^{L/2} at C=2^w
res=[]
for w in range(2,8):
    C=2**w
    if C>CMAX: break
    L=Ls[C]; Mh=f2_pow(ringM(C),L//2)
    # (1+u^{C/4}+u^{-C/4}) * 1
    B=[ (1<<j) ^ (1<<((j+C//4)%C)) ^ (1<<((j-C//4)%C)) for j in range(C)]
    target=[]
    for half in range(2):
        for j in range(C): target.append(B[j]<<(half*C))
    res.append((C, L, Mh==target, Mh==shift_scalar(C,C//2)))
rec(f"Theorem F proof, M_C^(L/2) == (1+u^(C/4)+u^(-C/4))1 at C=2^w, and == u^(C/2)1 ? : {res}")
# Corollary 3 (needs P(N) from chain formula, recomputed here)
def P_pred(N):
    n1=N+1; v=0; q=n1
    while q%2==0: q//=2; v+=1
    e = v+2 if q%3==0 else (v+1 if q>1 else v)
    items=[3] if v>=1 else []
    items+= [o(d) for d in range(5,q+1,2) if q%d==0]
    return 2**e*lcm(*items)
bad3=[N for N in range(2,CMAX//2) if Ls[2*(N+1)]!=lcm(3,P_pred(N))]
rec(f"Corollary 3, N=2..{CMAX//2-1}: failures {bad3}")
# signed: Theorem D, E, G(d)
badD=[]
rec(f"Theorems D, E, G(d) with exact signs, C=3..{CTAB}:")
for C in range(3,CTAB+1):
    t=time.time()
    L=Ls[C]
    U=tab_from_terms(C,ring_terms(C),1)
    if not check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), L): badD.append(('D',C))
    for s in [0]:
        sm=[1]*C; sm[s]=-1
        Ue=tab_from_terms(C,ring_terms(C,site_m=sm),1)
        want=2*L if C%3==0 else L
        if not check_exact_order(lambda k: Ue.power(k), lambda T: T.is_identity(), want): badD.append(('E',C))
    Ug=tab_from_terms(C,ring_terms(C,mg=0),1)
    want=4*C if C%2 else C
    if not check_exact_order(lambda k: Ug.power(k), lambda T: T.is_identity(), want): badD.append(('Gd',C))
    if C<=12: rec(f"  C={C} L={L} ({time.time()-t:.1f}s)")
rec(f"  failures: {badD}")
open('/home/claude/qe_t3_audit/audit_ring_out.txt','w').write("\n".join(out)+"\n")
