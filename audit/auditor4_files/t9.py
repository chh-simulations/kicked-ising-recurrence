import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from dense import *
w=np.exp(1j*np.pi/4)
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
pub=[8,12,10,48,18,24,56,60,62]
for N in range(2,12):
    U=UF(N); T,c=period(U)
    eps=1 if N%6==0 else 0
    pred=(-1)**eps*w**((3*N+1)*T)
    alt = 1 if (T%4==0) else jac(3,N+1)*(-1j)**(T//2)
    V=U/w**(3*N+1); tr=np.trace(V)
    print(N,T,pub[N-2] if N<=10 else '-',np.round(c,6),np.round(pred,6),np.round(alt,6),'trV',np.round(tr,6), 'T%8',T%8)
