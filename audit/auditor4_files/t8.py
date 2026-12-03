import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
w=np.exp(1j*np.pi/4)
H1=np.array([[1,1],[1,-1]])/np.sqrt(2); S1=np.diag([1,1j])
def kr(ops): return reduce(np.kron,ops)
def CZdiag(N,ring=False):
    z=zvals(N); d=np.ones(2**N,complex)
    nb=N if ring else N-1
    for j in range(nb):
        d*=np.where((z[j]==-1)&(z[(j+1)%N]==-1),-1,1)
    return d
print('Eq (4) circuit check')
for N in range(2,8):
    U=UF(N)
    C=w**(-(2*N+1))*kr([H1@S1]*N)@np.diag(CZdiag(N))
    print(N,np.allclose(U,C))
print('g=0 circuit (eq g0) and Raussendorf phase')
for N in range(2,9):
    U=UF(N,g=0)
    C=w**(-(N+1))*kr([H1]*N)@np.diag(CZdiag(N))
    T,c=period(U)
    P=np.linalg.matrix_power(U,2*(N+1))
    print(N,np.allclose(U,C),'Trec',T,'2(N+1)',2*(N+1),'U^2(N+1) scalar',np.allclose(P,P[0,0]*np.eye(2**N)),np.round(P[0,0],6),'pred',(-1j)**((N+1)**2))
    # T = CZ * H (CZ applied after H) ; T^(N+1) reflection?
    Tm=np.diag(CZdiag(N))@kr([H1]*N)
    R=np.linalg.matrix_power(Tm,N+1)
    # reflection permutation
    idx=np.arange(2**N); rev=np.array([int(format(i,'0%db'%N)[::-1],2) for i in idx])
    Ref=np.zeros((2**N,2**N)); Ref[rev,idx]=1
    Tm2=kr([H1]*N)@np.diag(CZdiag(N))
    R2=np.linalg.matrix_power(Tm2,N+1)
    print('   T=CZ.H: T^(N+1)=c*Refl?',np.allclose(R,R[np.argmax(abs(R[:,0])),0]*Ref) , ' T=H.CZ:',np.allclose(R2,R2[np.argmax(abs(R2[:,0])),0]*Ref))
print('g=pi/2: does U^(N+1) carry signs (i.e. is it a scalar times reflection-like Pauli-free op?)')
for N in range(2,9):
    U=UF(N,g=np.pi/2); T,c=period(U)
    print(N,'Trec',T,'2(N+1)',2*(N+1), 'phase',np.round(c,6))
