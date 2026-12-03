import numpy as np
def path(N):
    A=np.zeros((N,N),np.uint8)
    for j in range(N-1): A[j,j+1]=A[j+1,j]=1
    return A
def cyc(C):
    A=np.zeros((C,C),np.uint8)
    for j in range(C): A[j,(j+1)%C]^=1; A[(j+1)%C,j]^=1
    return A
def step(B):
    n=B.shape[0]; I=np.eye(n,dtype=np.uint8)
    return np.block([[B,I],[I,np.zeros((n,n),np.uint8)]])
def order(M,maxn=10**6):
    n=M.shape[0]; I=np.eye(n,dtype=np.uint8); P=M.copy()
    Mi=M.astype(np.int64)
    for k in range(1,maxn+1):
        if (P==I).all(): return k
        P=(P.astype(np.int64)@Mi%2).astype(np.uint8)
    return None
