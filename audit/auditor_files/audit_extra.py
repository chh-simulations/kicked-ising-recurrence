# Extra edge cases: N=1 (outside range), Theorem E at every site, ring without field matrix, C=2 algebra
import sys
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
from audit_dense import *
out=[]
def rec(s): print(s,flush=True); out.append(s)
# N = 1: matrix [[1+A,1],[1,0]] with A = 0
M1=f2_from_blocks(1,[1])
o=element_order(lambda k: f2_pow(M1,k), lambda A: A==f2_id(2), 6)
rec(f"N=1 (outside the stated range): order of [[1,1],[1,0]] = {o}; P/(N+1) = {o}/2 (the family q=1 has ratio 3 for v>=2)")
# Theorem E every site, C=3..14 exact
L={3:6,4:6,5:15,6:12,7:9,8:12,9:42,10:30,11:93,12:24,13:63,14:18}
bad=[]
for C in range(3,15):
    for s in range(C):
        sm=[1]*C; sm[s]=-1
        U=tab_from_terms(C,ring_terms(C,site_m=sm),1)
        want=2*L[C] if C%3==0 else L[C]
        if not check_exact_order(lambda k: U.power(k), lambda T: T.is_identity(), want): bad.append((C,s))
rec(f"Theorem E, every site s, C=3..14 (L(C) from audit_ring_out): failures {bad}")
# ring without field: matrix equals [[u+u^-1,1],[1,0]]
bad=[C for C in range(3,61) if tab_to_f2(tab_from_terms(C,ring_terms(C,mg=0),1))!=f2_from_blocks(C,ring_adj(C))]
rec(f"ring without field: matrix == [[u+1/u,1],[1,0]], C=3..60: failures {bad}")
# Theorem G(d) dense also for odd C=3,5,7,9: U^(2C) ∝ prod Y
for C in (3,5,7):
    U=ring(C,g=0); V=np.linalg.matrix_power(U,2*C)
    Pi=np.array([[1.]],complex)
    for k in range(C): Pi=np.kron(Pi,Ym)
    rec(f"  C={C}: dense U^(2C) ∝ Y...Y: {is_scalar(V@Pi.conj().T)}")
open('/home/claude/qe_t3_audit/audit_extra_out.txt','w').write("\n".join(out)+"\n")
