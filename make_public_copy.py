#!/usr/bin/env python3
# make_public_copy.py   (quantum-emergence session, topic T3, 3 December 2026)
#
# Makes the public copy of the archive of the paper: the tree that goes to the public repository and
# into the public record.  It is the clean folder of an archive without the working notes and without
# the texts of other people, with a README and licence files of its own.
#
# Left out, by the decision of the author of 3 December 2026:
#   - the two dated records of the work (BOARD_*.md): working notes;
#   - the texts of the two reviews (audit/REVIEW*_review.txt): written by other people;
#   - the READMEs of the working archives, which describe those notes.
# Two sentences of the outcome files of the audits speak of a working document of the author that is
# not part of the public copy; in the copy each is replaced by a note in square brackets that says so.
# The patterns of these sentences, and a list of words that must not occur in any text file of the
# copy, are in a file of the working archive that is given as the last argument and is not copied.
# Never in any archive: the PDF files of the cited papers, and the class file of a journal.
#
# Usage: python3 -I make_public_copy.py CLEAN_FOLDER OUT_FOLDER README.md [LICENSE|-] [PRIVATE.json]
#   OUT_FOLDER must not exist.  README.md is the text of the public README.  LICENSE, if given, is the
#   licence file of the public repository (the author created the repository with an MIT licence file);
#   it is copied as it is.  Without it a file with the MIT text is written.  PRIVATE.json has the keys
#   "replace" (a list of [file, regular expression, text]; each expression must match exactly once)
#   and "guard_words" (lower case).

import json
import os
import re
import shutil
import sys

if len(sys.argv) not in (4, 5, 6):
    print('usage: python3 -I make_public_copy.py CLEAN_FOLDER OUT_FOLDER README.md [LICENSE|-] [PRIVATE.json]')
    sys.exit(2)
src, dst, readme = sys.argv[1], sys.argv[2], sys.argv[3]
licence = sys.argv[4] if len(sys.argv) >= 5 and sys.argv[4] != '-' else None
PRIVATE = {'replace': [], 'guard_words': []}
if len(sys.argv) == 6:
    with open(sys.argv[5], encoding='utf-8') as fh:
        PRIVATE = json.load(fh)
assert os.path.isdir(src) and not os.path.exists(dst)

LEFT_OUT_NAMES = {'README_qe_t3.txt', 'README_previous.txt', 'make_public_copy_private.json'}
SKIP_EXT = ('.aux', '.out', '.toc', '.pyc')


def left_out(rel):
    base = os.path.basename(rel)
    if base.startswith('BOARD_') and base.endswith('.md'):
        return 'record of the work'
    if rel.startswith('audit/') and base.startswith('REVIEW') and base.endswith('_review.txt'):
        return 'text of a review'
    if rel in LEFT_OUT_NAMES:
        return 'README of a working archive'
    if '__pycache__' in rel or base.endswith(SKIP_EXT) or (base.endswith('.log') and base.startswith('T3_')):
        return 'by-product'
    if base.lower().endswith('.pdf') and not base.startswith('T3_'):
        return 'PDF of another author'
    if base.endswith('.cls'):
        return 'class file'
    return None


kept, dropped = [], []
for d, dirs, files in sorted(os.walk(src)):
    dirs.sort()
    for f in sorted(files):
        rel = os.path.relpath(os.path.join(d, f), src)
        why = left_out(rel)
        if why:
            dropped.append((rel, why))
            continue
        os.makedirs(os.path.dirname(os.path.join(dst, rel)) or dst, exist_ok=True)
        shutil.copy2(os.path.join(src, rel), os.path.join(dst, rel))
        kept.append(rel)

MIT = """MIT License

Copyright (c) 2026 Plamen Stoychev

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
TEXT = """Licence of the text

Everything in this repository that is not a program is licensed under the
Creative Commons Attribution 4.0 International licence (CC BY 4.0):
https://creativecommons.org/licenses/by/4.0/

This covers the sources and the PDF files of the paper and of its supplement,
the lists of changes, the files of predictions, the outputs of the programs,
and the reports and outcome files of the audits.

Copyright (c) 2026 Plamen Stoychev.

The programs (files ending in .py and .sh) are under the MIT licence; see the
file LICENSE.
"""
if licence:
    shutil.copy2(licence, os.path.join(dst, 'LICENSE'))
else:
    with open(os.path.join(dst, 'LICENSE'), 'w', encoding='utf-8') as fh:
        fh.write(MIT)
with open(os.path.join(dst, 'LICENSE-TEXT.txt'), 'w', encoding='utf-8') as fh:
    fh.write(TEXT)
shutil.copy2(readme, os.path.join(dst, 'README.md'))
for rel, pattern, text in PRIVATE['replace']:
    with open(os.path.join(dst, rel), encoding='utf-8') as fh:
        t = fh.read()
    t, n = re.subn(pattern, lambda m: text, t)
    assert n == 1, ('the expression must match once', rel, n)
    with open(os.path.join(dst, rel), 'w', encoding='utf-8') as fh:
        fh.write(t)

print('%d files kept, %d left out; plus README.md, LICENSE, LICENSE-TEXT.txt' % (len(kept), len(dropped)))
for why in sorted(set(w for _, w in dropped)):
    xs = [r for r, w in dropped if w == why]
    print('  left out, %s (%d): %s' % (why, len(xs), ' '.join(xs[:8]) + (' ...' if len(xs) > 8 else '')))
# guards: nothing of the left-out kinds is in the copy
for d, dirs, files in os.walk(dst):
    for f in files:
        rel = os.path.relpath(os.path.join(d, f), dst)
        assert not f.startswith('BOARD_'), rel
        assert not (f.startswith('REVIEW') and f.endswith('_review.txt')), rel
        assert not (f.lower().endswith('.pdf') and not f.startswith('T3_')), rel
        assert not f.startswith('PLAN_'), rel
        if f.endswith(('.md', '.txt', '.py', '.sh', '.tex', '.json', '.log')):
            with open(os.path.join(d, f), encoding='utf-8', errors='replace') as fh:
                low = fh.read().lower()
            for word in PRIVATE['guard_words']:
                assert word not in low, (rel, word)
print('%d sentences replaced by the note in square brackets; %d guard words' % (len(PRIVATE['replace']), len(PRIVATE['guard_words'])))
print('guards passed: no record of the work, no review text, no PDF of another author in the copy; no guard word in a text file')
