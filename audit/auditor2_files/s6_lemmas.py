import random
from formulas import *
import numpy as np
random.seed(1)
def geo_sum(M,P):
    # S = 1+M+...+M^{P-1} by binary method
    n=M.shape[0]; I=np.eye(n,dtype=np.int64)
    S=np.zeros((n,n),dtype=np.int64); Pw=I.copy()  # S_k, M^k
    for bit in bin(P)[2:]:
        S=matmul2(S,(I+Pw)%2); Pw=matmul2(Pw,Pw)
        if bit=='1':
            S=(I+matmul2(S,M))%2; Pw=matmul2(Pw,M)
    return S
def rank2(A):
    A=A.copy()%2; r=0; rows,cols=A.shape
    for c in range(cols):
        piv=[i for i in range(r,rows) if A[i,c]]
        if not piv: continue
        A[[r,piv[0]]]=A[[piv[0],r]]
        for i in range(rows):
            if i!=r and A[i,c]: A[i]^=A[r]
        r+=1
    return r
bad=0
# Lemma S and fix: N=2..60
for N in range(2,61):
    M=tab_matrix(chain_tab(N)); P=P_formula(N); S=geo_sum(M,P)
    I=np.eye(2*N,dtype=np.int64); fixdim=2*N-rank2((M+I)%2)
    if (N+1)%3:
        ok= not S.any() and fixdim==0
    else:
        u=np.array([1 if j%3 else 0 for j in range(1,N+1)]); q=np.concatenate([u,u])
        # <a,q> = a_x.q_z + a_z.q_x ; S a = <a,q> q  -> S = q (Jq)^T with J swap
        Jq=np.concatenate([u,u])  # swap of (u|u) is (u|u)
        ok= np.array_equal(S, np.outer(q,Jq)%2) and fixdim==1
    bad+=not ok
print("Lemma S / fix N=2..60 fails:",bad)
# Lemma ringS: C=3..60 dims
b2=0
def ringmat(C):
    return tab_matrix(ring_tab(C))
for C in range(3,61):
    M=ringmat(C); L=L_formula(C); S=geo_sum(M,L); I=np.eye(2*C,dtype=np.int64)
    fixdim=2*C-rank2((M+I)%2); rS=rank2(S)
    if C%3: ok= not S.any()
    else: ok = fixdim==2 and rS==2
    b2+= not ok
print("Lemma ringS C=3..60 fails:",b2)
# Theorem B for pU_F, random p, N=2..30
b3=0; seen=set()
for N in range(2,31):
    T=chain_tab(N); P=P_formula(N)
    for _ in range(3):
        x=random.getrandbits(N); z=random.getrandbits(N)
        pt=Tab(N,[(1<<j,0,2*((z>>j)&1)) for j in range(N)],[(0,1<<j,2*((x>>j)&1)) for j in range(N)])  # conj by X^xZ^z
        V=pt.after(T)
        VP=V.power(P); per=P if VP.is_identity() else 2*P
        if (N+1)%3==0:
            u=sum(1<<(j-1) for j in range(1,N+1) if j%3)
            Qimg=V.apply((u,u,(u.bit_count())%4)) # Q = prod Y = i^{|u|} X^u Z^u ; check sign
            Q=(u,u,u.bit_count()%4)
            eps = +1 if Qimg==Q else (-1 if Qimg==(u,u,(Q[2]+2)%4) else None)
            exp = 2*P if eps==1 else P; seen.add(eps)
        else: exp=P
        b3+= per!=exp
print("Theorem B for pU_F N=2..30 fails:",b3,"eps seen",seen)
# Remark o: o(d) | 2^{2k}-1
b4=0
for d in range(5,130,2):
    k=next(k for k in range(1,d) if pow(2,k,d) in (1,d-1))
    b4+= (2**(2*k)-1)%o(d)!=0
print("Remark o d=5..129 fails:",b4)
# Lemma chi: G_q squarefree / (l+1)^2 H_q ; check chi = minpoly via cyclicity rank
b5=0
for N in range(2,41):
    M=tab_matrix(chain_tab(N)); n=2*N
    # cyclic: Krylov of random vector has rank 2N for some vector
    v=np.zeros(n,dtype=np.int64); v[0]=1
    K=[v]; 
    for _ in range(n-1): K.append(matmul2(M,K[-1].reshape(-1,1)).ravel())
    if rank2(np.array(K))!=n:
        # try a few random vectors
        okc=False
        for _ in range(10):
            v=np.array([random.randint(0,1) for _ in range(n)]); K=[v]
            for _ in range(n-1): K.append(matmul2(M,K[-1].reshape(-1,1)).ravel())
            if rank2(np.array(K))==n: okc=True;break
        b5+= not okc
print("Lemma cyclic N=2..40 fails:",b5)
