# Lemma 1, Lemma 12, rule of Sec. 6; tableau cross-checked against dense unitaries
import numpy as np, sys, random
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
from audit_dense import *
out=[]
def rec(s): print(s); out.append(s)

def pauli_dense(p,n):
    x,z,r=p
    M=np.array([[1.]],complex)
    for k in range(n):
        f=I2.astype(complex)
        if (x>>k)&1: f=f@Xm
        if (z>>k)&1: f=f@Zm
        M=np.kron(M,f)
    # ordering: prod over sites of X^x Z^z equals prod X * prod Z (different sites commute)
    return (1j)**r*M
def tab_vs_dense(T,U,n):
    for g,img in zip([X(j) for j in range(n)]+[Z(j) for j in range(n)], T.rows):
        lhs=U@pauli_dense(g,n)@U.conj().T
        if not np.allclose(lhs,pauli_dense(img,n),atol=1e-9): return False
    return True
# NOTE: dense uses site 0 as most significant qubit, kron order site0..site n-1, consistent with pauli_dense.
rec("tableau vs dense, chain default and random Clifford fields m_j, N=2..6:")
rng=random.Random(1)
for N in range(2,7):
    ok=tab_vs_dense(tab_from_terms(N,chain_terms(N),1),chain(N),N)
    oks=[]
    for trial in range(5):
        ms=[rng.randrange(8) for _ in range(N)]
        T=tab_from_terms(N,[((1<<j)|(1<<(j+1)),1) for j in range(N-1)]+[(1<<j,ms[j]) for j in range(N)],1)
        U=floquet(N,pi/4 if False else np.pi/4,np.pi/4,[m*np.pi/4 for m in ms],[(j,j+1) for j in range(N-1)])
        oks.append(tab_vs_dense(T,U,N))
    rec(f"  N={N}: default {ok}; random fields {all(oks)}")
rec("ring tableau vs dense C=3..6:")
for C in range(3,7):
    rec(f"  C={C}: {tab_vs_dense(tab_from_terms(C,ring_terms(C),1),ring(C),C)}")

# Lemma 1: U X_j U^-1 = - X_{j-1} Y_j X_{j+1}; U Z_j U^-1 = X_j
def lemma1(T,n,ring=False):
    bad=[]
    for j in range(n):
        p=(0,0,0)
        nb=[j-1,j+1]
        if ring: nb=[(j-1)%n,(j+1)%n]
        p=pmulP(p,(0,0,2))  # minus sign
        for k in [nb[0]]:
            if 0<=k<n: p=pmulP(p,X(k))
        p=pmulP(p,Y(j))
        for k in [nb[1]]:
            if 0<=k<n: p=pmulP(p,X(k))
        if T.rows[j]!=p: bad.append(('X',j))
        if T.rows[n+j]!=X(j): bad.append(('Z',j))
    return bad
bads=[N for N in range(2,61) if lemma1(tab_from_terms(N,chain_terms(N),1),N)]
rec(f"Lemma 1 (exact signs) fails for N in 2..60: {bads}")
bads=[C for C in range(3,61) if lemma1(tab_from_terms(C,ring_terms(C),1),C,ring=True)]
rec(f"Lemma 12 (exact signs) fails for C in 3..60: {bads}")
# matrix equals M
def chainM(N): return f2_from_blocks(N,[c ^ (1<<j) for j,c in enumerate(path_adj(N))])
bads=[N for N in range(2,129) if tab_to_f2(tab_from_terms(N,chain_terms(N),1))!=chainM(N)]
rec(f"matrix of U_F == M fails for N in 2..128: {bads}")
bads=[C for C in range(3,129) if tab_to_f2(tab_from_terms(C,ring_terms(C),1))!=f2_from_blocks(C,[c^(1<<j) for j,c in enumerate(ring_adj(C))])]
rec(f"matrix of U_C == M_C fails for C in 3..128: {bads}")
# Sec. 6 rule
def rule_B(N,ms):
    A=path_adj(N); cols=[]
    for j in range(N):
        nn = (1 if j>0 else 0)+(1 if j<N-1 else 0)
        D = 1 if ((nn==2 and ms[j]%2==1) or (nn==1 and ms[j]%2==0)) else 0
        cols.append(A[j] ^ (D<<j))
    return f2_from_blocks(N,cols)
fails=0; tot=0
for N in range(2,25):
    for trial in range(40):
        ms=[rng.randrange(8) for _ in range(N)]
        T=tab_from_terms(N,[((1<<j)|(1<<(j+1)),1) for j in range(N-1)]+[(1<<j,ms[j]) for j in range(N)],1)
        tot+=1
        if tab_to_f2(T)!=rule_B(N,ms): fails+=1
rec(f"Sec.6 rule (J=h=pi/4, site angles m_j pi/4 random in 0..7), N=2..24, {tot} cases: {fails} failures")
# what if N=1? (rule outside range) and what if J or h differ? only note
open('/home/claude/qe_t3_audit/audit_step_out.txt','w').write("\n".join(out)+"\n")
