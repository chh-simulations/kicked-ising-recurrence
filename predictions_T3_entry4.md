# Prediction for T3, entry 4: the Clifford circuit of von Keyserlingk et al. on a ring

Plamen Stoychev, quantum-emergence session. Written on 1 December 2026, 00:54:50 EET (time inserted by the clock command that wrote this file), after reading Section V and Appendix F of arXiv:1705.08910v1 and before any script for this circuit existed.

The circuit (their Eq. (33)): U_f = exp( (i pi / (3 sqrt 3)) sum_s (-X_s + Y_s - Z_s) ) exp( (i pi / 4) sum_s Z_s Z_(s+1) ) on a ring of L sites. Their Eq. (34) gives its action on Pauli operators without signs: Z_s -> Y_s, Y_s -> Y_(s-1) X_s Y_(s+1), X_s -> Y_(s-1) Z_s Y_(s+1). Their Theorem 1 (Appendix F) bounds the recurrence time of U itself by 12 L for L = 2^n.

## Pred-14

(a) For every L from 3 to 130, one of the two conjugations (by U_f or by its inverse) has, over F_2, the matrix [[u + 1/u, 1], [u + 1 + 1/u, 1]] read off from their Eq. (34). This is the matrix M_SDKI of Sommers et al., Eq. (59), and equals s M_C s^-1 with s = [[1, 0], [1, 1]] (already gated, facts3j S1a).

(b) Signs included, the recurrence period of U_f on a ring of L sites is exactly L(C) with C = L, the order of the ring matrix of statement C, for every L from 3 to 130. In particular it is 3L/2 at L = 4, 8, ..., 128, where their theorem gives the bound 12 L, and it is not linear in L at other sizes (for example L(5) = 15, L(9) = 42, L(11) = 93).

Argument. As in Theorem D: U_f^L(C) is a Pauli string R up to a phase, R commutes with U_f, the circuit is invariant under translation by one site, so R is; the fixed vectors of s M_C s^-1 are the vectors (x | 0) with (1 + u + 1/u) x = 0, and the only translation-invariant candidate, x all ones, does not satisfy this. So R is the identity. The argument uses the matrix and the translation invariance only, not the signs of the gates.

Outcome expected: (a) at 128 sizes; (b) at 128 sizes by the tableau with phases, and by the dense unitary for L = 3 to 9 (6, 6, 15, 12, 9, 12, 42). A failure of (b) would mean an error in Theorem D.
