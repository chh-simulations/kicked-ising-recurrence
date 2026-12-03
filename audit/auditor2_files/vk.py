import numpy as np
from scipy.linalg import expm
from lib import *
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
G=expm(1j*np.pi/(3*np.sqrt(3))*(-X+Y-Z))
def ident(M):
    for (P,base) in ((X,(1,0,0)),(Y,(1,1,1)),(Z,(0,1,0))):
        for s in (0,2):
            sg=1 if s==0 else -1
            if np.allclose(M,sg*P,atol=1e-9): return (base[0],base[1],(base[2]+s)%4)
    raise ValueError
GX=ident(G@X@G.conj().T); GZ=ident(G@Z@G.conj().T)
def vk_tab(C):
    E=gate_layer(C,[((0,(1<<j)|(1<<((j+1)%C)),0),-1) for j in range(C)])  # exp(+i pi/4 ZZ)
    def sh(p,j): return (p[0]<<j,p[1]<<j,p[2])
    Gt=Tab(C,[sh(GX,j) for j in range(C)],[sh(GZ,j) for j in range(C)])
    return Gt.after(E)
