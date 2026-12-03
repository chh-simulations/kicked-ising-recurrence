import numpy as np, sys
sys.path.insert(0,'/home/claude/qe_t3_audit5/work')
from a5_gf2 import mm, mpow, path, eye, blk
# Raussendorf remark 2 on F2, N=2..64: Z_j in the stabilizer group of T^t|0> iff T^{-t} Z_j T^t has x-part 0
bad=[]
for N in range(2,65):
    A=path(N); I=eye(N); Zr=np.zeros((N,N),dtype=np.int64)
    MT=np.block([[Zr,I],[I,A]])          # conjugation by T in (x|z): X->Z, Z->X Z_nbrs
    MTi=mpow(MT,4*(N+1)-1)               # inverse, since MT^(2(N+1)) = 1 is checked below
    assert np.array_equal(mpow(MT,2*(N+1)),eye(2*N))
    V=np.vstack([Zr,I])                  # columns: Z_j
    for t in range(1,2*(N+1)):
        V=mm(MTi,V)
        zonly=[j for j in range(N) if not V[:N,j].any()]
        if (t%(N+1)!=0 and zonly) or (t%(N+1)==0 and len(zonly)!=N): bad.append((N,t,zonly))
    # order of MT exactly 2(N+1)
    if np.array_equal(mpow(MT,N+1),eye(2*N)): bad.append((N,'order'))
    # convention: matrix of T in (x|z) is inverse of M0, and M0 (x|z) equals C=[[G,1],[1,0]] literally
    M0=blk(A); F=np.block([[Zr,I],[I,Zr]])
    if not np.array_equal(mm(MT,M0),eye(2*N)) or np.array_equal(mm(mm(F,M0),F),M0): bad.append((N,'conv'))
print("remark-2 / convention failures:",bad[:10])
