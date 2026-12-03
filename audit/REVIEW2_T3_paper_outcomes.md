# Second review (draft 8 of the T3 paper) and two sources supplied as files: the outcome of each point

2 December 2026. The author sent at 23:18 a second review of the paper (kept as received: audit/REVIEW2_T3_paper_draft8_review.txt, md5 70c724fe65b47f24834beb19fff3e92d) and, at 23:18 and 23:30, the files of two cited papers. He stated that the review was not made with an AI tool, and left the decision on a new draft to the session. By rule 3 of the method every point was recomputed or read at its place before the text was changed. Gate: facts3z_sources_review2_gate.py (25 checks, all passed; predictions PZ1 to PZ8 on the board, Entry 7, section 5, written before the script existed). Changes: paper/patch_T3_paper_d9.py (16 replacements in the paper, 4 in the supplement; labels S for the sources, R for the review), listed in paper/changes_d8_to_d9.txt. Result: draft 9, paper/T3_paper_d9.tex, md5 e512a4e63122dac7fb37937a27dbc98b, 23 pages; supplement md5 adc1cb9b389f483bd7cf6a1c4726a168, 4 pages.

## 1. The review

The review is favourable. It was written from the first pages of the paper and the supplement; it does not use Sections 3 to 9. None of its ten "possible mistakes" is an error of the paper.

| Point | What it says | Checked here | Outcome |
|---|---|---|---|
| 1(a) | "Self-dual" would need g = 0. | Ref. [1] has "The choices J = h = pi/4 place the bulk circuit at the self-dual point" for its model with the longitudinal field (facts3u U5a). The condition of self-duality in the literature is on the Ising and kick angles alone. | NOT ADOPTED: the reviewer is mistaken. The sentence is a quotation of Ref. [1] and stays. |
| 1(b) | Theorem 2(ii) needs that the fixed space of M is spanned by the vector of Q. | Lemma 8 states and proves it, and the proof of Theorem 2 cites it (facts3z Z7g). | ADOPTED AS A POINTER: a sentence after Theorem 2 names Lemma 8. |
| 1(c) | The disagreement with Sutner at powers of two has to be shown. | Section 3 has both formulas and the values 3 2^k against 3 2^(k-1). At 8, 16, 32 sites the printed formula gives 24, 48, 96, L is 12, 24, 48, and the list of 1984 has 12 and 24 (facts3z Z7e). | ALREADY IN THE PAPER. No change. |
| 1(d) | Check "94 of 128" and "first at 15". | 94 of 128; first at 15 (facts3z Z7b). | Right as printed. |
| 1(e) | Which g are equivalent; why 3 pi/4 gives the period of pi/4. | The classes are in the sentence after Theorem 7; the reason is in the proof of part (b) (facts3z Z7h). | ADOPTED AS A POINTER: the reason now stands after Theorem 7. |
| 1(f) | The abstract promises an explicit rule for i and -i. | Theorem 9 has it; the introduction had only "i or -i". | ADOPTED: the introduction gives the rule. |
| 1(g), 1(h), 1(i), 14, 15 | Spot checks. | Corollary 3 for N = 2 to 64; T_rec(100) = 2(2^50 + 1) (facts3z Z7c, Z7d). | Confirmations. |
| 1(j) | The sentence on the exponent e after Eq. (1) "dangles". | Eq. (1) has two lines; the second is the formula for P(N) (facts3z Z7f). | NOT ADOPTED: a misreading. |
| 13 | Recheck the phase and the count of S in Eq. (4). | Right as printed; the full matrices agree, phase included, for N = 2 to 7 (facts3x X3), and the fourth auditor found the same. | No change. |
| 12(d) | L(C)/C is "clearly unbounded"; L(47)/47 "about 535". | L(47)/47 = 535443 (facts3z Z7a). No proof of unbounded growth is known to us. | NOT ADOPTED: the paper cannot claim it. |
| 2.1, 2.9, 2.10 | A box of results, a notation table, a column of sources in the tables. | | NOT ADOPTED: length; left to the author. |
| 2.2 | A table of the status of each result. | | NOT ADOPTED in draft 9: it restates Sections 2 and 3. Left to the author. |
| 2.11 | The supplement should say which checks are independent; a dense check of Lemma 7. | | The first ADOPTED (a paragraph in the supplement). The second NOT ADOPTED: the lemma is general and proved in five lines; its instances are checked at every size. |

## 2. The two sources

| Source | What the file shows | Outcome |
|---|---|---|
| Martin, Odlyzko and Wolfram (1984), 40 pages, a scan | Sec. 4E, page 245: the 28 cycle lengths for the rule with x + 1 + 1/x, which are L(3) to L(30) (facts3z Z1b); no formula ("a somewhat involved analysis not performed here"). This confirms what draft 8 says. | No change to those sentences. |
| the same | For the rule with x + 1/x and k values per site: maximal cycle length kN/2 (k even, N even), kN otherwise, with the words "(The proof is straightforward when k=2.)"; read on the page image. For two values this is the order of the matrix of Theorem 7(d) (facts3z Z5). | ADOPTED: credit in Section 3 and in the proof of Theorem 7(d). |
| the same | Sec. 4F: a chain with fixed ends embedded in a ring of 2N + 2 sites, for first-order rules. | ADOPTED: a paragraph after Corollary 3 describes the embedding for the recurrence of the paper (facts3z Z6) and gives the credit. |
| Raussendorf (2005), arXiv:quant-ph/0505122v2, 6 pages | Eqs. (1), (3), as recorded from the web. In addition: Eq. (9), the matrix of one step; the clock cycle of 2(N+1) steps; remark 2 on the total spin, without proof; the appendix, which proves Eq. (3) by folding the infinite chain. | ADOPTED: Sections 2 and 3 and the proof of Theorem 7(a) now give this credit. From his remark 2 it follows that no power of T below the 2(N+1)-th is a multiple of the identity (facts3z Z3), so for g = 0 the period of Theorem 7(a) is in his paper in substance. |
| the first file sent as the paper of 2005 | It was arXiv:quant-ph/0407255v2, another paper with the same first author. | The author was told at once and sent the right file. |

Finding U1 of the fourth audit said that the result of Raussendorf did not give the least period. That was right for the two equations then on record. The full paper gives more, and the wording of draft 9 follows the full paper. The fourth auditor could not know this: the source was not among its files.

The reference list: facts3u now takes the two files (52 checks). The journal data of Ref. [13], which its arXiv file does not print, are cited in that form by two other files of the list (Stephen et al.; Poulsen Nautrup and Briegel).

## 3. What draft 9 contains that no audit has read

The 16 + 4 replacements of this draft. They are checked by facts3z (parts Z1 to Z8), by the scan of the text, and by a reading of every changed passage in the text layer.

## 4. Addendum of 3 December 2026: points of the review that section 1 left without an outcome

The fifth audit (audit/AUDIT5_T3_paper_report.md, part 6) noted that this file, which gives the outcome "of each point", passed over some suggestions of the review. They are answered here. None changes the text of draft 10.

| Point | What it says | Read here | Outcome |
|---|---|---|---|
| 2.3 | Put the mechanism of the signs forward, with the computation that U fixes Q with the sign +. | The introduction has the paragraph "The doubling by the signs has one mechanism on the chain and on the ring", and since draft 9 the sentence after Theorem 2 names the fixed vectors and Lemma 8. | PRESENT; no change. |
| 2.12 (a) to (c) | Open questions: a closed form for o(d); the chain with a boundary field at one end only; other Clifford points and higher dimensions. | (a) is open question 1. (b) is named in the paragraph on the scope as not treated. (c) lies outside the scope stated there. | PRESENT for (a) and (b); (c) NOT ADOPTED: the paper states no question that it has not looked at. |
| 1(g), and the item "spot checks ... in the text" | Print a worked check of Corollary 3 and of the values at N = 100 and C = 47. | The values are in Tables 1 and 2 and in the corollaries; the checks for N = 2 to 64 are listed in the supplement. | NOT ADOPTED: length; the reader can make the check from the tables. |
| 2.9, second half | Use one pair of words, chain and ring or path and cycle. | "Chain" and "ring" name the quantum models; "path" and "cycle" stand where the automata and the graphs of Refs. [6] and [8] are quoted, and the introduction introduces "the path of N cells, with adjacency matrix A". | NOT ADOPTED: the two pairs belong to the two literatures that the paper relates. |
| "clarify that dense checks verify the phase" | | The first sentence of Section 10: "Pauli tableaux with exact phases; dense unitaries serve as reference at small sizes". | PRESENT; no change. |
| Last items, 1 | A sentence on why 3 is special. | The paragraph of the introduction named under 2.3 and the sentence after Theorem 2. | PRESENT; no change. |
| Last items, 2 | A sentence on what the partners of Ref. [12] are. | Sec. 3 defines them ("two odd numbers m and n are called partners if ..."). | PRESENT; no change. |

The audit also found that the sentence added after Theorem 7 in answer to point 1(e) had the factors in the wrong order (its finding E2); draft 10 corrects it (audit/AUDIT5_T3_paper_outcomes.md).
