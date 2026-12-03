#!/bin/sh
# run_all.sh  (T3, quantum-emergence session, fourth archive, 1 December 2026)
# usage: sh run_all.sh [SRC.pdf SNB.pdf SHG.pdf VT.pdf RCB.pdf VK.pdf]   from this folder; about 30 minutes on two cores
# SRC = arXiv:2610.17137v1, SNB = arXiv:1806.08780v3, SHG = arXiv:2210.10808v3, VT = arXiv:2502.10898v2,
# RCB = arXiv:2511.17835v2, VK = arXiv:1705.08910v1; keep the PDFs outside this folder.
# Each script prints its check lines and writes them to its own *_out.txt.
python3 facts3_t3_pred.py 128 2          > run_facts3_t3_pred.log 2>&1
python3 facts3b_ring.py 130              > run_facts3b_ring.log 2>&1 &
python3 facts3c_structure.py 128         > run_facts3c_structure.log 2>&1
wait
python3 facts3d_polypath.py 128          > run_facts3d_polypath.log 2>&1
python3 facts3e_families.py              > run_facts3e_families.log 2>&1
python3 facts3g_model_gate.py            > run_facts3g_model_gate.log 2>&1
python3 facts3h_ring_signs.py 130 2      > run_facts3h_ring_signs.log 2>&1
python3 facts3j_clifford_family.py 128 2 > run_facts3j_clifford_family.log 2>&1
python3 facts3k_ring_local.py            > run_facts3k_ring_local.log 2>&1
python3 facts3m_vk_circuit.py 130 2      > run_facts3m_vk_circuit.log 2>&1
python3 facts3n_audit_gates.py           > run_facts3n_audit_gates.log 2>&1
if [ $# -eq 6 ]; then
    python3 -I facts3f_quotes_check.py "$1" "$2"       > run_facts3f_quotes_check.log 2>&1
    python3 -I facts3i_quotes_check2.py "$3" "$4" "$5" > run_facts3i_quotes_check2.log 2>&1
    python3 -I facts3l_quotes_check3.py "$6"           > run_facts3l_quotes_check3.log 2>&1
fi
grep -h "^SUMMARY" *_out.txt
