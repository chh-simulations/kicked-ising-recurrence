# Order of M_C = [[1+u+u^-1,1],[1,0]] over F2[u]/(u^C-1), computed directly by matrix powers,
# from the multiple E = 2^(w+3) * (2^(2m)-1), m = ord_c(2), reduced prime by prime.
import math, random, sys, time
def pmul(a,b,C,mask):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>C: a=(a&mask)|(a>>C)  # fold u^C = 1
    return r
def mmul(X,Y,C,mask):
    (a,b),(c,d)=X; (e,f),(g,h)=Y
    m=lambda p,q: pmul(p,q,C,mask)
    return ((m(a,e)^m(b,g), m(a,f)^m(b,h)),(m(c,e)^m(d,g), m(c,f)^m(d,h)))
def mpow(M,n,C,mask):
    R=((1,0),(0,1))
    while n:
        if n&1: R=mmul(R,M,C,mask)
        M=mmul(M,M,C,mask); n>>=1
    return R
def is_prime(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53]:
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n,limit=200000):
    if n%2==0: return 2
    for c in range(1,20):
        y=random.randrange(1,n);m=128;g=r=q=1;x=y;it=0
        while g==1 and it<limit:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n;q=q*abs(x-y)%n
                g=math.gcd(q,n);k+=m
            r*=2;it+=r
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
        if 1<g<n: return g
    return None
def factor(n,out,unf):
    if n==1: return
    if is_prime(n): out[n]=out.get(n,0)+1; return
    for p in range(2,20000):
        if n%p==0:
            while n%p==0: out[p]=out.get(p,0)+1; n//=p
            return factor(n,out,unf)
    d=rho(n)
    if d is None: unf.append(n); return
    factor(d,out,unf); factor(n//d,out,unf)
def mobius(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def cyclo2(j):
    num=1;den=1
    for d in range(1,j+1):
        if j%d==0:
            mu=mobius(j//d)
            if mu==1: num*=2**d-1
            elif mu==-1: den*=2**d-1
    return num//den
def ordmod(a,c):
    if c==1: return 1
    k=1;x=a%c
    while x!=1: x=x*a%c;k+=1
    return k
fcache={}
def factor_2m(n2):
    # factor 2^n2-1 through cyclotomic values
    out={};unf=[]
    for j in range(1,n2+1):
        if n2%j==0:
            v=cyclo2(j)
            if v not in fcache:
                o={};u=[];factor(v,o,u);fcache[v]=(o,u)
            o,u=fcache[v]
            for p,e in o.items(): out[p]=out.get(p,0)+e
            unf+=u
    return out,unf
def order(C):
    w=0;c=C
    while c%2==0: c//=2;w+=1
    mask=(1<<C)-1
    T=1|(1<<1)|(1<<(C-1))
    M=((T,1),(1,0)); I=((1,0),(0,1))
    m=ordmod(2,c)
    fac,unf=factor_2m(2*m)
    fac[2]=fac.get(2,0)+w+3
    E=1
    for p,e in fac.items(): E*=p**e
    for u in unf: E*=u
    assert mpow(M,E,C,mask)==I, C
    n=E
    for u in unf:
        if mpow(M,n//u,C,mask)==I: n//=u
        else: print("UNFACTORED composite kept",C,u)
    for p in fac:
        while n%p==0 and mpow(M,n//p,C,mask)==I: n//=p
    return n
if __name__=="__main__":
    t=time.time(); L={}
    for C in range(2,131):
        L[C]=order(C)
    print("L:",{C:L[C] for C in range(2,50)})
    big=[C for C in range(3,131) if L[C]>12*C]
    print("count >12C in 3..130:",len(big),"of",len(range(3,131)),"first",big[0],L[big[0]])
    mx=max(range(3,131),key=lambda C:L[C]); print("max",mx,L[mx], "second", sorted(L[C] for C in range(3,131))[-2])
    print("3C/2 at powers of 2:",[(C,L[C],3*C//2) for C in [4,8,16,32,64,128]])
    import json; json.dump(L,open("a2_L.json","w"))
    print("time",time.time()-t)
