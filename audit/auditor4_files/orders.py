import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from f2 import *
L={}
for C in range(2,41):
    B=(np.eye(C,dtype=np.uint8)+cyc(C))%2 if C>2 else None
    if C==2:
        # u^2=1: 1+u+u^-1 = 1 (since u+u^-1=2u=0) -> M=[[1,1],[1,0]] over R_2 (2x2 blocks of 2x2)
        B=np.eye(2,dtype=np.uint8)
    L[C]=order(step(B),maxn=20000)
print('L',L)
print('Thm8: order of M prime vs L(2N)')
for N in range(2,21):
    B=path(N).copy()
    for j in range(1,N-1): B[j,j]=1
    o=order(step(B),maxn=20000)
    print(N,o,L.get(2*N),o==L.get(2*N))
print('P(N) chain orders')
P={}
for N in range(2,30):
    B=(path(N)+np.eye(N,dtype=np.uint8))%2
    P[N]=order(step(B),maxn=200000)
print(P)
import json; json.dump({'L':L,'P':P},open('/home/claude/qe_t3_audit4/work/orders.json','w'))
