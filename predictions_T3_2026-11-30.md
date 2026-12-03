# Predictions for T3, written before the runs that test them

Written 30 November 2026, 20:40 UTC (22:40 in Sofia), in the quantum-emergence session, before any script of this folder was run.

Model. The kicked Ising open chain of arXiv:2610.17137 at J = g = h = b_1 = b_N = pi/4. One Floquet step moves Pauli strings by the matrix M = [[1 + A, 1], [1, 0]] over F_2, A the adjacency matrix of the path on N vertices (board entry 1, item 3.1.3, EXACT for N = 2 to 64). The symplectic period is P(N), the order of M. The recurrence period is T_rec(N), the least n with U_F^n proportional to the identity. Write N + 1 = 2^v q with q odd. For odd d > 3, o(d) is the least common multiple of the multiplicative orders of the roots lambda of lambda^2 + (1 + zeta + 1/zeta) lambda + 1 = 0 over the primitive d-th roots of unity zeta in characteristic 2.

What had been seen when this file was written.
- Every value of P and T_rec for N = 2 to 64 (facts1_out.txt of 24 November).
- The 24 values of Table 1 of Stephen, Nautrup, Bermejo-Vega, Eisert, Raussendorf, Quantum 3, 142 (2019), as returned by an automated page reader on 30 November (even ring circumferences 2 to 48). Pred-7 was compared with these 24 values by hand before this file was written; all agree.
- Nothing for N = 65 to 128. No ring computation of this session. No run of a model with changed signs of the fields.

## Standing predictions of 24 November (board entry 1, section 4), unchanged

- Pred-1. For N = 65 to 128 the closed form of item 3.1.7 equals the exact symplectic period. The closed form is the function candidate_P of facts1_ki_recurrence.py, md5 c684c7083662a515a361c875cd193857, the file delivered on 24 November.
- Pred-2. For N = 65 to 128, T_rec = 2P exactly when 3 divides N + 1.
- Pred-3. T_rec(127) = 384.

## New predictions of 30 November

Each comes from an argument made by hand today; the argument is summarised so that a failure can be traced.

- Pred-7 (rings). Let M_C = [[1 + u + 1/u, 1], [1, 0]] over F_2[u]/(u^C - 1), the ring version of M and the matrix of the fractal automaton T_f of Quantum 3, 142 (T_f(X_i) = X_{i-1} Y_i X_{i+1}, T_f(Z_i) = X_i, signs ignored). Write C = 2^w c with c odd. The order of M_C is
      L(C) = lcm( 3 * 2^max(w-1, 0) ;  2^(w+1) if 3 divides c ;  2^w * o(d) for every divisor d > 3 of c ).
  Tested for every C from 2 to 130. The 24 published values (C = 2, 4, ..., 48) are the gate; the other 105 circumferences, all odd ones included, are the prediction.
  Argument: the component of F_2[u]/(u^C - 1) at a c-th root of unity zeta is a local ring whose maximal ideal has nilpotency index 2^w; the root lambda has order 3 at zeta = 1, where u + 1/u = (u + 1)^2/u has index 2^(w-1); at a primitive cube root lambda = 1 is a double root and lambda + 1 has index 2^(w+1); elsewhere lambda has odd order o and lambda^o - 1 has index 2^w.

- Pred-8 (change of sign of a field). The Pauli string Q = product of Y_j over the sites j not divisible by 3 (sites numbered from 1) is defined when 3 divides N + 1.
  (a) With b_1 = -pi/4 and everything else unchanged, T_rec(N) = P(N) for every N from 2 to 128. For N = 2 to 10 the dense reference gives 4, 12, 10, 24, 18, 24, 28, 60, 62 (the unchanged model gives 8, 12, 10, 48, 18, 24, 56, 60, 62).
  (b) With the longitudinal field reversed on one site s only (g_s = -pi/4), for 3 dividing N + 1: T_rec = P if s is not divisible by 3, and T_rec = 2P if s is divisible by 3. For 3 not dividing N + 1, T_rec = P for every s. Tested with the dense reference for N = 5 and 8, every s, and with the tableau for N up to 128 at s = 1, 2, 3.
  Argument: a change of sign of one field multiplies U_F by a Pauli p (p = X_s after the kick). The product p (U p U^-1) ... (U^(P-1) p U^-(P-1)) is the Pauli string of the vector (1 + M + ... + M^(P-1)) p, which is the vector of Q when p anticommutes with Q and zero when it commutes. So the Pauli that U_F^P equals is multiplied by Q or left unchanged.

- Pred-9 (the Pauli that U_F^P equals). For 3 dividing N + 1, N = 2 to 128: U_F^P is Q up to a phase, and U_F Q U_F^-1 = +Q. For 3 not dividing N + 1: U_F^P is the identity up to a phase.
  Argument: the Pauli R with U_F^P = phase * R commutes with U_F, so its vector is fixed by M. The fixed space of M is zero unless 3 divides N + 1, and is then spanned by the vector of Q. If a Clifford with this M anticommutes Q into -Q, its R is the identity; by the argument of Pred-8 a Clifford with this M that commutes with Q then has R = Q. That U_F commutes with Q was counted by hand: (4N + 4)/3 terms of the Ising exponent anticommute with Q and their Z factors multiply to the identity.

- Pred-10 (structure of M), N = 2 to 128.
  (a) For 3 dividing N + 1 the nullity of (M + 1)^j is min(j, 2^(v+2)) for j = 1 to 2^(v+2) + 1: one Jordan block of size 2^(v+2) at eigenvalue 1. For 3 not dividing N + 1 the matrix M + 1 is invertible.
  (b) The sum S = 1 + M + ... + M^(P-1) is zero if 3 does not divide N + 1, and is the rank-one map p -> <p, u> u if it does, u being the vector of Q and <.,.> the symplectic form.
  (c) The matrix M is cyclic: the vectors M^t e, t = 0 to 2N - 1, e the vector of X_1, are independent.
  (d) The characteristic polynomial of A is the Fibonacci polynomial pi_(N+1) over F_2 (pi_0 = 0, pi_1 = 1, pi_n = x pi_(n-1) + pi_(n-2)), and pi_(N+1) = x^(2^v - 1) * g^(2^(v+1)) with g squarefree of degree (q - 1)/2 and g(0) = 1.

## What would count as failure

Any N or C in the stated ranges at which the stated equality does not hold. For Pred-8(a) one dense value different from the nine listed is a failure.
