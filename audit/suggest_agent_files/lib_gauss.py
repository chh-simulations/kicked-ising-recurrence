"""
Exact evaluation of Z4-valued Gauss sums

      G = sum_{u in F2^n} i^{ sum_a d_a u_a + 2 sum_{a<b} B_ab u_a u_b }

by elimination of variables.  The result is 0 or 2^{e2/2} * omega^{ew}, omega = exp(i pi/4).

Used for the global phase:  <0| V^T |0> for V = (HS)^{(x)N} * prod_bonds CZ  is
2^{-N T/2} times the Gauss sum of the form  1 + A(grid N x (T-1)).

Rows are Python ints holding the alive neighbours, stored relative to a moving base so that the
ints stay short when the form is banded (layered in time).
"""


class GaussZ4:
    def __init__(self):
        self.d = {}      # variable -> diagonal in Z4
        self.row = {}    # variable -> int mask (bit g-base) of neighbours
        self.base = 0
        self.e2 = 0      # power of sqrt2
        self.ew = 0      # power of omega (mod 8)
        self.zero = False

    # -- construction -----------------------------------------------------
    def add_var(self, g, d):
        self.d[g] = d & 3
        self.row[g] = 0

    def add_edge(self, a, b):
        assert a != b
        self.row[a] ^= 1 << (b - self.base)
        self.row[b] ^= 1 << (a - self.base)

    def advance_base(self, newbase):
        s = newbase - self.base
        if s <= 0:
            return
        for g in self.row:
            assert self.row[g] & ((1 << s) - 1) == 0, "live coupling below the new base"
            self.row[g] >>= s
        self.base = newbase

    # -- elimination ------------------------------------------------------
    def _bits(self, m):
        out = []
        b = self.base
        while m:
            low = m & (-m)
            out.append(b + low.bit_length() - 1)
            m ^= low
        return out

    def neighbours(self, a):
        return self._bits(self.row[a])

    def _remove(self, a):
        """remove variable a from the structure (its couplings must already be accounted for)"""
        bit = 1 << (a - self.base)
        for j in self._bits(self.row[a]):
            self.row[j] &= ~bit
        del self.row[a]
        del self.d[a]

    def eliminate(self, a, choose=None):
        """sum over variable a.  Returns the partner variable that was substituted (or None)."""
        if self.zero:
            self._remove(a)
            return None
        da = self.d[a]
        S = self.neighbours(a)
        maskS = self.row[a]
        if da & 1:
            self.e2 += 1
            if da == 1:
                self.ew = (self.ew + 1) & 7
                delta = -1
            else:
                self.ew = (self.ew - 1) & 7
                delta = +1
            self._remove(a)
            for j in S:
                self.d[j] = (self.d[j] + delta) & 3
                self.row[j] ^= maskS & ~(1 << (j - self.base))
            return None
        # even diagonal
        c = da >> 1
        if not S:
            if c == 0:
                self.e2 += 2
            else:
                self.zero = True
            self._remove(a)
            return None
        b = choose(S) if choose else S[0]
        self.e2 += 2
        self._remove(a)
        db = self.d[b]
        bitb = 1 << (b - self.base)
        maskSp = maskS & ~bitb                 # S' = S \ {b}
        Sp = self._bits(maskSp)
        maskNb = self.row[b]                   # N_b (a already removed), does not contain b
        Nb = self._bits(maskNb)
        # constant
        self.ew = (self.ew + 2 * db * c) & 7
        # i^{d_b (-1)^c l'} with l' = parity over S'
        coef = db if c == 0 else (-db) & 3
        if coef:
            for j in Sp:
                self.d[j] = (self.d[j] + coef) & 3
            if db & 1:
                for j in Sp:
                    self.row[j] ^= maskSp & ~(1 << (j - self.base))
        # (-1)^{c m},  m = parity over N_b
        if c:
            for j in Nb:
                self.d[j] = (self.d[j] + 2) & 3
        # remove b before adding the bilinear fill-in (b's couplings are now accounted for)
        self._remove(b)
        # (-1)^{l' m}
        both = maskSp & maskNb
        for j in self._bits(both):
            self.d[j] = (self.d[j] + 2) & 3
        for j in Sp:
            self.row[j] ^= maskNb & ~(1 << (j - self.base))
        for j in Nb:
            self.row[j] ^= maskSp & ~(1 << (j - self.base))
        return b

    def value(self):
        """(zero?, e2, ew) after all variables have been eliminated"""
        assert not self.row
        return (self.zero, self.e2, self.ew)


def gauss_dense_bruteforce(d, B):
    """brute force for tests: d list in Z4, B symmetric 0/1 matrix (list of lists)"""
    n = len(d)
    tot = 0
    for u in range(1 << n):
        e = 0
        for a in range(n):
            if u >> a & 1:
                e += d[a]
                for b in range(a + 1, n):
                    if u >> b & 1 and B[a][b]:
                        e += 2
        tot += 1j ** (e & 3)
    return tot


def gauss_general(d, B):
    """Gauss sum of an arbitrary form with the eliminator (no banding)."""
    n = len(d)
    G = GaussZ4()
    for a in range(n):
        G.add_var(a, d[a])
    for a in range(n):
        for b in range(a + 1, n):
            if B[a][b]:
                G.add_edge(a, b)
    for a in range(n):
        if a in G.row:
            G.eliminate(a)
    return G.value()


def grid_amplitude(nsite, T, edges=None, diag=None):
    """<0|V^T|0> * 2^{N T/2} as (zero, e2, ew), V = (HS)^{(x)N} prod_{edges} CZ  [diag=None]
       i.e. the Gauss sum of the form with diagonal `diag` (default all 1) and adjacency
       (space graph) box (time path of T-1 vertices)."""
    N = nsite
    if edges is None:
        edges = [(j, j + 1) for j in range(N - 1)]
    if diag is None:
        diag = [1] * N
    G = GaussZ4()
    nslices = T - 1
    created = 0

    def create_slice():
        nonlocal created
        t = created
        for j in range(N):
            G.add_var(t * N + j, diag[j])
        for (a, b) in edges:
            G.add_edge(t * N + a, t * N + b)
        if t > 0:
            for j in range(N):
                g_prev = (t - 1) * N + j
                assert g_prev in G.row, "previous-slice variable already eliminated: window too small"
                G.add_edge(g_prev, t * N + j)
        created += 1

    def ensure(upto):
        while created < min(upto + 1, nslices):
            create_slice()

    for t in range(nslices):
        ensure(t + 2)
        G.advance_base(t * N)
        for j in range(N):
            a = t * N + j
            if a not in G.row:
                continue
            while True:
                # make sure that any candidate partner has all its couplings: partner slice + 1 created
                S = G.neighbours(a)
                if G.d[a] & 1 or not S:
                    G.eliminate(a)
                    break
                b = min(S)
                need = b // N + 1
                if need >= created and created < nslices:
                    ensure(need)
                    continue
                G.eliminate(a, choose=lambda S_: min(S_))
                break
    return G.value()
