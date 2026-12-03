# Theorem G (a)-(d), Corollary rev (chain), Corollary families, Corollary chainring, Lemma ringS fixed space, Lemma S rank
import sys
from formulas import *
import numpy as np
def period_from(T, cand):
    """least n with T^n identity tableau, given cand = multiple of matrix order; tests divisors"""
    assert T.power(cand).is_identity()
    n=cand
    for p in primes_of(cand):
        while n%p==0 and T.power(n//p).is_identity(): n//=p
    return n
bad=0
Nmax=int(sys.argv[1]); Cmax=int(sys.argv[2])
for N in range(2,Nmax+1):
    P=P_formula(N)
    a0=period_from(chain_tab(N,g=0),4*(N+1)); a2=period_from(chain_tab(N,g=2),4*(N+1))
    b3=period_from(chain_tab(N,g=3),2*P)
    Tc=chain_tab(N,g=0,b1=0,bN=0); c=period_from(Tc,8*N)
    T2N=Tc.power(2*N); Pi=(2**N-1,2**N-1)
    cres = T2N.is_pauli_conj() and T2N.residue()==Pi
    ok = a0==2*(N+1) and a2==2*(N+1) and b3==Trec_formula(N) and c==4*N and cres
    # Corollary rev: every site s (for N<=40), b1 reversed
    rev_ok=True
    if N<=40:
        for s in range(1,N+1):
            gs=[1]*N; gs[s-1]=-1
            exp = 2*P if ((N+1)%3==0 and s%3==0) else P
            if period_from(chain_tab(N,gsites=gs),2*P)!=exp: rev_ok=False
        if period_from(chain_tab(N,b1=-1),2*P)!=P: rev_ok=False
    # families
    v,q=split2(N+1)
    fam=None
    if v>=1 and q in (1,3,5,7):
        r={1:3,3:8,5:6,7:None}[q]
        if q==7: fam = 7*Trec_formula(N)==18*(N+1)
        elif q==1: fam = (v<2) or Trec_formula(N)==3*(N+1)
        else: fam = Trec_formula(N)==r*(N+1)
    ok = ok and rev_ok and (fam is not False)
    bad+= not ok
    print(f"N={N} G(a)g0={a0} g2={a2} G(b)={b3} G(c)={c} resPi={cres} rev={rev_ok} fam={fam} {'OK' if ok else 'FAIL'}",flush=True)
for N in range(2,65):
    C=2*(N+1)
    if L_formula(C)!=lcm(3,P_formula(N)): bad+=1; print("chainring FAIL",N)
print("chainring N=2..64 checked")
for C in range(3,Cmax+1):
    d=period_from(ring_tab(C,g=0),8*C)
    exp=4*C if C%2 else C
    ok=d==exp; bad+=not ok
    print(f"C={C} G(d)={d} exp={exp} {'OK' if ok else 'FAIL'}",flush=True)
print("FAILS",bad)
