from dense_ref import *
from vk import vk_tab, GX, GZ
print("single-site VK gate: X->",GX," Z->",GZ)
ok=0;bad=0
for N in range(2,7):
    for (J,g,h,b1,bN) in [(1,1,1,1,1),(1,0,1,1,1),(1,2,1,1,1),(1,3,1,1,1),(1,0,1,0,0)]:
        T=chain_tab(N,J,g,h,b1,bN); U=chain_dense(N,J,g,h,b1,bN)
        r=tab_vs_dense(T,U); ok+=r; bad+= not r
    for s in range(N):
        gs=[1]*N; gs[s]=-1
        T=chain_tab(N,gsites=gs); U=chain_dense(N,1,1,1,1,1,gs); r=tab_vs_dense(T,U); ok+=r; bad+=not r
    T=chain_tab(N,b1=-1); U=chain_dense(N,1,1,1,-1,1); r=tab_vs_dense(T,U); ok+=r; bad+=not r
for C in range(3,7):
    for g in (1,0):
        T=ring_tab(C,g=g); U=ring_dense(C,1,g,1); r=tab_vs_dense(T,U); ok+=r; bad+=not r
    gs=[1]*C; gs[0]=-1
    T=ring_tab(C,gsites=gs); U=ring_dense(C,1,1,1,gs); r=tab_vs_dense(T,U); ok+=r; bad+=not r
    T=vk_tab(C); U=vk_dense(C); r=tab_vs_dense(T,U); ok+=r; bad+=not r
print("tableau == dense conjugation (signs incl.):",ok,"ok,",bad,"bad")
# dense periods
print("chain dense periods N=2..8:",[dense_period(chain_dense(N,1,1,1,1,1)) for N in range(2,9)])
print("ring dense periods C=3..8:",[dense_period(ring_dense(C,1,1,1)) for C in range(3,9)])
print("VK dense periods C=3..8:",[dense_period(vk_dense(C)) for C in range(3,9)])
print("chain g=0 dense N=2..7:",[dense_period(chain_dense(N,1,0,1,1,1)) for N in range(2,8)])
print("chain g=pi/2 dense N=2..7:",[dense_period(chain_dense(N,1,2,1,1,1)) for N in range(2,8)])
print("chain nofield dense N=2..7:",[dense_period(chain_dense(N,1,0,1,0,0)) for N in range(2,8)])
print("ring nofield dense C=3..8:",[dense_period(ring_dense(C,1,0,1)) for C in range(3,9)])
U=chain_dense(4,1,1,1,1,1); V=np.linalg.matrix_power(U,10); print("N=4: U^10 = i*1 ?", np.allclose(V,1j*np.eye(16)))
cp=np.poly(U); print("N=4 char poly coeffs (rounded):",np.round(cp,6))
