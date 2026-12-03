import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
w=np.exp(1j*np.pi/4)
for C in range(3,11):
    U=UF(C,ring=True,b1=0,bN=0); T,c=period(U,maxn=200)
    V=U/w**(3*C)
    t1=np.trace(V); t2=np.trace(V@V)
    print(C,T,np.round(c,6),'pred',np.round(w**(3*C*T),6),'trV',np.round(t1,6),'trV2',np.round(t2,6),'formula',2*(-1)**C+2*np.cos(np.pi*C/3),flush=True)
# transfer matrices
S=np.array([[-1j,1],[1,-1j]]); D=np.diag([-1j,1]); t=(1-1j)/2*S@D
print('tr t, det t',np.trace(t),np.linalg.det(t))
t2m=0.5*np.array([[-1j,-1j,-1j,-1j],[1,-1,1,-1],[1,1,-1,-1],[1j,-1j,-1j,1j]])
print('charpoly t2',np.round(np.poly(t2m),8), 'expected',np.poly([-1,-1,np.exp(1j*np.pi/3),np.exp(-1j*np.pi/3)]).round(8))
for C in range(3,11):
    print(C,np.round(np.trace(np.linalg.matrix_power(t2m,C)),6))
# chain trace formula
for N in range(2,9):
    U=UF(N); V=U/w**(3*N+1)
    f=((1-1j)/2)**2*np.array([1,1])@D@D@np.linalg.matrix_power(t,N-2)@S@D@D@np.array([1,1])
    print('chain',N,np.round(np.trace(V),6),np.round(f,6))
