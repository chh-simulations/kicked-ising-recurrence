"""gamma(N) for the chain of the manuscript, N up to nmax, wherever T_rec <= tmax (Gauss sum method)."""
import sys, time
from s02_phase import gamma_chain
from s03_orders import P_chain
nmax = int(sys.argv[1]); tmax = int(sys.argv[2])
for N in range(2, nmax + 1):
    P = P_chain(N)
    T = 2 * P if (N + 1) % 3 == 0 else P
    if T > tmax:
        print(f"N={N} T={T} skipped", flush=True); continue
    t0 = time.time()
    g = gamma_chain(N, T)
    # also the phase of U^P (P = order of the matrix) when U^P is not scalar is not defined; only gamma here
    print(f"N={N} Nmod8={N%8} T={T} Tmod8={T%8} W=T/2={T//2} Wmod8={(T//2)%8} gamma=omega^{g}  [{time.time()-t0:.1f}s]", flush=True)
