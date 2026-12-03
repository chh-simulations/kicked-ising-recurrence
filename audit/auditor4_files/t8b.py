import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
w=np.exp(1j*np.pi/4)
for N in range(2,9):
    idx=np.arange(2**N); rev=np.array([int(format(i,'0%db'%N)[::-1],2) for i in idx])
    Ref=np.zeros((2**N,2**N)); Ref[rev,idx]=1
    for g in (0,np.pi/2):
        U=UF(N,g=g); P=np.linalg.matrix_power(U,N+1)
        X=Ref.T@P  # = Ref^-1 P
        # is X scalar?
        sc=np.allclose(X,X[0,0]*np.eye(2**N))
        print(N,'g=%.2f'%g,'U^(N+1)=c*Refl:',sc)
