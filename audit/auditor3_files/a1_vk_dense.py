import numpy as np, itertools
from functools import reduce
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]).astype(complex)
P={'I':I,'X':X,'Y':Y,'Z':Z}
def expm_h(Hm,coef):  # exp(coef*H), H hermitian
    w,v=np.linalg.eigh(Hm); return (v*np.exp(coef*w))@v.conj().T
n=np.array([-1,1,-1]); S=-X+Y-Z
print("S^2==3:",np.allclose(S@S,3*I))
W=expm_h(S,1j*np.pi/(3*np.sqrt(3)))
print("W == (1+iS)/2:",np.allclose(W,(I+1j*S)/2))
def conj(U,O): return U@O@U.conj().T
def name(O):
    for a in 'IXYZ':
        for s in [1,-1,1j,-1j]:
            if np.allclose(O,s*P[a]): return f"{s}{a}"
print("W X W^-1 =",name(conj(W,X))," W Z W^-1 =",name(conj(W,Z))," W Y W^-1 =",name(conj(W,Y)))
def op(C,d):
    return reduce(np.kron,[P[d.get(j,'I')] for j in range(C)])
def ident(O,C):
    D=2**C
    for labs in itertools.product('IXYZ',repeat=C):
        Pm=reduce(np.kron,[P[a] for a in labs]); t=np.trace(Pm.conj().T@O)/D
        if abs(abs(t)-1)<1e-9: return (np.round(t,6),''.join(labs))
    return None
for C in [3,4,5]:
    Hz=sum(op(C,{s:'Z',(s+1)%C:'Z'}) for s in range(C))
    Hs=sum(op(C,{s:'X'})*(-1)+op(C,{s:'Y'})-op(C,{s:'Z'}) for s in range(C))
    B=np.diag(np.exp(1j*np.pi/4*np.real(np.diag(Hz))))
    A=reduce(np.kron,[W]*C)
    Uf=A@B
    # check A equals expm of Hs
    if C==3: print("A==exp(i pi/(3sqrt3) sum):",np.allclose(A,expm_h(Hs,1j*np.pi/(3*np.sqrt(3)))))
    for s in [0,1]:
        print(C,s,"Uf Z Uf^-1",ident(conj(Uf,op(C,{s:'Z'})),C),"Uf X Uf^-1",ident(conj(Uf,op(C,{s:'X'})),C),"B X B^-1",ident(conj(B,op(C,{s:'X'})),C))
    # period
    D=2**C;M=np.eye(D,dtype=complex)
    for k in range(1,200):
        M=Uf@M
        if abs(abs(np.trace(M))/D-1)<1e-9 and np.allclose(M,M[0,0]*np.eye(D)): print("period",C,k);break
