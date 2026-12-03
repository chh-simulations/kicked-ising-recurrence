# dense unitaries as reference for the tableaux (signs included)
import sys, numpy as np
from scipy.linalg import expm
from lib import *
I2=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
def op(n, j, P):
    m=np.array([[1]],complex)
    for s in range(n): m=np.kron(m, P if s==j else I2)
    return m
def pauli_dense(n,p):
    x,z,k=p; m=np.eye(2**n,dtype=complex)*(1j**k)
    for j in range(n):
        if (x>>j)&1: m=m@op(n,j,X)
    for j in range(n):
        if (z>>j)&1: m=m@op(n,j,Z)
    return m
def chain_dense(N,J,g,h,b1,bN,gs=None):
    H=sum(J*np.pi/4*op(N,j,Z)@op(N,j+1,Z) for j in range(N-1))
    for j in range(N):
        gj=g if gs is None else gs[j]
        H=H+(gj+(b1 if j==0 else 0)+(bN if j==N-1 else 0))*np.pi/4*op(N,j,Z)
    Uh=expm(-1j*h*np.pi/4*sum(op(N,j,Y) for j in range(N)))
    return Uh@expm(-1j*H)
def ring_dense(C,J,g,h,gs=None):
    H=sum(J*np.pi/4*op(C,j,Z)@op(C,(j+1)%C,Z) for j in range(C))
    for j in range(C):
        gj=g if gs is None else gs[j]; H=H+gj*np.pi/4*op(C,j,Z)
    Uh=expm(-1j*h*np.pi/4*sum(op(C,j,Y) for j in range(C)))
    return Uh@expm(-1j*H)
def vk_dense(C):
    G=expm(1j*np.pi/(3*np.sqrt(3))*(-X+Y-Z))
    Gall=np.array([[1]],complex)
    for s in range(C): Gall=np.kron(Gall,G)
    E=expm(1j*np.pi/4*sum(op(C,j,Z)@op(C,(j+1)%C,Z) for j in range(C)))
    return Gall@E
def tab_vs_dense(T,U):
    n=T.n; Ud=U.conj().T
    for j in range(n):
        for P,img in ((op(n,j,X),T.ix[j]),(op(n,j,Z),T.iz[j])):
            if not np.allclose(U@P@Ud, pauli_dense(n,img), atol=1e-9): return False
    return True
def dense_period(U,maxn=5000):
    V=U.copy(); d=U.shape[0]
    for n in range(1,maxn+1):
        if abs(abs(np.trace(V))-d)<1e-6: return n
        V=V@U
    return None
