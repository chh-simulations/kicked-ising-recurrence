# Dense periods for small sizes (step 1/2 of the audit)
import numpy as np, sys, time
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_dense import *
pi=np.pi
out=[]
def rec(s): print(s); out.append(s)
rec("chain default N=2..9:")
for N in range(2,10):
    rec(f"  N={N} T_rec={period(chain(N))[0]}")
rec("G(a) g=0 and g=pi/2; G(b) g=3pi/4; G(c) g=b=0:")
for N in range(2,10):
    a0=period(chain(N,g=0))[0]; a2=period(chain(N,g=pi/2))[0]; b=period(chain(N,g=3*pi/4))[0]
    c=period(chain(N,g=0,b1=0,bN=0))[0]
    U=chain(N,g=0,b1=0,bN=0); V=np.linalg.matrix_power(U,2*N)
    Pi=np.array([[1.]],complex)
    for k in range(N): Pi=np.kron(Pi,Ym)
    ratio=V@Pi.conj().T
    rec(f"  N={N} g=0:{a0} g=pi/2:{a2} g=3pi/4:{b} g=b=0:{c} (2(N+1)={2*(N+1)}, 4N={4*N}); U^(2N) ∝ Y..Y: {is_scalar(ratio)}")
rec("Cor 2: reversed g on site s (s=1..N), reversed b1:")
for N in range(2,10):
    res=[]
    for s in range(N):
        gs=[pi/4]*N; gs[s]=-pi/4
        res.append(period(chain(N,gs=gs))[0])
    rb=period(chain(N,b1=-pi/4))[0]
    rec(f"  N={N} rev g at s=1..N: {res}; rev b1: {rb}")
rec("ring default (Thm D), one reversed field (Thm E), no field (G(d)):")
for C in range(3,11):
    t=time.time()
    d=period(ring(C))[0]
    gs=[pi/4]*C; gs[0]=-pi/4
    e=period(ring(C,gs=gs))[0]
    gd=period(ring(C,g=0))[0]
    rec(f"  C={C} ring:{d} reversed:{e} nofield:{gd}  ({time.time()-t:.1f}s)")
open('/home/claude/qe_t3_audit/audit_dense_periods_out.txt','w').write("\n".join(out)+"\n")
