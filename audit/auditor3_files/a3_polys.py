# polynomials over F2 as ints
def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1;b>>=1
    return r
def mod(a,m):
    dm=m.bit_length()
    while a and a.bit_length()>=dm: a^=m<<(a.bit_length()-dm)
    return a
def divexact(a,m):
    q=0;dm=m.bit_length()
    while a and a.bit_length()>=dm:
        s=a.bit_length()-dm;q|=1<<s;a^=m<<s
    assert a==0;return q
def pw(a,n):
    r=1
    for _ in range(n):r=mul(r,a)
    return r
def s(p):return '+'.join(f"l^{i}" for i in range(p.bit_length()-1,-1,-1) if p>>i&1)
pi=[0,1]
for n in range(1,200): pi.append(mul(0b10,pi[n])^pi[n-1])
def sqrt_poly(p):  # p is a square in F2[x]
    r=0;i=0
    while p:
        if p&1:r|=1<<i
        assert not (p&2);p>>=2;i+=1
    return r
def G(q):
    th=sqrt_poly(pi[q]);deg=(q-1)//2
    # G(l)= l^deg * th(l+1+l^-1) = sum_i th_i (l^2+l+1)^i l^(deg-i)
    r=0
    for i in range(th.bit_length()):
        if th>>i&1: r^=mul(pw(0b111,i),1<<(deg-i))
    return th,r
for q in [5,7]:
    th,g=G(q); print("q",q,"theta",s(th).replace('l','x'),"G",s(g))
    ordl=next(n for n in range(1,10000) if mod((1<<n)^1,g)==0)
    print("  order of l mod G (lcm of root orders, G squarefree):",ordl, " irreducible-check: gcd structure via x^(2^k)");
print("(l^9+1)/(l^3+1) =",s(divexact((1<<9)|1,(1<<3)|1)))
# Theorem 7(a): order of l mod Phi^2, Phi=(l^{N+1}+1)/(l+1)
bad=[]
for N in range(2,60):
    Phi=divexact((1<<(N+1))|1,0b11);P2=mul(Phi,Phi)
    o1=next(n for n in range(1,10*N) if mod((1<<n)^1,Phi)==0)
    o2=next(n for n in range(1,10*N) if mod((1<<n)^1,P2)==0)
    if o1!=N+1 or o2!=2*(N+1): bad.append((N,o1,o2))
print("Thm7a orders mod Phi, Phi^2 for N=2..59 deviations:",bad)
