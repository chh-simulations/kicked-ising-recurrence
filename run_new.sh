#!/bin/sh
# run_new.sh: the scripts new or changed in entry 4 (clean run of 1 December, after the interruption)
# usage: sh run_new.sh SHG.pdf VT.pdf RCB.pdf VK.pdf
python3 facts3m_vk_circuit.py 130 2 > run_facts3m_vk_circuit.log 2>&1
python3 facts3n_audit_gates.py      > run_facts3n_audit_gates.log 2>&1
python3 -I facts3i_quotes_check2.py "$1" "$2" "$3" > run_facts3i_quotes_check2.log 2>&1
python3 -I facts3l_quotes_check3.py "$4"           > run_facts3l_quotes_check3.log 2>&1
grep -h "^SUMMARY" facts3m_vk_circuit_out.txt facts3n_audit_gates_out.txt facts3i_quotes_check2_out.txt facts3l_quotes_check3_out.txt
