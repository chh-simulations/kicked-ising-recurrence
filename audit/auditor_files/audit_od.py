# o(d) from its definition (roots in GF(2^m)), and Remark 1
import sys, time
sys.path.insert(0,'/home/claude/qe_t3_audit')
from audit_lib import *
out=[]
def rec(s): print(s,flush=True); out.append(s)
res={}
for d in range(5,130,2):
    t=time.time()
    try:
        o,ords=o_of_d(d)
    except Exception as e:
        rec(f"d={d} failed {e}"); continue
    k=1
    while pow(2,k,d) not in (1,d-1): k+=1
    rem = ((2**(2*k)-1) % o == 0)
    res[d]=o
    rec(f"d={d} o(d)={o} k={k} o|2^(2k)-1:{rem}  distinct root orders={sorted(set(ords))} ({time.time()-t:.1f}s)")
open('/home/claude/qe_t3_audit/audit_od_out.txt','w').write("\n".join(out)+"\n")
import json; json.dump(res,open('/home/claude/qe_t3_audit/audit_od.json','w'))
