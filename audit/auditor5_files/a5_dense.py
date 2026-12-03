# Auditor's own dense-matrix checks (written before opening suite/).
import numpy as np
from functools import reduce
pi=np.pi
I2=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
Hd=np.array([[1,1],[1,-1]])/np.sqrt(2)
def kron(l): return reduce(np.kron,l)
def zdiag(N):
    # z[s,j] = +-1 eigenvalue of Z_j for basis state s (site 1 = most significant)
    s=np.arange(2**N)[:,None]; j=np.arange(N)[None,:]
    return 1-2*((s>>(N-1-j))&1)
def UF(N,J=pi/4,g=pi/4,h=pi/4,b1=pi/4,bN=pi/4):
    z=zdiag(N)
    E=J*np.sum(z[:,:-1]*z[:,1:],axis=1)+g*z.sum(1)+b1*z[:,0]+bN*z[:,-1]
    uy=np.cos(h)*I2-1j*np.sin(h)*Y
    return kron([uy]*N)@np.diag(np.exp(-1j*E))
def scalar(U):
    c=U[0,0]
    return c if np.allclose(U,c*np.eye(U.shape[0]),atol=1e-8) else None
def period(U,maxn):
    V=np.eye(U.shape[0],dtype=complex)
    for n in range(1,maxn+1):
        V=V@U
        c=scalar(V)
        if c is not None: return n,c
    return None,None
def jac3(n): return 1 if n%12 in (1,11) else (-1 if n%12 in (5,7) else 0)
pub=[8,12,10,48,18,24,56,60,62]
def fmt(c): return {1:'1',1j:'i',-1:'-1',-1j:'-i'}.get(complex(np.round(c.real,6),np.round(c.imag,6)),repr(c))
print("N Trec phase  intro-rule  Thm9-eq(phase)")
for N in range(2,11):
    U=UF(N); T,c=period(U,200)
    if N%2==1 or (N+1)%3==0: rule=1
    else: rule=jac3(N+1)*(-1j)**(T//2)
    eps=1 if N%6==0 else 0
    eq=(-1)**eps*np.exp(1j*pi/4*((3*N+1)*T%8))
    print(N,T,pub[N-2]==T,fmt(c),fmt(rule),fmt(eq), np.isclose(c,rule) and np.isclose(c,eq))
# g = 3pi/4 versus g = pi/4 times prod X
print("g=3pi/4 checks: N, U3 ~ PX.UF, U3 ~ UF.PX, PX commutes with Q (3|N+1)")
for N in range(2,10):
    U1=UF(N); U3=UF(N,g=3*pi/4); PX=kron([X]*N)
    def prop(A,B):
        k=np.argmax(abs(B)); r=A.flat[k]/B.flat[k]; return np.allclose(A,r*B,atol=1e-9)
    Q=kron([Y if j%3 else I2 for j in range(1,N+1)])
    print(N,prop(U3,PX@U1),prop(U3,U1@PX), np.allclose(PX@Q,Q@PX) if (N+1)%3==0 else '-', period(U3,300)[0], period(U1,300)[0])
# Theorem 8: no boundary fields
print("Thm8 periods N=2..10 (paper: 6,24,12,30,48,18,24,168,60):",[period(UF(N,b1=0,bN=0),400)[0] for N in range(2,11)])

# g=0 : Raussendorf's T = (prod CZ)(prod H), H applied first
def CZall(N):
    z=zdiag(N); return np.diag(np.where(np.sum((z[:,:-1]==-1)&(z[:,1:]==-1),axis=1)%2==1,-1,1)).astype(complex)
def Rop(N):
    R=np.zeros((2**N,2**N));
    for s in range(2**N):
        r=int(format(s,'0%db'%N)[::-1],2); R[r,s]=1
    return R
print("Raussendorf: N, T^(N+1)==R exactly, T^(N+1)/R scalar, T^n multiple of I for n<2(N+1)?, U_F(g=0)^(2(N+1)) == (-i)^((N+1)^2), <S_Z(t)> t=0..2N+2")
for N in range(2,11):
    T=CZall(N)@kron([Hd]*N); R=Rop(N)
    TN=np.linalg.matrix_power(T,N+1)
    ex=np.allclose(TN,R); 
    k=np.argmax(abs(R)); ratio=TN.flat[k]/R.flat[k]; prop=np.allclose(TN,ratio*R)
    small=[n for n in range(1,2*(N+1)) if scalar(np.linalg.matrix_power(T,n)) is not None]
    U0=UF(N,g=0); c=scalar(np.linalg.matrix_power(U0,2*(N+1)))
    psi=np.zeros(2**N,complex); psi[0]=1; z=zdiag(N); SZ=z.sum(1)
    sig=[]
    for t in range(0,2*N+3):
        sig.append(int(np.round(np.real(np.vdot(psi,SZ*psi)))) if abs(np.imag(np.vdot(psi,SZ*psi)))<1e-9 else None)
        psi=T@psi
    print(N,ex,fmt(ratio) if prop else 'notprop',small,fmt(c) if c is not None else None, fmt((-1j)**((N+1)**2)), sig)
print("g=pi/2: N, U^(N+1) == phase*R ?, period")
for N in range(2,10):
    U=UF(N,g=pi/2); R=Rop(N); UN=np.linalg.matrix_power(U,N+1)
    k=np.argmax(abs(R)); r=UN.flat[k]/R.flat[k]
    # conj by Hadamards to compare with T convention as well
    Hn=kron([Hd]*N); W=Hn@UN@Hn
    print(N, np.allclose(UN,r*R), np.allclose(W, (W.flat[k]/R.flat[k])*R), period(U,100)[0])
