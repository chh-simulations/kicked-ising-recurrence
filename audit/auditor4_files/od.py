# o(d) computed in GF(2^n) independently; arithmetic with int-polys
import sys; sys.path.insert(0,'/home/claude/qe_t3_audit4/work')
from fact import factor
import random, json
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pmod(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm:
        a^=m<<(a.bit_length()-1-dm)
    return a
def mulmod(a,b,m): return pmod(pmul(a,b),m)
def powmod(a,e,m):
    r=1;a=pmod(a,m)
    while e:
        if e&1: r=mulmod(r,a,m)
        a=mulmod(a,a,m); e>>=1
    return r
def is_irred(f):
    n=f.bit_length()-1
    # Rabin test
    from fact import factor as F
    x=2
    if powmod(x,2**n,f)!=pmod(x,f): return False
    for p in F(n):
        h=powmod(x,2**(n//p),f)^x
        # gcd
        a,b=f,pmod(h,f)
        while b:
            a,b=b,pmod(a,b) if True else 0
            # polynomial gcd
        if a.bit_length()>1: return False
    return True
def rand_irred(n):
    while True:
        f=(1<<n)|random.getrandbits(n)|1
        if is_irred(f): return f
orders_cache={}
def mult_order(a,f,n,fac):
    o=2**n-1
    for p,e in fac.items():
        for _ in range(e):
            if powmod(a,o//p,f)==1: o//=p
            else: break
    return o
def o_of(d):
    k=1
    while pow(2,k,d)!=1: k+=1
    n=2*k
    f=rand_irred(n)
    fac=factor(2**n-1,tl=60)
    # find element of order d: g^((2^n-1)/d) for generator-ish; find any eta with order exactly d
    while True:
        g=random.getrandbits(n)
        eta=powmod(g,(2**n-1)//d,f)
        if all(powmod(eta,d//p,f)!=1 for p in factor(d)): break
    # roots of lam^2 + b lam + 1, b=1+eta+eta^-1 ; for each eta^j, j prime to d
    import math
    res=1
    # find roots by brute: solve via trace? use: roots lam satisfy lam^2+b lam+1=0; enumerate via random splitting is complex;
    # instead: order of lam = order of the companion root; compute all elements: use equal degree splitting in GF(2^n)[y]
    for j in range(1,d):
        if math.gcd(j,d)!=1: continue
        e=powmod(eta,j,f); einv=powmod(e,2**n-2,f)
        b=1^e^einv
        lam=find_root(b,f,n)
        o=mult_order(lam,f,n,fac)
        res=res*o//math.gcd(res,o)
    return res
def find_root(b,f,n):
    # solve lam^2+b lam+1=0 in GF(2^n): substitute lam=b*t: t^2+t = 1/b^2 ; solve with half-trace when n odd, else general: use linear algebra over F2
    # linear map t -> t^2+t ; solve via Gaussian elimination
    c=powmod(mulmod(b,b,f),2**n-2,f)
    cols=[mulmod(1<<i,1<<i,f)^(1<<i) for i in range(n)]
    # solve sum x_i cols[i] = c
    rows=[]  # gaussian elimination on augmented
    piv={}
    basis=[]  # (vec, combo)
    for i,v in enumerate(cols):
        comb=1<<i
        for (pv,pc,pb) in basis:
            if v>>pb&1: v^=pv; comb^=pc
        if v:
            pb=v.bit_length()-1; basis.append((v,comb,pb))
    v=c;comb=0
    for (pv,pc,pb) in basis:
        if v>>pb&1: v^=pv; comb^=pc
    assert v==0, 'no root'
    t=comb
    return mulmod(b,t,f)
if __name__=='__main__':
    out={}
    for d in range(5,130,2):
        if d%3==0 and False: pass
        try:
            out[d]=o_of(d)
        except TimeoutError as e:
            out[d]=None
        print(d,out[d],flush=True)
    json.dump(out,open('/home/claude/qe_t3_audit4/work/od.json','w'))
