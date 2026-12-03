# chain: order of M (exact) and recurrence period with signs, N in range given
import sys, time
from formulas import *
import numpy as np
a,b=int(sys.argv[1]),int(sys.argv[2])
def Qvec(N):
    u=sum(1<<(j-1) for j in range(1,N+1) if j%3!=0); return u
bad=0
for N in range(a,b+1):
    t0=time.time()
    T=chain_tab(N); M=tab_matrix(T); P=P_formula(N)
    I=np.eye(2*N,dtype=np.int64)
    okP = np.array_equal(matpow2(M,P),I) and all(not np.array_equal(matpow2(M,P//p),I) for p in primes_of(P))
    TP=T.power(P); assert TP.is_pauli_conj()
    rx,rz=TP.residue()
    Tr = P if (rx,rz)==(0,0) else 2*P
    if Tr==2*P: assert T.power(2*P).is_identity()
    # residue predicted: Q if 3|N+1 else identity
    qv=Qvec(N)
    predR=(qv,qv) if (N+1)%3==0 else (0,0)
    ok = okP and Tr==Trec_formula(N) and (rx,rz)==predR
    bad+= not ok
    print(f"N={N} P={P} orderOK={okP} Trec={Tr} formula={Trec_formula(N)} residue_is_Q={(rx,rz)==predR} {'OK' if ok else 'FAIL'} t={time.time()-t0:.1f}s",flush=True)
print("FAILS",bad)
