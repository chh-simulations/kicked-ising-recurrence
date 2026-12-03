# Predictions for T3, entry 2 (written before the run of section S4 of facts3g_model_gate.py)

Plamen Stoychev, quantum-emergence session. Written at the time stamp of this file; the run follows.

Context. Sommers, Huse and Gullans (PRX Quantum 4, 030313 (2023), read through the page reader only) count recurrence on rings modulo signs and spatial shifts: the least n with M^n = u^d times the identity for some integer d. The period L(C) of statement C of entry 1 allows no shift. The prediction says the two agree for the ring automaton of this board.

Notation as on the board: M_C = [[1 + u + 1/u, 1], [1, 0]] over F_2[u]/(u^C - 1), C = 2^w c with c odd, L(C) its order.

## Pred-11

(a) For every circumference C = 2 to 130 no power M_C^n with 0 < n < L(C) equals u^d times the identity, for any d. So the recurrence time modulo shifts equals L(C).

(b) For C = 2^w with w = 2 to 7, M_C^(L/2) equals (1 + u^(C/4) + u^(-C/4)) times the identity. This is a scalar matrix and not a shift.

Argument (sketch, by hand, before the run).
1. The determinant of M_C is 1, so M^n = u^d forces u^(2d) = 1, that is, d = 0 or d = C/2. If M^n = u^(C/2) with n < L, then M^(2n) = 1 and n = L/2. So only n = L/2 and d = C/2 need a test, for even C and even L.
2. At the local factor of the ring at u = 1, with e = u + 1 and e^(2^w) = 0, the trace is 1 + e^2 + e^3 + ..., and the eigenvalues are omega (1 + nu) and its conjugate, omega a primitive cube root of unity, nu = e^2 + e^3 + (terms of degree 4 and more). Their order is 3 * 2^(w-1) for w >= 1 (statement C).
3. If c > 1, then L/2 is a multiple of 3 * 2^(w-1) (the terms of L(C) coming from c carry the factor 2^w or 2^(w+1)), so M^(L/2) is 1 at this factor, while u^(C/2) = 1 + e^(2^(w-1)) is not 1 there. No shift.
4. If c = 1 and w >= 2, then L/2 = 3 * 2^(w-2) and M^(L/2) = 1 + nu^(2^(w-2)) = 1 + e^(2^(w-1)) + e^(3 * 2^(w-2)) at the only factor; with e = u + 1 this is 1 + u^(C/4) + u^(3C/4). It differs from u^(C/2). For C = 2 the order is 3, odd.

Outcome expected: (a) holds at all 129 circumferences; (b) holds at the six circumferences 4 to 128. A failure of (b) with (a) intact would mean an error in step 4; a failure of (a) would mean an error in step 1 or 3, or in statement C.

## Pred-12 (written 30 November 2026, 23:47 local time, before facts3h_ring_signs.py existed)

Ring model. For C >= 3 let U_C = U_h exp(-i H), H = (pi/4) (sum over j of Z_j Z_(j+1) + sum over j of Z_j), indices modulo C, U_h = exp(-i (pi/4) sum Y_j). This is the chain of the source with the two ends joined and no boundary fields. It gives item 4 of the open list of entry 1 a definition.

(a) The matrix over F_2 of A -> U_C A U_C^-1 is M_C, the matrix of the automaton T_f of Stephen et al., for C = 3 to 130.

(b) Signs included, the recurrence period of the ring is L(C): U_C^L(C) is a multiple of the identity for every C = 3 to 130, and no smaller power is.

(c) With the longitudinal field reversed on one site s, the recurrence period is 2 L(C) when 3 divides C and L(C) otherwise, for every s.

Argument (sketch, by hand).
1. (a): in the bulk of the open chain the step is T_f (facts3g S3a); on the ring every site is a bulk site.
2. (b): U_C^L = phase * R with R a Pauli string that commutes with U_C, so the vector of R is fixed by M_C. The ring model is invariant under translation by one site, so R is too. The fixed vectors of M_C are x = z with (1 + u + 1/u) x = 0; the only translation-invariant candidates are x = 0 and x = (1, ..., 1), and (1 + u + 1/u)(1, ..., 1) = (1, ..., 1) is not zero. So R is the identity.
3. (c): reversing one field multiplies U_C by a Pauli p equal to X_s up to a phase. By the twist identity of statement B, (p U_C)^L = p' U_C^L, where the vector of p' is S p, S = 1 + M + ... + M^(L-1). If 3 does not divide C, M - 1 is invertible and S = 0. If 3 divides C, S is self-adjoint for the symplectic form (M is symplectic and the sum runs over a full period), its image is the fixed space of M, of dimension 2, so S p = 0 exactly when p commutes with every fixed Pauli string. The fixed strings are the three products of Y over the sites not congruent to a modulo 3, a = 0, 1, 2; X_s anticommutes with two of them. So p' is not the identity and the period doubles.

Outcome expected: (a) at 128 circumferences; (b) at 128 circumferences, against the dense unitary for C = 3 to 10; (c) for s = 1 at 128 circumferences and for every s at C = 3 to 12. A failure of (b) at a circumference divisible by 3 only would point at step 2; a failure of (c) at the rank of S.
