#!/bin/sh
# run_paper.sh: the paper stage (3 December 2026, twelfth archive).  Needs the stored results of
# run_all.sh (facts3_table.json, facts3b_ring_out.txt) in this folder, pdftotext, pdfinfo and
# pdffonts, a LaTeX installation, and numpy for the dense checks.
# usage: sh run_paper.sh with twenty-three PDF files in this order
#   1 arXiv:2610.17137v1      2 arXiv:2502.10898v2      3 arXiv:2508.09933v3
#   4 Phys. Rev. X 8, 021013  5 arXiv:1705.08910v1
#   6 Sutner, Theor. Comput. Sci. 230, 49 (2000)        7 arXiv:1001.1062v1 (Guetschow)
#   8 arXiv:0906.3195v2 (Guetschow, Uphoff, Werner, Zimboras)
#   9 arXiv:0804.4447v1 (Schlingemann, Vogts, Werner)
#  10 the booklet of Cellular Automata '86 (MIT), 84 scanned pages with a text layer
#  11 arXiv:1806.08780v3     12 arXiv:2210.10808v3     13 arXiv:2511.17835v2
#  14 arXiv:0706.2228v2 (Zaidenberg)                   15 Sutner, Complex Systems 13, 245 (2001)
#  16 Barua and Ramakrishnan, Theor. Comput. Sci. 154, 349 (1996), a scan with a text layer
#  17 arXiv:2312.13185v2 (Poulsen Nautrup, Briegel)    18 arXiv:2611.33216v1 (Bojic)
#  19 arXiv:2604.01548v1 (Kantic et al.)               20 arXiv:2201.03452v5 (Boyles)
#  21 Hunziker, Machiavelo and Park, Theor. Comput. Sci. 320, 465 (2004)
#  22 Martin, Odlyzko and Wolfram, Commun. Math. Phys. 93, 219 (1984), a scan with a text layer
#  23 arXiv:quant-ph/0505122v2 (Raussendorf)
# The paper is in the article class (venue: J. Phys. A).  From draft 6 on it has a supplement,
# which takes its numbers from T3_paper.aux: the paper is compiled first.
# Two steps are long: the dense phases (about ten minutes on two processors) and the program of the
# second agent (about five minutes).  Set SKIP_LONG=1 to leave them out; their stored outputs are used.
# The dated record of the paper stage (BOARD_T3_paper_entries1-8.md) is in the working archive of the
# author and not in the public copy.  Without it three checks of facts3y print WARN and a fourth is
# not made, three checks of facts4a print WARN, and the two extracts of the predictions are not
# made again.
BOARD=BOARD_T3_paper_entries1-8.md
if [ -f "$BOARD" ]; then B="$BOARD"; else B="-"; fi
python3 facts3o_paper_tables.py > facts3o_paper_tables_out.txt 2>&1
python3 -I facts3p_audit2_gates.py "$1" "$2" > facts3p_audit2_gates_out.txt 2>&1
python3 -I facts3q_quotes_check4.py "$3" "$4" "$5" > facts3q_quotes_check4_out.txt 2>&1
python3 -I facts3r_sutner_gate.py facts3_table.json facts3b_ring_out.txt "$6" "$7" "$8" "$9" "${10}" "$1" "${11}" "${12}" "$2" "${13}" "$5" "$3" "$4" > facts3r_sutner_gate_out.txt 2>&1
python3 -I facts3s_partners_gate.py facts3_table.json facts3b_ring_out.txt "${14}" "${15}" "${16}" "${17}" "${18}" "${19}" "${20}" > facts3s_partners_gate_out.txt 2>&1
python3 paper/build_T3_paper.py > run_build_T3_paper.log 2>&1
for k in 1 2 3 4 5 6 7 8 9 10; do python3 paper/patch_T3_paper_d$k.py > run_patch_T3_paper_d$k.log 2>&1 || echo "patch d$k failed"; done
( cd paper && for i in 1 2 3; do pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error T3_paper.tex > /dev/null 2>&1 || echo "pdflatex paper pass $i failed"; done
  for i in 1 2; do pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error T3_supplement.tex > /dev/null 2>&1 || echo "pdflatex supplement pass $i failed"; done
  pdftotext -layout T3_paper.pdf T3_paper.txt; pdftotext -layout T3_supplement.pdf T3_supplement.txt
  python3 build_T3_onefile.py 10 > ../run_build_T3_onefile.log 2>&1 || echo "the one-file source failed"
  for i in 1 2 3; do pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error T3_onefile.tex > /dev/null 2>&1 || echo "pdflatex one-file pass $i failed"; done )
python3 -I facts3t_review1_gates.py facts3_table.json facts3b_ring_out.txt paper/T3_paper_d5.tex paper/T3_paper_d5.pdf "${21}" > facts3t_review1_gates_out.txt 2>&1
python3 -I facts3u_biblio_gate.py paper/T3_paper_d10.tex AVG="$1" SNBER="${11}" SHG="${12}" VT="$2" Sutner="$6" RCB="${13}" VK1="$5" VKX="$4" AVDG="$3" SVW="$9" GUWZ="$8" G="$7" Zaidenberg="${14}" Sutner2="${15}" BR="${16}" PNB="${17}" HMP="${21}" MOW="${22}" Raussendorf="${23}" > facts3u_biblio_gate_out.txt 2>&1
if [ -z "$SKIP_LONG" ]; then
  python3 facts3v_phase.py facts3_table.json facts3b_ring_out.txt chain only 23 > facts3v_phase_chain23_out.txt 2>&1 &
  python3 facts3v_phase.py facts3_table.json facts3b_ring_out.txt chain 2 21 > facts3v_phase_chain_out.txt 2>&1
  python3 facts3v_phase.py facts3_table.json facts3b_ring_out.txt ring 3 16 > facts3v_phase_ring_out.txt 2>&1
  wait
  ( cd audit/suggest_agent_files && python3 s04_phase_table.py 64 70000 > s04_rerun_out.txt 2>&1 )
fi
python3 -I facts3w_phase_gate.py facts3_table.json facts3b_ring_out.txt facts3v_phase_chain_out.txt facts3v_phase_chain23_out.txt facts3v_phase_ring_out.txt > facts3w_phase_gate_out.txt 2>&1
python3 -I facts3x_suggest_gate.py . facts3_table.json facts3b_ring_out.txt audit/suggest_agent_files/s04_out.txt "$6" > facts3x_suggest_gate_out.txt 2>&1
python3 -I facts3y_audit4_gates.py . facts3_table.json facts3b_ring_out.txt "$BOARD" > facts3y_audit4_gates_out.txt 2>&1
# the extract of the dated predictions of the paper stage, made again from the record and compared with the stored file
if [ -f "$BOARD" ]; then python3 -I make_predictions_extract.py "$BOARD" /tmp/predictions_again.md > /dev/null 2>&1; python3 -I make_predictions_extract_e8.py "$BOARD" /tmp/predictions_e8_again.md > /dev/null 2>&1; fi
python3 -I facts3z_sources_review2_gate.py . facts3_table.json facts3b_ring_out.txt "${22}" "${23}" > facts3z_sources_review2_gate_out.txt 2>&1
python3 -I facts4a_audit5_gates.py . facts3_table.json facts3b_ring_out.txt "${23}" "$B" > facts4a_audit5_gates_out.txt 2>&1
python3 -I paper/scan_T3_paper.py paper/T3_paper_d10.tex paper/T3_paper.pdf paper/T3_paper.log paper/T3_supplement_d10.tex paper/T3_supplement.pdf paper/T3_supplement.log 0 > scan_T3_paper_out.txt 2>&1
grep -h "^SUMMARY" facts3o_paper_tables_out.txt facts3p_audit2_gates_out.txt facts3q_quotes_check4_out.txt facts3r_sutner_gate_out.txt facts3s_partners_gate_out.txt facts3t_review1_gates_out.txt facts3u_biblio_gate_out.txt facts3v_phase_chain_out.txt facts3v_phase_chain23_out.txt facts3v_phase_ring_out.txt facts3w_phase_gate_out.txt facts3x_suggest_gate_out.txt facts3y_audit4_gates_out.txt facts3z_sources_review2_gate_out.txt facts4a_audit5_gates_out.txt scan_T3_paper_out.txt
if [ -f "$BOARD" ]; then
  if cmp -s /tmp/predictions_again.md predictions_T3_paper_stage.md; then echo "extract of the predictions: made again from the record, equals the stored file"; else echo "extract of the predictions: DIFFERS from the stored file"; fi
  if cmp -s /tmp/predictions_e8_again.md predictions_T3_audit5_stage.md; then echo "extract of the predictions of the fifth audit: made again from the record, equals the stored file"; else echo "extract of the predictions of the fifth audit: DIFFERS from the stored file"; fi
else echo "the record of the paper stage is not in this folder: the two extracts of the predictions were not made again"; fi
tail -3 run_patch_T3_paper_d10.log
# the program of the second agent prints its running times; the comparison leaves them out
if [ -f audit/suggest_agent_files/s04_rerun_out.txt ]; then
  sed 's/ *\[[0-9.]*s\]//' audit/suggest_agent_files/s04_out.txt > /tmp/s04_a.txt; sed 's/ *\[[0-9.]*s\]//' audit/suggest_agent_files/s04_rerun_out.txt > /tmp/s04_b.txt
  if cmp -s /tmp/s04_a.txt /tmp/s04_b.txt; then echo "second agent's phase table: the rerun equals its stored output"; else echo "second agent's phase table: the rerun DIFFERS from its stored output"; fi
fi
