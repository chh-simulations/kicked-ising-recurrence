# Audit of paper/T3_proofs.tex, version 1: outcome of each finding

Plamen Stoychev, quantum-emergence session, 1 December 2026. Kept under rules 3 and 6 of METHOD_instructions.md.

Auditor: a fresh agent without context (Opus class), with its own implementation, launched at 00:54 with the brief of section 2.5 of the method; report AUDIT_T3_proofs_report.md, received at 01:16 after 18 minutes; audited file T3_proofs_v1.tex, md5 a3dfcbdc5ca78e22af0ed08e28f72618. The auditor's scripts and outputs are in audit/auditor_files/.

Each finding was recomputed or re-read here before the note was changed. New gates: facts3n_audit_gates.py (13 checks) and two needles added to facts3i_quotes_check2.py. The changes to the note are the 49 replacements of paper/patch_T3_proofs_v2.py, listed in paper/changes_v1_to_v2.txt; version 2 has md5 e6458cb1ea8991d47989784d99e21394.

Result of the audit in one sentence: no mathematical error was reported in any theorem, corollary or lemma, and none was found here in the recomputation; four minor errors, ten gaps, and remarks on the list of checks and on form.

## Errors

| Id | Finding | Recomputation here | Outcome |
|---|---|---|---|
| E1 | Letters with two meanings inside proofs: d in Theorem F (shift exponent and order of roots), c in Theorem D (phase and odd part of C), e in Lemma 6 and Theorem A | Read in the source: all three clashes are there | ADOPTED. The shift exponent is r; the phase is gamma (Theorems B, D, Lemmas 7, 16); the odd part of the order in Lemma 6 is rho |
| E2 | Corollary 1, first sentence, includes N = 1 (q = 1, v = 1), where the ratio is 3/2 | facts3n S6b: the matrix at N = 1 has order 3 | ADOPTED: "for all N >= 2" |
| E3 | The sentence that Romero et al. state that 2N steps return every Majorana operator with a minus sign is not supported by the quote gate; the link of part (d) to that paper needs precision | The sentence is in the supplement of the PDF ("after 2N conjugations ... the exact same operator but with a minus sign"); the gate did not hold it. Two needles added to facts3i (now 70 checks, no failure) | ADOPTED WITH CHANGE. The attribution stands and is now gated; the paragraph also quotes the monodromy statement; for part (d) the note says only that the paper treats the ring too |
| E4 | Theorems C and F are stated for C >= 2, the ring model for C >= 3 | True; at C = 2 the matrix is an algebraic object | ADOPTED: one sentence after Eq. (5) |

## Gaps

| Id | Finding | Recomputation here | Outcome |
|---|---|---|---|
| G1 | Corollary 1 has no proof; it needs o(5) = 5 and o(7) = 9 | facts3n S6a: o(5), o(7), o(9) = 5, 9, 7; S6d: the four ratios at 19 sizes up to 128 | ADOPTED: proof added |
| G2 | Theorem A at N = 2 needs the convention that an empty least common multiple is 1 | facts3n S6c: P(2) = 4 | ADOPTED |
| G3 | Lemma 14, d = 3, w = 0: the inequality needs its own line | facts3k S2a already has the order 2 at w = 0 | ADOPTED |
| G4 | Lemma 13: the dimension count for R_f = k[delta]/(delta^(2^w)) is missing | By hand: the map is onto and the dimensions agree | ADOPTED |
| G5 | Theorem C: the passage from one root per factor to o(d) needs the remark that the Frobenius map and inversion preserve orders | facts3n S2b: the least common multiple over the irreducible factors of Phi_d equals o(d), d = 5 to 33 | ADOPTED |
| G6 | Theorem F: the case of shift exponent 0, the reason for w >= 2, and the second eigenvalue | By hand; facts3n S4 tests all shifts, 0 included | ADOPTED |
| G7 | Theorem G(c): cyclicity of B_1 asserted | facts3j S4g (cyclic vector) | ADOPTED: reference to the argument of Lemma 2 |
| G8 | The rule at the head of Section 6 holds for J = h = pi/4; the ring version is not stated | facts3j S0c (88 random cases), S5a (ring) | ADOPTED |
| G9 | Theorem G(d): c_(-1) = 1 does not follow from the displayed sum | By hand: the formula for S needs c_0 = 0 only | ADOPTED: the convention is removed |
| G10 | Theorem B(iii) has meaning only when 3 divides N + 1 | Read | ADOPTED |

## The list of checks (Section 7) and unsupported statements

| Id | Finding | Recomputation here | Outcome |
|---|---|---|---|
| S1 | The abstract says that each statement is checked; five general lemmas have no check; Lemma 12 is not listed | True | ADOPTED: "each theorem and corollary"; the five lemmas are named; Lemma 12 listed |
| S2 | Lemma 12: signs checked for C = 3, 4, 5 only | facts3n S1a: the images with signs at every site, C = 3 to 130 (the auditor: C = 3 to 60) | ADOPTED |
| S3 | Lemma 14 is checked over Phi_d^(2^w), not over each irreducible factor | True (facts3k says so in its header). facts3n S2a: 26 irreducible factors, 61 cases, no failure (the auditor: 229 cases) | ADOPTED |
| S4 | Corollary 2 at every site only for N = 4 to 8 | facts3n S3: every site, N = 2 to 40, 819 cases; reversed b_1, N = 2 to 40 (the auditor: N = 2 to 50) | ADOPTED |
| S5 | The check of Theorem F to C = 130 uses the reduction of the proof | True for facts3g S4b. facts3n S4: 522 powers M_C^(L/p), no shift; this test needs no reduction | ADOPTED |
| S6 | Theorem B is checked for U_F only | facts3n S5: p U_F for three random Pauli strings per size, N = 2 to 40, both signs occurring | ADOPTED |
| S7 | Lemma 1: Section 7 gives signs for N = 4 to 40 | facts3n S1b: the explicit images with signs, N = 2 to 130 | ADOPTED |
| S8 | Sutner is cited as a source but known through Vadali and Turner only; the version of Sommers et al. is missing | True | ADOPTED |
| S9 | Internal words ("T3 board", "archive of the T3 board") | True | ADOPTED |
| S10 | The sentence in Section 7 on the failed prediction is a process narrative | Rule 11 of the method asks that the text report which predictions were met | ADOPTED IN PART: kept, shortened to one sentence |

## Form

| Id | Finding | Outcome |
|---|---|---|
| F1 | Clauses that begin with a symbol after a semicolon or colon (Lemma 8, Section 5.1, Theorem G(c), items of Lemma 3, list of Corollary 1) | ADOPTED for all five |
| F2 | Symbols with more than one meaning: w, epsilon, s, E, T, k, R' | ADOPTED for these: the vector of Q is q, of the parity string q_1; u^c - 1 is beta; the on-site matrix is b; the sums of even and odd powers are Omega_0 and u Omega_0; the sets of sites are I; the count is n_Q; the string is R_V |
| F3 | g and g_q, G_q and Theorem G, M_g at g = 0, Pi and pi_n, k in Remark 1 | NOT ADOPTED: each pair is distinguished by index, case or place; to be reconsidered for the paper |
| F4 | Omega is defined inside a proof and used later | ADOPTED: defined in Section 1 |
| F5 | The inline 2 x 2 matrix after Lemma 12 | ADOPTED: displayed as Eq. (13) |

## Not findings, recorded

- The auditor could not read the cited papers. Their statements are gated here against the PDFs (facts3f, facts3i, facts3l).
- The auditor did not rerun Theorem A for N = 101 to 128; three paths of this session cover it.
- Incident reported by the auditor: one of its scripts was written into the working folder of this session by mistake and moved out at once. Checked: no stray file; the sixteen scripts and prediction files of the folder equal their archive copies; the prediction file of entry 4 has its recorded md5.

## After the audit

- Corollary 4 of version 2 (any translation-invariant Clifford unitary with a matrix conjugate to M_C; the circuit of von Keyserlingk et al.) was added after the audit and has not been audited. It is gated by facts3m_vk_circuit.py (Pred-14, written before the run and met).
- Version 2 as a whole has not been audited again. Rule 6 asks for a new audit after each major correction; the corrections here are of notation, ranges and gaps, and one new corollary.

## After the interruption

The session was cut by the usage limit at about 01:25 on 1 December, after this file was written and before the archive was built. At 03:52 the work was taken up again without memory of the run. Verified then: the patch applied to version 1 in a scratch folder gives version 2 byte for byte (md5 e6458cb1ea8991d47989784d99e21394); the 49 changes were read; facts3n_audit_gates.py, rerun from a clean folder, gives 13 checks without failure, and facts3i_quotes_check2.py gives 70.
