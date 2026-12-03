import numpy as np, sys
from functools import reduce
I2=np.eye(2); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
def zvals(N):
    # z_j = +1 for bit 0, -1 for bit 1; site 1 = most significant
    idx=np.arange(2**N)
    return np.array([1-2*((idx>>(N-1-j))&1) for j in range(N)])
def kick(N,h=np.pi/4):
    k=np.cos(h)*I2-1j*np.sin(h)*Y
    return reduce(np.kron,[k]*N)
def UF(N,J=np.pi/4,g=np.pi/4,h=np.pi/4,b1=np.pi/4,bN=np.pi/4,ring=False,flip=None):
    z=zvals(N)
    E=np.zeros(2**N)
    nb=N if ring else N-1
    for j in range(nb): E+=J*z[j]*z[(j+1)%N]
    for j in range(N): E+=g*z[j]*(-1 if flip==j else 1)
    if not ring: E+=b1*z[0]+bN*z[N-1]
    return kick(N,h)@np.diag(np.exp(-1j*E))
def period(U,maxn=5000,tol=1e-8):
    V=U.copy(); d=U.shape[0]
    for n in range(1,maxn+1):
        c=V[0,0]
        if abs(abs(c)-1)<1e-6 and np.allclose(V,c*np.eye(d),atol=tol):
            return n,c
        V=V@U
    return None,None
