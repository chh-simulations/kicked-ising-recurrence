#!/usr/bin/env python3
# make_predictions_extract.py   (quantum-emergence session, topic T3, 1 December 2026)
#
# Writes predictions_T3_paper_stage.md: the dated predictions of the paper stage, copied verbatim
# from the dated record of that stage (the board BOARD_T3_paper.md).  The predictions of the
# earlier stage have files of their own (predictions_T3_2026-11-30.md, predictions_T3_entry2.md
# to predictions_T3_entry4.md); those of the paper stage were written into the record, and this
# extract puts them into one file, so that the archive holds them whether or not the record
# itself is deposited.  Reason: finding U3 of the fourth audit.
#
# Each block is a run of consecutive lines of the record.  A block is named by the heading of its
# section, which must occur exactly once in the record, by its first line and by the line at which
# it stops (the next heading if none is given).  Nothing is rewritten.  The output does not
# contain the time of the run, so a second run gives the same file.
#
# Usage: python3 -I make_predictions_extract.py BOARD.md OUT.md

import sys

if len(sys.argv) != 3:
    print('usage: python3 -I make_predictions_extract.py BOARD.md OUT.md')
    sys.exit(2)
with open(sys.argv[1], encoding='utf-8') as fh:
    LINES = fh.read().split('\n')

# (heading of the section: its beginning, first line of the block: its beginning or None for the
#  line after the heading, line at which the block stops: its beginning or None for the next heading)
BLOCKS = [
    ('### 4. Plan and predictions (written at 19:03, before the gate script facts3r exists)',
     'Predictions for facts3r, each a statement', None),
    ('### 5. Predictions for facts3s (written at 19:41, before the script exists)', None, None),
    ('### 3. Plan and predictions (written at 20:05, before the script facts3t exists)', '- Q1.', None),
    ('### 3a. Further predictions (written at 20:17 by the clock of the script', None, None),
    ('### 8. Predictions for facts3u, the gate of the reference list (written at 20:46', None, None),
    ('### 10. The phase at the recurrence: exploration while the agent runs (written at 21:02',
     '4. CONJECTURE', '6. A probe that failed'),
    ('### 11. The phase: a derivation, and predictions for its gate facts3w (written at 21:05', None, None),
    ('### 16. The matters of credit read at the sources, and predictions for facts3x, parts X1 to X6 (written at 21:39',
     'Predictions:', None),
    ('### 17. Result of facts3x, parts X1 to X6, and predictions for part X7 (written at 21:41',
     'Predictions for X7:', None),
    ('### 21. The report of the fourth audit arrived at 22:03; first reading, plan, and predictions for the gate facts3y',
     '5. PREDICTIONS for facts3y', None),
    # Entry 7 (2 December): the gate facts3z of the two sources supplied as files and of the second review
    ("### 5. The author's answer of 23:30, the right file of Ref. [13], and the decision on draft 9",
     '5. PREDICTIONS for facts3z', None),
]
# lines of the record that name checks added and run without a dated prediction
NOTES = [
    ('### 12. The phase: result of the gate facts3w (written at 21:09', '1. facts3w_phase_gate.py: first run', '2. PROVED'),
    ('### 13. State at 21:13 (INTERIM): the phase is in draft 7', '3. facts3w has 22 checks', '4. Length'),
    ('### 15. The report of the fresh agent arrived at 21:31', '4. First comparison', '5. Plan'),
    ('### 18. Draft 7 complete; the fourth audit launched', '2. Three checks were then added', '3. '),
]


def entry_of(i):
    for k in range(i, -1, -1):
        if LINES[k].startswith('## Entry '):
            return LINES[k][3:].split(' (')[0]
    raise SystemExit('no entry above line %d' % (i + 1))


def block(head, first, stop):
    hits = [i for i, l in enumerate(LINES) if l.startswith(head)]
    assert len(hits) == 1, ('heading must occur once', head, len(hits))
    h = hits[0]
    end = next(i for i in range(h + 1, len(LINES) + 1) if i == len(LINES) or LINES[i].startswith('## ') or LINES[i].startswith('### '))
    a = h + 1
    if first is not None:
        cand = [i for i in range(h + 1, end) if LINES[i].lstrip().startswith(first)]
        assert len(cand) == 1, ('first line must occur once in the section', head, first, len(cand))
        a = cand[0]
    b = end
    if stop is not None:
        cand = [i for i in range(a + 1, end) if LINES[i].lstrip().startswith(stop)]
        assert len(cand) == 1, ('stop line must occur once in the section', head, stop, len(cand))
        b = cand[0]
    while b > a and LINES[b - 1].strip() == '':
        b -= 1
    while a < b and LINES[a].strip() == '':
        a += 1
    assert a < b, ('empty block', head)
    return entry_of(h), LINES[h], LINES[a:b]


out = ['# Predictions of the paper stage of T3: extract of the dated record',
       '',
       'Quantum-emergence session, topic T3. Made by make_predictions_extract.py on 1 December 2026, after the runs.',
       'Each block below is a run of consecutive lines copied verbatim from the dated record of the paper stage',
       '(the board of that stage). The line in bold above a block is the heading of its section in the record; it',
       'carries the time at which the section was written, which was before the script or the part of the script',
       'that it names existed or was first run. Nothing in a block was written or changed afterwards. The gate',
       'facts3y_audit4_gates.py (part Y4) compares every block with the record.',
       '',
       'The outcome of each prediction is in the output of the script that the block names (the lines that carry',
       'the tag of the prediction) and in the record. The predictions of the earlier stage are in the files',
       'predictions_T3_2026-11-30.md and predictions_T3_entry2.md to predictions_T3_entry4.md.',
       '',
       '## A. Predictions',
       '']
n = 0
for head, first, stop in BLOCKS:
    ent, hline, body = block(head, first, stop)
    n += 1
    out += ['#### Block %d. %s' % (n, ent), '', '**' + hline[4:] + '**', ''] + body + ['']
out += ['## B. Checks that were added and run without a dated prediction, as the record names them',
        '',
        'These lines of the record name checks that were added to a gate after its predictions were written.',
        'The value at N = 18 in block 6 is another case, stated there.',
        '']
for head, first, stop in NOTES:
    ent, hline, body = block(head, first, stop)
    n += 1
    out += ['#### Block %d. %s' % (n, ent), '', '**' + hline[4:] + '**', ''] + body + ['']
with open(sys.argv[2], 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('%d blocks, %d lines, written to %s' % (n, len(out), sys.argv[2]))
