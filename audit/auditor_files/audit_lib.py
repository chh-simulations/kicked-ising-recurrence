# Audit library: independent implementation (exact Pauli tableaux, F2 matrices, number theory, finite fields)
import math, random
from functools import reduce

# ---------- number theory ----------
def is_prime(n):
    if n < 2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n % p == 0: return n == p
    d = n-1; s = 0
    while d % 2 == 0: d//=2; s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1,n); y = random.randrange(0,n); m = 128; g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y*y+c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r-k)):
                    y = (y*y+c) % n; q = q*abs(x-y) % n
                g = math.gcd(q,n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys*ys+c) % n; g = math.gcd(abs(x-ys), n)
        if g != n: return g

def factor(n, out=None):
    if out is None: out = {}
    if n == 1: return out
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        while n % p == 0:
            out[p] = out.get(p,0)+1; n//=p
    if n == 1: return out
    if is_prime(n):
        out[n] = out.get(n,0)+1; return out
    d = rho(n)
    factor(d,out); factor(n//d,out)
    return out

def lcm(*a):
    return reduce(lambda x,y: x*y//math.gcd(x,y), a, 1)

def mult_order_mod(a, d):
    if d == 1: return 1
    k=1; x=a % d
    while x != 1: x = x*a % d; k+=1
    return k

# ---------- generic group order given a known multiple ----------
def element_order(power_fn, is_one, K, Kfac=None):
    """least n with g^n = 1, given that g^K = 1. power_fn(n) -> g^n."""
    if Kfac is None: Kfac = factor(K)
    assert is_one(power_fn(K)), "K is not a multiple of the order"
    n = K
    for p, e in Kfac.items():
        for _ in range(e):
            if n % p == 0 and is_one(power_fn(n//p)): n//=p
            else: break
    return n

def check_exact_order(power_fn, is_one, n):
    """True iff the order is exactly n."""
    if not is_one(power_fn(n)): return False
    for p in factor(n):
        if is_one(power_fn(n//p)): return False
    return True

# ---------- GF(2)[x] polynomials as ints ----------
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pmod(a,m):
    dm = m.bit_length()-1
    while a and a.bit_length()-1 >= dm:
        a ^= m << (a.bit_length()-1-dm)
    return a
def pmulmod(a,b,m): return pmod(pmul(a,b),m)
def ppowmod(a,n,m):
    r=1; a=pmod(a,m)
    while n:
        if n&1: r=pmulmod(r,a,m)
        a=pmulmod(a,a,m); n>>=1
    return r
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def pdivmod(a,b):
    q=0; db=b.bit_length()-1
    while a and a.bit_length()-1>=db:
        s=a.bit_length()-1-db; q^=1<<s; a^=b<<s
    return q,a
def irreducible(f):
    n=f.bit_length()-1
    if n<=0: return False
    # Rabin
    x=2
    for p in factor(n):
        h = x
        for _ in range(n//p): h=pmulmod(h,h,f)
        if pgcd(f, h^x) != 1: return False
    h=x
    for _ in range(n): h=pmulmod(h,h,f)
    return h==pmod(x,f)
def find_irreducible(n, seed=1):
    rng = random.Random(seed)
    while True:
        f = (1<<n) | rng.getrandbits(n) | 1
        if irreducible(f): return f

def factor_cyclotomic_2(m):
    """factorisation of 2^m-1 via 2^m-1 = prod_{k|m} Phi_k(2)"""
    out={}
    # compute Phi_k(2) numerically
    def Phi2(k):
        # Phi_k(2) = prod_{d|k} (2^d-1)^{mu(k/d)}
        num=1; den=1
        for d in range(1,k+1):
            if k%d==0:
                mu = mobius(k//d)
                if mu==1: num*= (2**d-1)
                elif mu==-1: den*=(2**d-1)
        assert num%den==0
        return num//den
    for k in range(1,m+1):
        if m%k==0:
            v=Phi2(k)
            for p,e in factor(v).items(): out[p]=out.get(p,0)+e
    return out
def mobius(n):
    r=1; p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    if n>1: r=-r
    return r

# ---------- GF(2^m) ----------
class GF:
    def __init__(self, m, seed=1):
        self.m=m; self.f=find_irreducible(m, seed); self.q=1<<m
        self.ordfac = factor_cyclotomic_2(m)
    def mul(self,a,b): return pmulmod(a,b,self.f)
    def pow(self,a,n): return ppowmod(a,n,self.f)
    def inv(self,a): return self.pow(a,self.q-2)
    def order(self,a):
        return element_order(lambda n: self.pow(a,n), lambda x: x==1, self.q-1, self.ordfac)
    def elem_of_order(self,d, seed=3):
        rng=random.Random(seed)
        assert (self.q-1)%d==0
        while True:
            a=rng.randrange(2,self.q)
            b=self.pow(a,(self.q-1)//d)
            if b and self.order(b)==d: return b
    def solve_quadratic(self, b, c):
        """roots of x^2+bx+c (b!=0 or general) by linear algebra over F2"""
        # map x -> x^2 + b x is F2-linear; solve = c
        m=self.m
        cols=[ self.mul(1<<i,1<<i) ^ self.mul(b,1<<i) for i in range(m)]
        # solve sum_i s_i cols[i] = c ; gaussian elimination
        rows=[]  # (vector value, combination bits)
        basis={}
        for i,v in enumerate(cols):
            comb=1<<i
            while v:
                h=v.bit_length()-1
                if h in basis:
                    bv,bc=basis[h]; v^=bv; comb^=bc
                else:
                    basis[h]=(v,comb); break
            # kernel vectors ignored
        v=c; comb=0
        while v:
            h=v.bit_length()-1
            if h not in basis: return []
            bv,bc=basis[h]; v^=bv; comb^=bc
        x0=comb
        # all roots: x0 + kernel; kernel of x^2+bx: x=0 or x=b (if b!=0)
        return [x0, x0^b] if b else [x0]

def o_of_d(d):
    """o(d) from the definition of Theorem A, computed in GF(2^m), m = 2*ord_d(2)."""
    k = mult_order_mod(2,d)
    m = 2*k
    F = GF(m, seed=d)
    eta0 = F.elem_of_order(d)
    orders=[]
    for i in range(1,d):
        if math.gcd(i,d)!=1: continue
        eta = F.pow(eta0,i)
        a = 1 ^ eta ^ F.inv(eta)
        roots = F.solve_quadratic(a, 1)
        assert roots, "quadratic does not split?"
        for lam in roots:
            assert F.mul(lam,lam) ^ F.mul(a,lam) ^ 1 == 0
            orders.append(F.order(lam))
    return lcm(*orders), orders

# ---------- Pauli strings: (x, z, r) ints; operator = i^r * prod X^x * prod Z^z ----------
def pmulP(p,q):
    x1,z1,r1=p; x2,z2,r2=q
    return (x1^x2, z1^z2, (r1+r2+2*((z1&x2).bit_count()))%4)
def anticomm(p,q):
    return ((p[0]&q[1]).bit_count() + (p[1]&q[0]).bit_count()) & 1
def X(j): return (1<<j,0,0)
def Z(j): return (0,1<<j,0)
def Y(j): return (1<<j,1<<j,1)
def herm_sign(p):
    """for a Hermitian Pauli i^r X^x Z^z: r must be = popcount(x&z) mod 2 (mod 2); return +1/-1 relative to canonical product of X,Y,Z letters"""
    x,z,r=p
    nY=(x&z).bit_count()
    # canonical: prod over sites of X, Y=iXZ, Z  => i^{nY} X^x Z^z
    d=(r-nY)%4
    assert d in (0,2), "not Hermitian"
    return 1 if d==0 else -1

class Tab:
    """Clifford U by images of X_0..X_{n-1}, Z_0..Z_{n-1}"""
    def __init__(self,n,rows=None):
        self.n=n
        self.rows = rows if rows is not None else [X(j) for j in range(n)]+[Z(j) for j in range(n)]
    def apply(self,p):
        x,z,r=p; n=self.n
        acc=(0,0,r)
        j=0
        while x:
            if x&1: acc=pmulP(acc,self.rows[j])
            x>>=1; j+=1
        j=0
        while z:
            if z&1: acc=pmulP(acc,self.rows[n+j])
            z>>=1; j+=1
        return acc
    def compose(self,other):  # self ∘ other : U_self U_other
        return Tab(self.n,[self.apply(g) for g in other.rows])
    def is_identity(self):
        n=self.n
        return all(self.rows[j]==X(j) for j in range(n)) and all(self.rows[n+j]==Z(j) for j in range(n))
    def is_identity_mod_sign(self):
        n=self.n
        return all(self.rows[j][:2]==X(j)[:2] for j in range(n)) and all(self.rows[n+j][:2]==Z(j)[:2] for j in range(n))
    def gate(self,P,m):
        """left-multiply U by exp(-i m pi/4 P) for Hermitian Pauli P"""
        m%=8
        newrows=[]
        for q in self.rows:
            if not anticomm(P,q) or m%4==0:
                newrows.append(q); continue
            # (cos 2θ - i sin 2θ P) Q, 2θ = m pi/2
            if m%4==2:
                newrows.append((q[0],q[1],(q[2]+2)%4))
            elif m%4==1:  # -i P Q
                t=pmulP(P,q); newrows.append((t[0],t[1],(t[2]+3)%4))
            else:  # m%4==3: +i P Q
                t=pmulP(P,q); newrows.append((t[0],t[1],(t[2]+1)%4))
        self.rows=newrows
        return self
    def power(self,k):
        result=Tab(self.n); base=self
        while k:
            if k&1: result=result.compose(base)
            base=base.compose(base); k>>=1
        return result
    def f2cols(self):
        return [(r[0],r[1]) for r in self.rows]

def tab_from_terms(n, ising_terms, kick_m):
    """U = (prod_j exp(-i kick_m pi/4 Y_j)) * exp(-i sum_T m_T pi/4 Z_T); ising_terms: list of (bitmask, m)"""
    T=Tab(n)
    for mask,m in ising_terms:
        T.gate((0,mask,0),m)
    for j in range(n):
        T.gate(Y(j),kick_m)
    return T

def chain_terms(N, mJ=1, mg=1, mb1=1, mbN=1, site_m=None):
    terms=[]
    for j in range(N-1): terms.append(((1<<j)|(1<<(j+1)), mJ))
    for j in range(N):
        m = mg if site_m is None else site_m[j]
        terms.append((1<<j, m))
    terms.append((1<<0, mb1)); terms.append((1<<(N-1), mbN))
    return terms

def ring_terms(C, mJ=1, mg=1, site_m=None):
    terms=[]
    for j in range(C): terms.append(((1<<j)|(1<<((j+1)%C)), mJ))
    for j in range(C):
        m = mg if site_m is None else site_m[j]
        if m%8: terms.append((1<<j, m))
    return terms

# ---------- F2 matrices as lists of column ints over 2n bits: vector (x|z) packed x in low n bits, z in high n bits ----------
def tab_to_f2(T):
    n=T.n
    return [ r[0] | (r[1]<<n) for r in T.rows ]
def f2_apply(cols,v):
    r=0; j=0
    while v:
        if v&1: r^=cols[j]
        v>>=1; j+=1
    return r
def f2_mul(A,B): return [f2_apply(A,c) for c in B]
def f2_id(n2): return [1<<j for j in range(n2)]
def f2_pow(A,k):
    R=f2_id(len(A)); B=A
    while k:
        if k&1: R=f2_mul(R,B)
        B=f2_mul(B,B); k>>=1
    return R
def f2_from_blocks(N, Bcols):
    """M = [[B,1],[1,0]] ; Bcols: list of N ints (columns of B)"""
    cols=[]
    for j in range(N): cols.append(Bcols[j] | (1<<(N+j)))   # image of (e_j|0) = (B e_j | e_j)
    for j in range(N): cols.append(1<<j)                    # image of (0|e_j) = (e_j|0)
    return cols
def path_adj(N):
    return [ ((1<<(j-1)) if j>0 else 0) | ((1<<(j+1)) if j<N-1 else 0) for j in range(N)]
def ring_adj(C):
    return [ (1<<((j-1)%C)) | (1<<((j+1)%C)) for j in range(C)]
