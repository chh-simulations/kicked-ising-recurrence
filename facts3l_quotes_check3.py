#!/usr/bin/env python3
"""
facts3l_quotes_check3.py   (quantum-emergence session, topic T3, 1 December 2026)

The statements that the T3 board takes from arXiv:1705.08910v1 (von Keyserlingk, Rakovszky,
Pollmann, Sondhi), against the text layer of the PDF: the explicit Clifford circuit of its
Section V (Eqs. (33), (34)) and the bound on the recurrence time of its Appendix F.

Usage:  python3 -I facts3l_quotes_check3.py VK.pdf
The PDF is data: keep it outside this folder and pass its path.  Standard library only; needs
pdftotext and pdfinfo (poppler).  The comparison is made as in facts3f_quotes_check.py and
facts3i_quotes_check2.py (two normal forms, "prose" and "squashed"; needles as the text layer
gives them; indices and exponents flattened: "2n" is 2^n, "Utrecf" is U_f^(t_rec)).

Check lines:  [PASS]/[WARN]/[FAIL] label: got X, expected Y (tol 0).
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NPASS = NFAIL = NWARN = 0
LINES = []

MD5 = "943fad8fc43babc072fba3de9312cdd8"


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def check(label, got, expected):
    global NPASS, NFAIL
    ok = got == expected
    NPASS += ok
    NFAIL += not ok
    out("[%s] %s: got %s, expected %s (tol 0)" % ("PASS" if ok else "FAIL", label, got, expected))
    return ok


def same_file(label, got, expected):
    global NPASS, NWARN
    ok = got == expected
    NPASS += ok
    NWARN += not ok
    out("[%s] %s: got %s, expected %s (tol 0)" % ("PASS" if ok else "WARN", label, got, expected))


# typographic characters, given by code point so that this file holds none of them
REPL = tuple((chr(c), r) for c, r in (
    (0x2212, "-"), (0x2013, "-"), (0x2014, "-"), (0x2010, "-"), (0x2019, "'"), (0x2018, "'"),
    (0x201C, '"'), (0x201D, '"'), (0x2032, "'"), (0xFB01, "fi"), (0xFB02, "fl"), (0xFB00, "ff"),
    (0xFB03, "ffi"), (0xFB04, "ffl"), (0x2113, "l"), (0x2217, "*")))


def chars(t):
    t = t.replace(chr(0x0338) + "=", "!=")       # the text layer writes "not equal" as an overlay and "="
    for a, b in REPL:
        t = t.replace(a, b)
    keep = []
    for ch in t:
        o = ord(ch)
        if 0xE000 <= o <= 0xF8FF:
            continue
        if o < 32 and ch not in "\n\t ":
            continue
        keep.append(ch)
    return "".join(keep)


def prose(t):
    t = chars(t)
    t = re.sub(r"(?<=[A-Za-z])-\s*(?=[A-Za-z])", "", t)
    return re.sub(r"\s+", " ", t).strip()


def squash(t):
    return re.sub(r"\s+", "", chars(t))


def raw_text(pdf):
    t = subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, text=True, check=True).stdout
    n_ff = t.count("\x0c")
    t = re.sub(r"\x0c\d+\n", "", t)              # page number after the form feed (SHG, RCB)
    t = re.sub(r"\n\d{1,2}\n\x0c", "\n", t)     # page number before the form feed (VT); the year of a stamp stays
    return t.replace("\x0c", ""), n_ff


def info_of(pdf):
    o = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    d = dict(line.split(":", 1) for line in o.splitlines() if ":" in line)
    return d.get("Pages", "").strip(), d.get("CreationDate", "").strip()


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


VK_NEEDLES = [
    ("identity", "squashed", "arXiv:1705.08910v1[cond-mat.str-el]24May2017"),
    ("identity", "prose", "Operator hydrodynamics, OTOCs, and entanglement growth in systems without conservation laws"),
    ("identity", "squashed", "C.W.vonKeyserlingk,1,*TiborRakovszky,2,*FrankPollmann,2andS.L.Sondhi1"),
    ("three classes", "prose", "into three types called fractal, glider, and periodic"),
    ("recurrence, Section V", "prose", "one can prove that translation invariant Clifford circuits have exact recurrences"),
    ("recurrence, Section V", "squashed", "exactrecurrencesUtrecf∝1ontimescaleslinearinsystemsizetrec=O(L)(seeApp.F)."),
    ("the circuit, Eq. (33)", "squashed", "Uf=eiπ3√3Ps(-Xs+Ys-Zs)eiπ4PsZsZs+1.(33)"),
    ("its action, Eq. (34)", "squashed", "Zs→YsYs→Ys-1XsYs+1Xs→Ys-1ZsYs+1.(34)"),
    ("Appendix F", "prose", "Appendix F: Recurrence times in Translation invariant Clifford quantum cellular automata (CQCA)"),
    ("Appendix F, periodic class", "squashed", "CSCAtisperiodicwithperiodc+2iftrt=c"),
    ("Appendix F, Theorem 1", "squashed", "Theorem1.TranslationinvariantcenteredCQCAsUhavelinearinsystemsizerecurrencetimes(atmosttrec=12L),atleastforsystemsizesL=2n."),
    ("Appendix F, the signs", "prose", "it only multiplies them by phases (which can only be ±1"),
    ("Appendix F, the bound", "squashed", "InotherwordsU12L∝1forL=2n"),
    ("Appendix F, the bound", "squashed", "recurrencetimetrec≤12L,forL=2n."),
]


def run_needles(tag, P, S, needles):
    for where, form, needle in needles:
        got = (prose(needle) in P) if form == "prose" else (squash(needle) in S)
        check('%s (%s): "%s" found (%s)' % (tag, where, needle, form), got, True)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    pdf = sys.argv[1]
    out("facts3l_quotes_check3.py")
    out("")
    out("S0. The file")
    pages, date = info_of(pdf)
    t, n_ff = raw_text(pdf)
    P, S = prose(t), squash(t)
    out("      recorded: VK  pages %s  CreationDate %s  form feeds %d  characters of the prose form %d" % (pages, date, n_ff, len(P)))
    same_file("VK: md5 of the PDF equals the file read on 1 December", md5(pdf), MD5)
    check("VK: number of pages", pages, "17")
    out("")
    out("S1. VK, arXiv:1705.08910v1")
    run_needles("VK", P, S, VK_NEEDLES)
    check("VK: the words 'kicked Ising' occur in the paper, and the words 'self-dual' or 'self dual' do not (the Clifford circuit of Section V is not called a kicked Ising model in this version)",
          ("kicked Ising" in P, "selfdual" in P.lower() or "self dual" in P.lower()), (True, False))
    i33, i34 = S.find("ZsZs+1.(33)"), S.find("Ys+1.(34)")       # the displayed equations, not references to them
    check("VK: Eq. (33) stands before Eq. (34), in Section V", 0 < i33 < i34 and S.find("V.FRACTALCLIFFORDCIRCUITS") < i33, True)
    check("VK: the bound of Theorem 1 is stated for sizes that are powers of two only: occurrences of 'L = 2n' in Appendix F",
          S[S.find("AppendixF:Recurrencetimes"):].count("L=2n") >= 3, True)
    out("")
    out("SUMMARY: %d PASS, %d WARN, %d FAIL" % (NPASS, NWARN, NFAIL))
    with open(os.path.join(HERE, "facts3l_quotes_check3_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
