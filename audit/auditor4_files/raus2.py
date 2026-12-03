import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
H1=np.array([[1,1],[1,-1]])/np.sqrt(2)
def CZd(N):
    z=zvals(N); d=np.ones(2**N)
    for j in range(N-1): d*=np.where((z[j]==-1)&(z[j+1]==-1),-1,1)
    return d
for N in range(2,9):
    idx=np.arange(2**N); rev=np.array([int(format(i,'0%db'%N)[::-1],2) for i in idx])
    Ref=np.zeros((2**N,2**N)); Ref[rev,idx]=1
    T=np.diag(CZd(N))@reduce(np.kron,[H1]*N)
    R=np.linalg.matrix_power(T,N+1)
    print(N,'T^(N+1)==Refl exactly:',np.allclose(R,Ref),' -Refl:',np.allclose(R,-Ref))
