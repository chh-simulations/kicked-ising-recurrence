import json, math
od={int(k):v for k,v in json.load(open('/home/claude/qe_t3_audit4/work/od.json')).items()}
def lcm(*a):
    r=1
    for x in a: r=r*x//math.gcd(r,x)
    return r
def P(N):
    m=N+1; v=0
    while m%2==0: m//=2; v+=1
    q=m
    e = v+2 if q%3==0 else (v+1 if q>1 else v)
    s=[3] if v>=1 else []
    s+=[od[d] for d in range(5,q+1,2) if q%d==0]
    return 2**e*lcm(*s)
def L(C):
    c=C; w=0
    while c%2==0: c//=2; w+=1
    s=[3*2**max(w-1,0)]
    if c%3==0: s.append(2**(w+1))
    s+=[2**w*od[d] for d in range(5,c+1,2) if c%d==0]
    return lcm(*s)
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
cnt={'1':0,'i':0,'-i':0}; first=None
for N in range(2,129):
    T=2*P(N) if (N+1)%3==0 else P(N)
    if T%4==0: g='1'
    else:
        val=jac(3,N+1)*(-1j)**(T//2)
        g='i' if abs(val-1j)<1e-9 else '-i'
        if g=='-i' and first is None: first=N
    cnt[g]+=1
print(cnt,first)
print('T(63),T(127),T(100)',P(63),2*P(127) if 128%3==0 else P(127),P(100))
ex=[C for C in range(3,131) if L(C)>12*C]
print('L>12C count',len(ex),'first',ex[0],L(ex[0]),'max',max((L(C),C) for C in range(3,131)))
print('check vs brute', all(L(C)==b for C,b in json.load(open('/home/claude/qe_t3_audit4/work/orders.json'))['L'].items() for C in [int(C)] if C>=3))
print('L(47),L(49),T(39),T(40)',L(47),L(49),P(39),P(40))
li=[];lm=[]
for N in range(2,129):
    T=2*P(N) if (N+1)%3==0 else P(N)
    if T%4: 
        val=jac(3,N+1)*(-1j)**((T//2)%4)
        (li if abs(val-1j)<1e-9 else lm).append((N,T%8,jac(3,N+1)))
print('i',li); print('-i',lm)
