# ring U_C and VK circuit: order of M_C (exact), signs, Theorem F
import sys, time
from formulas import *
from vk import vk_tab
a,b=int(sys.argv[1]),int(sys.argv[2])
bad=0; above=[]
for C in range(a,b+1):
    t0=time.time()
    mask=(1<<C)-1; s=1|2|(1<<(C-1))
    MC=((s,1),(1,0)); L=L_formula(C); I=((1,0),(0,1))
    ps=primes_of(L)
    okL = m2pow(MC,L,C)==I and all(m2pow(MC,L//p,C)!=I for p in ps)
    # Theorem F: no M_C^(L/p) is a scalar shift u^r
    def is_shift(A): return A[0][1]==0 and A[1][0]==0 and A[0][0]==A[1][1] and pc(A[0][0])==1
    okF = all(not is_shift(m2pow(MC,L//p,C)) for p in ps)
    # matrix of U_C from tableau equals M_C (column j of x-part etc.)
    T=ring_tab(C); TL=T.power(L)
    okD = TL.is_identity()
    V=vk_tab(C); VL=V.power(L)
    okV = VL.is_identity() and all(not V.power(L//p).is_pauli_conj() or not V.power(L//p).is_identity() for p in ps)
    # minimality for VK: V^(L/p) not identity tableau
    okVmin = all(not V.power(L//p).is_identity() for p in ps)
    # direct: does M_C^n = 1 for some n <= 12C ?  (first n with M^n=1 among n<=12C)
    A=I; first=None
    for n in range(1,12*C+1):
        A=m2mul(A,MC,C)
        if A==I: first=n; break
    gt12 = first is None
    if gt12: above.append(C)
    # Theorem E: one reversed field
    gs=[1]*C; gs[0]=-1; Tp=ring_tab(C,gsites=gs); TpL=Tp.power(L)
    trE = L if TpL.is_identity() else (2*L if Tp.power(2*L).is_identity() else None)
    okE = trE==(2*L if C%3==0 else L)
    ok=okL and okF and okD and okV and okVmin and okE and (gt12 == (L>12*C))
    bad+= not ok
    print(f"C={C} L={L} orderOK={okL} F={okF} ringD={okD} VK={okV and okVmin} E:{trE} >12C:{gt12} {'OK' if ok else 'FAIL'} t={time.time()-t0:.1f}",flush=True)
print("FAILS",bad)
print("sizes with L>12C:",len(above),above)
