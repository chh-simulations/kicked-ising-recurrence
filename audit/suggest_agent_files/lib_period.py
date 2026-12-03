"""Generic exact recurrence period of a Clifford tableau (lib_cliff.Tab), with the sign data needed
for the general residue formula."""
from lib_cliff import *


def matrix_order(cols, cap=10 ** 8):
    """order of an invertible F2 matrix given by its columns (ints), brute force over orbits of basis vectors,
       verified by a matrix power."""
    n = len(cols)
    P = 1
    for j in range(n):
        v0 = 1 << j
        v = mat_vec(cols, v0)
        k = 1
        while v != v0:
            v = mat_vec(cols, v)
            k += 1
            if k > cap:
                raise RuntimeError("order too large")
        P = lcm(P, k)
    assert mat_pow_cols(cols, P) == mat_identity(n)
    return P


def recurrence(t):
    """returns (P, T, (rx, rz)) : order of the matrix, recurrence period of the unitary, residue vector of U^P"""
    cols = t.matrix_cols()
    P = matrix_order(cols)
    tp = t.power(P)
    rx, rz = tp.residue()
    T = P if (rx == 0 and rz == 0) else 2 * P
    return P, T, (rx, rz)


def herm(x, z):
    """Hermitian Pauli string with vector (x|z):  i^{x.z} X^x Z^z"""
    return (pc(x & z) & 3, x, z)


def symp(a, b, n):
    """symplectic form of vectors stored as x | z<<n"""
    mask = (1 << n) - 1
    ax, az = a & mask, a >> n
    bx, bz = b & mask, b >> n
    return (pc(ax & bz) + pc(az & bx)) & 1


def sign_on_fixed(t, f):
    """for a vector f fixed by the matrix of t: e(f) in {0,1} with U Q_f U^{-1} = (-1)^e Q_f"""
    n = t.n
    mask = (1 << n) - 1
    q = herm(f & mask, f >> n)
    im = t.image(q)
    assert im[1:] == q[1:], "vector is not fixed"
    d = (im[0] - q[0]) & 3
    assert d in (0, 2)
    return d >> 1


def sum_over_period_cols(cols, P):
    """columns of S = 1 + M + ... + M^{P-1} (brute force)"""
    n = len(cols)
    S = [0] * n
    for j in range(n):
        v = 1 << j
        acc = 0
        for _ in range(P):
            acc ^= v
            v = mat_vec(cols, v)
        S[j] = acc
    return S


def residue_by_formula(t, P=None):
    """the vector r with <a,r> = <a,Sa> + e(Sa) for all a  (general residue formula of the report)"""
    n = t.n
    cols = t.matrix_cols()
    if P is None:
        P = matrix_order(cols)
    S = sum_over_period_cols(cols, P)
    mask = (1 << n) - 1
    rx = rz = 0
    for j in range(2 * n):
        a = 1 << j
        Sa = S[j]
        val = symp(a, Sa, n)
        if Sa:
            val ^= sign_on_fixed(t, Sa)
        # <a, r> = val ; a = e_j.  For a = X_j (j<n): <a,r> = r_z[j];  for a = Z_j: <a,r> = r_x[j]
        if val:
            if j < n:
                rz |= 1 << j
            else:
                rx |= 1 << (j - n)
    return rx, rz
