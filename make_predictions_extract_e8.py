#!/usr/bin/env python3
# make_predictions_extract_e8.py   (quantum-emergence session, topic T3, 3 December 2026)
#
# Writes predictions_T3_audit5_stage.md: the dated predictions for the gate of the fifth audit
# (facts4a_audit5_gates.py), copied verbatim from the dated record of the paper stage (the board
# BOARD_T3_paper.md, Entry 8).  It is the continuation of predictions_T3_paper_stage.md, which
# make_predictions_extract.py writes and which is left as it was.
#
# Each block is the whole text of one section of the record, named by the beginning of its
# heading, which must occur exactly once.  Nothing is rewritten.  The output does not contain the
# time of the run, so a second run gives the same file.
#
# Usage: python3 -I make_predictions_extract_e8.py BOARD.md OUT.md

import sys

if len(sys.argv) != 3:
    print('usage: python3 -I make_predictions_extract_e8.py BOARD.md OUT.md')
    sys.exit(2)
with open(sys.argv[1], encoding='utf-8') as fh:
    LINES = fh.read().split('\n')

BLOCKS = ['### 5. Predictions for the gate facts4a_audit5_gates.py, parts A1 to A9 (written at',
          '### 7. Predictions for part A10 of the gate, the text of draft 10 (written at']


def block(head):
    hits = [i for i, l in enumerate(LINES) if l.startswith(head)]
    assert len(hits) == 1, ('heading must occur once', head, len(hits))
    h = hits[0]
    ent = next(LINES[k][3:].split(' (')[0] for k in range(h, -1, -1) if LINES[k].startswith('## Entry '))
    end = next(i for i in range(h + 1, len(LINES) + 1)
               if i == len(LINES) or LINES[i].startswith('## ') or LINES[i].startswith('### ') or LINES[i].strip() == '---')
    a, b = h + 1, end
    while b > a and LINES[b - 1].strip() == '':
        b -= 1
    while a < b and LINES[a].strip() == '':
        a += 1
    assert a < b, ('empty block', head)
    return ent, LINES[h], LINES[a:b]


out = ['# Predictions for the gate of the fifth audit of the T3 paper: extract of the dated record',
       '',
       'Quantum-emergence session, topic T3. Made by make_predictions_extract_e8.py on 3 December 2026, after the runs.',
       'Each block below is the text of one section of the dated record of the paper stage, copied verbatim. The',
       'line in bold above a block is the heading of the section; it carries the time at which the section was',
       'written, by the clock of the session, which was before the script or the part of the script that it names',
       'existed. Nothing in a block was written or changed afterwards.',
       '',
       'The outcome of each prediction is in facts4a_audit5_gates_out.txt (the lines A1 to A10) and in',
       'audit/AUDIT5_T3_paper_outcomes.md. All of them were met.',
       '',
       '## A. Predictions',
       '']
for n, head in enumerate(BLOCKS, 1):
    ent, hline, body = block(head)
    out += ['#### Block %d. %s' % (n, ent), '', '**' + hline[4:] + '**', ''] + body + ['']
out += ['## B. Checks that were added and run without a dated prediction',
        '',
        'None. The check A1c of the gate (the exchanged assignments of the two matrices fail) is the negative of',
        'prediction PA1 and was not written down as a prediction of its own.',
        '']
with open(sys.argv[2], 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('predictions_T3_audit5_stage.md: %d blocks, %d lines' % (len(BLOCKS), len(out)))
