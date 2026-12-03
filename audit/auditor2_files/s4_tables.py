import re
from formulas import *
src=open('../input/T3_paper.tex').read()
lines=src.split('\n')
def parse(a,b):
    out={}
    for ln in lines[a-1:b]:
        cells=[c.strip() for c in ln.replace('\\\\','').split('&')]
        if len(cells)==8 and cells[0].isdigit():
            for i in range(0,8,2):
                n=int(cells[i]); val=cells[i+1]
                dag='dagger' in val; v=int(re.sub(r'[^0-9]','',val.replace('^{\\dagger}','')))
                out[n]=(v,dag)
    return out
ch=parse(217,226); rg=parse(239,250)
print("entries",len(ch),len(rg))
bad=0
for N,(v,dag) in sorted(ch.items()):
    T=chain_tab(N); M=tab_matrix(T); P=P_formula(N)
    import numpy as np
    I=np.eye(2*N,dtype=np.int64)
    assert np.array_equal(matpow2(M,P),I) and all(not np.array_equal(matpow2(M,P//p),I) for p in primes_of(P))
    TP=T.power(P); tr=P if TP.is_identity() else 2*P
    good = (tr==v) and (dag==((N+1)%3==0))
    if not good: bad+=1; print("chain mismatch",N,v,dag,tr)
for C,(v,dag) in sorted(rg.items()):
    s=(1|2|(1<<(C-1))) if C>2 else 1  # C=2: u+u^-1 = 0 -> 1+u+u^-1 = 1
    MC=((s,1),(1,0)); I=((1,0),(0,1)); L=L_formula(C)
    assert m2pow(MC,L,C)==I and all(m2pow(MC,L//p,C)!=I for p in primes_of(L))
    if L!=v: bad+=1; print("ring mismatch",C,v,L)
print("table mismatches:",bad)
