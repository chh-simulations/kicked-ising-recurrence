import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from f2 import *
import json
def wper(B,maxn=100000):
    n=B.shape[0]; I=np.eye(n,dtype=np.int64); Bi=B.astype(np.int64)
    a,b=np.zeros((n,n),np.int64),I.copy()  # pi_0=0, pi_1=1
    for k in range(1,maxn):
        if not b.any(): return k
        a,b=b,(Bi@b+a)%2
    return None
def per(B,maxn=100000):
    # least n with pi_i = pi_{i+n} for all i, i.e. (pi_n, pi_{n+1}) = (0,1)
    n=B.shape[0]; I=np.eye(n,dtype=np.int64); Bi=B.astype(np.int64)
    a,b=np.zeros((n,n),np.int64),I.copy()
    for k in range(1,maxn):
        a,b=b,(Bi@b+a)%2
        if not a.any() and (b==I).all(): return k
o=json.load(open('/home/claude/qe_t3_audit4/work/orders.json'))
print('path: N, wper, per, Trec(from table P), 2*wper')
for N in range(2,30):
    B=(path(N)+np.eye(N,dtype=np.uint8))%2
    W=wper(B); Pp=per(B); P=o['P'][str(N)]
    T=2*P if (N+1)%3==0 else P
    print(N,W,Pp,P,T,T==2*W)
print('cycle: m, wper, per')
for m in range(3,33):
    B=(cyc(m)+np.eye(m,dtype=np.uint8))%2
    print(m,wper(B),per(B))
