import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
print('Theorem 8 dense: b1=bN=0')
for N in range(2,11):
    U=UF(N,b1=0,bN=0); T,c=period(U,maxn=400)
    print(N,T,np.round(c,5) if c is not None else None,flush=True)
