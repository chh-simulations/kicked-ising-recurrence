# Dense-unitary checks (numpy), independent of the tableau code.
import numpy as np, sys
sys.path.insert(0,'/home/claude/qe_t3_audit')
I2=np.eye(2); Xm=np.array([[0,1],[1,0]],complex); Ym=np.array([[0,-1j],[1j,0]]); Zm=np.diag([1.,-1.]).astype(complex)
def op(P,j,n):
    out=np.array([[1.]],complex)
    for k in range(n): out=np.kron(out, P if k==j else I2)
    return out
def zdiag(j,n):
    # diagonal of Z_j in computational basis (site 0 most significant)
    idx=np.arange(2**n); return 1-2*((idx>>(n-1-j))&1)
def floquet(n, J, h, fields, bonds):
    """U = U_h exp(-iH), H = J sum_bonds Z Z + sum_j fields[j] Z_j"""
    H=np.zeros(2**n)
    for (a,b) in bonds: H+= J*zdiag(a,n)*zdiag(b,n)
    for j in range(n): H+= fields[j]*zdiag(j,n)
    Ui=np.exp(-1j*H)
    uh=np.cos(h)*I2-1j*np.sin(h)*Ym
    Uh=np.array([[1.]],complex)
    for k in range(n): Uh=np.kron(Uh,uh)
    return Uh*Ui[None,:]
def chain(N,J=np.pi/4,h=np.pi/4,g=np.pi/4,b1=np.pi/4,bN=np.pi/4,gs=None):
    f=[g]*N if gs is None else list(gs)
    f[0]+=b1; f[N-1]+=bN
    return floquet(N,J,h,f,[(j,j+1) for j in range(N-1)])
def ring(C,g=np.pi/4,gs=None):
    f=[g]*C if gs is None else list(gs)
    return floquet(C,np.pi/4,np.pi/4,f,[(j,(j+1)%C) for j in range(C)])
def is_scalar(U,tol=1e-8):
    c=U[0,0]
    return abs(abs(c)-1)<tol and np.allclose(U,c*np.eye(U.shape[0]),atol=tol)
def period(U,nmax=5000):
    V=U.copy()
    for n in range(1,nmax+1):
        if is_scalar(V): return n, V[0,0]
        V=U@V
    return None,None
