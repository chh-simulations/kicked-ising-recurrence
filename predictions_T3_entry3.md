# Predictions for T3, entry 3: the other Clifford values of the field

Plamen Stoychev, quantum-emergence session. Written on 1 December 2026, 00:19:47 EET (time inserted by the clock command that wrote this file). No script for these models existed and none of them had been run, with one exception stated in (d).

Models. Chain: U(N; g, b) = U_h exp(-i [ (pi/4) sum Z_j Z_(j+1) + g sum Z_j + b (Z_1 + Z_N) ]), U_h = exp(-i (pi/4) sum Y_j). The family of the source (its Eqs. (32), (33)) is b = pi/4 with g a multiple of pi/4; g and g + pi differ by a phase. Ring: the same without boundary fields, indices modulo C. Matrices over F_2 as on the board: one step sends the vector (x, z) to (B x + z, x), where B is A (path), 1 + A, A + E_11 + E_NN (path with a loop at each end) or its ring version, according to the fields. The recurrence period T_rec is the least n with U^n a multiple of the identity; P is the order of the matrix; R is the Pauli string with U^P = phase * R; S = 1 + M + ... + M^(P-1).

Lemma used (twist). For a Pauli p, (pU)^P = p' U^P with the vector of p' equal to S p (statement B, step 2). Hence: if S = 0, then R is the identity. Proof: R commutes with U; if R were not the identity, take p anticommuting with R; then pU has the same string R, which must commute with pU, but pU sends R to -R.

## Pred-13

(a) Source chain at g = 0 and at g = pi/2 (b = pi/4), N = 2 to 128. The matrix is [[A, 1], [1, 0]]; its order is 2(N + 1); S = 0; T_rec = 2(N + 1) at both values of g.
Argument. As in statement A the matrix is cyclic with minimal polynomial l^N pi_(N+1)(l + 1/l) = ((l^(N+1) + 1)/(l + 1))^2, in which l has order 2(N + 1) for N >= 2. With N + 1 = 2^v q the factor l + 1 has multiplicity 2^(v+1) - 2, below the power of two 2^(v+1) of the order, so every binomial coefficient that enters S on that block is even and S = 0. The lemma gives R = identity. The two values of g differ by a Pauli string, which changes nothing when S = 0.

(b) Source chain at g = 3 pi/4 (b = pi/4), N = 2 to 128: the matrix is that of g = pi/4 and T_rec equals T_rec at g = pi/4 at every N.
Argument. U(3 pi/4) is U(pi/4) times the product of all Z_j up to a phase, that is, (product of all X_j) U(pi/4), since U Z_j U^-1 = X_j. If 3 does not divide N + 1 statement B gives R = identity for every unitary with this matrix. If 3 divides N + 1, the string Q has Y on 2(N + 1)/3 sites, an even number, so the product of all X_j commutes with Q, the new unitary still fixes Q with the sign +, and R = Q.

(c) Open chain without any field (g = 0, b = 0), N = 2 to 128. The matrix is [[A + E_11 + E_NN, 1], [1, 0]]; its order is 2N; R is the parity string Y_1 Y_2 ... Y_N; T_rec = 4N; S has rank 1.
Argument. Romero, Chen and Ban state that 2N steps return every Majorana operator with a minus sign (their model has the kick along x; ours is the same up to an on-site change of basis). In the terms of this board: the fixed space of the matrix is spanned by the all-ones vector, the unitary commutes with the parity string, and R is that string if S is not zero. That S is not zero is taken from their statement, not derived here.

(d) Ring at g = 0, C = 3 to 130. The matrix is that of the glider automaton; its order is C for even C and 2C for odd C (published by Stephen et al. and already computed here as a control, facts3g S2e; this is the exception named above). Prediction with the signs:
    T_rec = 4C for odd C;   T_rec = 2C for C divisible by 4;   T_rec = C for C = 2 modulo 4.
The string R is the parity string in the first two cases and the identity in the third. The rank of S is 1 for odd C and 2 for even C.
Argument. Odd C: at u = 1 the matrix is [[0, 1], [1, 0]], one Jordan block of size 2, the power of two in 2C, so S is not zero; the fixed space is spanned by the all-ones vector; the unitary fixes the parity string with the sign +; as in statement B, R is the parity string. Even C: with M^n = c_n M + c_(n-1), c_n = (u^n + u^-n)/(u + 1/u), one finds S = s (M + 1) with s the sum of the even powers of u (C = 2 modulo 4) or of the odd powers (C divisible by 4); S p for p = X_j is the string of Y on the sites of the parity of j. The fixed strings are Y on the even sites, Y on the odd sites and their product. R is translation invariant, so it is the identity or the parity string. Applying the twist with p = X_j: R is the parity string exactly when U fixes the string of Y on the even sites with the sign +. That sign is i^C from the C bonds, each of which anticommutes with the string: + for C divisible by 4, - for C = 2 modulo 4.
Remark. Romero, Chen and Ban state a periodicity N on rings of even N. A period 2C of the unitary for C divisible by 4 does not contradict a periodicity C of dynamics that start from a state of definite parity. If the run gives T_rec = C at C divisible by 4, the argument above is wrong.

Weakest parts: the order 2N and the rank of S in (c), both taken from the published statement; the even case of (d), where the sign argument is new and has no published value to lean on.
