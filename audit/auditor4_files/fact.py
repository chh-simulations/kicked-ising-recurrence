import random, math, time
def is_prime(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        if a%n==0: continue
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def brent(n,deadline):
    if n%2==0: return 2
    while time.time()<deadline:
        y,c,m=random.randrange(1,n),random.randrange(1,n),128
        g=r=q=1
        while g==1:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n; q=q*abs(x-y)%n
                g=math.gcd(q,n); k+=m
            r*=2
            if time.time()>deadline: return None
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n; g=math.gcd(abs(x-ys),n)
        if g!=n: return g
    return None
def factor(n,tl=20):
    deadline=time.time()+tl; out={}
    for p in range(2,100000):
        while n%p==0: out[p]=out.get(p,0)+1; n//=p
        if p*p>n: break
    stack=[n] if n>1 else []
    while stack:
        m=stack.pop()
        if m==1: continue
        if is_prime(m): out[m]=out.get(m,0)+1; continue
        f=brent(m,deadline)
        if f is None: raise TimeoutError(m)
        stack+=[f,m//f]
    return out
