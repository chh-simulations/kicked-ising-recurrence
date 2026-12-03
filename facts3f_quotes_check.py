#!/usr/bin/env python3
"""
facts3f_quotes_check.py   (quantum-emergence session, topic T3, 30 November 2026)

The statements that the T3 board quotes from two papers, against the text layer of the PDFs.

  SRC  arXiv:2610.17137v1, Anand, Valluri, Ghose: the model (Eqs. 21 to 23), the nine published
       periods (caption of Fig. 2), the definition of the period, Example 9, the remark on Ref. [5].
  SNB  arXiv:1806.08780v3, Stephen, Nautrup, Bermejo-Vega, Eisert, Raussendorf: the fractal automaton
       (Eq. 20), the conventions, Section 5.1, Table 1, Appendix D.

Usage:  python3 -I facts3f_quotes_check.py SRC.pdf SNB.pdf
The PDFs are data: keep them outside this folder and pass their paths.  Standard library only;
needs pdftotext and pdfinfo (poppler).  The script reads two kept files of its own folder as text
(facts1_ki_recurrence.py, facts3b_ring.py) to compare the stored published values with the PDFs.

How the comparison is made.
  The text layer is taken with "pdftotext -raw" (reading order; both papers are set in two columns).
  Page furniture is removed and counted: the page numbers of SRC, the footer lines of SNB.
  Two forms of the text are used, and every needle passes through the same form.
    prose     typographic characters to ASCII; glyphs of the private-use area and control characters
              dropped; a hyphen between two letters dropped together with a line break after it
              ("remain-\\nder" and "dual-unitary" lose the hyphen); white space collapsed.
    squashed  the same replacements, then all white space removed; hyphens and minus signs kept.
              Used for displayed equations, which the text layer breaks into many lines.
  The text layer flattens indices and exponents: "x16" stands for x^16, "ζ38x5" for zeta_8^3 x^5,
  "2k" for 2^k, "32N" for (3/2)N.  The needles are written as the text layer gives them.
  Table 1 of SNB and Fig. 2 of SRC were also read on the rendered pages 17 and 7 (by eye, 30 November).

Check lines:  [PASS]/[WARN]/[FAIL] label: got X, expected Y (tol 0).  A WARN is issued only when a
PDF is not the file read on 30 November (other bytes, same text possible).
"""
import ast
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NPASS = NFAIL = NWARN = 0
LINES = []

MD5_SRC = "d99fff1e0556c22172025bb4efe20d6f"
MD5_SNB = "d80b127a5582ff638cf7e2671ebe8f9e"

# the nine values of the caption of Fig. 2 of SRC, N = 2 to 10, as read on the rendered page 7
NINE = {2: 8, 3: 12, 4: 10, 5: 48, 6: 18, 7: 24, 8: 56, 9: 60, 10: 62}
# Table 1 of SNB as read on the rendered page 17: circumference -> period
TABLE1 = {2: 3, 4: 6, 6: 12, 8: 12, 10: 30, 12: 24, 14: 18, 16: 24,
          18: 84, 20: 60, 22: 186, 24: 48, 26: 126, 28: 36, 30: 1020, 32: 48,
          34: 510, 36: 168, 38: 1026, 40: 120, 42: 2340, 44: 372, 46: 12282, 48: 96}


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
    for a, b in REPL:
        t = t.replace(a, b)
    keep = []
    for ch in t:
        o = ord(ch)
        if 0xE000 <= o <= 0xF8FF:            # private-use glyphs (large brackets)
            continue
        if o < 32 and ch not in "\n\t ":     # control characters left by the fonts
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
    return subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, text=True, check=True).stdout


def info_of(pdf):
    o = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    d = dict(line.split(":", 1) for line in o.splitlines() if ":" in line)
    return d.get("Pages", "").strip(), d.get("CreationDate", "").strip(), d.get("Title", "").strip()


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def stored_dict(filename):
    """The dictionary QUOTED of a kept script of this folder, read from the file as text."""
    src = open(os.path.join(HERE, filename), encoding="utf-8").read()
    m = re.search(r"^QUOTED = (\{.*?\})", src, re.M | re.S)
    return ast.literal_eval(m.group(1)) if m else None


# ---------------------------------------------------------------------------------------------
# needles: (place on the board, form, text)
# ---------------------------------------------------------------------------------------------
SRC_NEEDLES = [
    ("identity", "squashed", "arXiv:2610.17137v1[quant-ph]12Oct2026"),
    ("identity", "prose", "Cyclotomic Structure and Exact Recurrences in Floquet Many-Body Quantum Dynamics"),
    ("identity", "squashed", "AmitAnand,1,2,*DineshValluri,1andShohiniGhose1,2,3,4"),
    ("0, model", "prose", "We consider an open chain of N qubits evolving under the kicked-Ising Floquet unitary"),
    ("0, model, Eq. (21)", "squashed", "UF=Uhe-iHIsing,(21)"),
    ("0, model, Eq. (22)", "squashed", "Uh=exp-ihNXj=1σyj(22)"),
    ("0, model, Eq. (23)", "squashed", "HIsing=JN-1Xj=1σzjσzj+1+gNXj=1σzj+b1σz1+bNσzN.(23)"),
    ("0, model, order of the factors", "prose", "the rightmost factor in Eq. (21) describes the Ising evolution followed by the global y-rotation"),
    ("0, Clifford point", "prose", "kicked Ising circuit with J = g = h = b1 = bN = π/4"),
    ("1.1, Fig. 2", "prose", "FIG. 2. Minimal recurrence period Trec as a function of the number N of qubits"),
    ("1.1, definition of the period in the caption", "prose", "The period is defined as the smallest positive integer satisfying"),
    ("1.1, definition of the period in the caption", "squashed", "smallestpositiveintegersatisfyingUTrecF=eiϕI2N."),
    ("1.1, the nine values", "prose", "For N = 2, . . . , 10, the corresponding periods are 8, 12, 10, 48, 18, 24, 56, 60, and 62"),
    ("1.1, non-monotonic", "prose", "demonstrating a non-monotonic dependence on system size"),
    ("1.1, non-monotonic", "prose", "the period decreases from 48 at N = 5 to 18 at N = 6"),
    ("1.1, values shown in the figure only", "prose", "The resulting periods are displayed in Fig. 2."),
    ("0, Eq. (32)", "squashed", "J=h=b1=bN=π4,g=rsπ,r,s∈Z.(32)"),
    ("0, Eq. (33)", "squashed", "UF(g)∈CN⇐⇒g∈π4Z,(33)"),
    ("0, definition, Eq. (34)", "squashed", "nrec(N,g)=min{n∈N:UF(g)n=τI2Nforsomeτ∈U(1).(34)"),
    ("new, Example 9", "prose", "consider the four-qubit (N = 4) kicked Ising model defined above"),
    ("new, Example 9, parameters", "squashed", "withJ=h=g=b1=bN=π4.Forthisparameterchoice,asuitablenumberfieldisK=Q(ζ8)."),
    ("new, Example 9, Eq. (24)", "squashed", "fUF(x)=x16+ζ8x15+ζ8x11+ζ4x10-ζ4x6-ζ38x5-ζ38x+1,(24)"),
    ("new, Example 9, roots of unity", "squashed", "whereζl=e2πi/l"),
    ("new, Example 9, Eq. (26)", "squashed", "=x6+ζ8x5+ζ8x+ζ4.(26)"),
    ("new, Example 9, Eq. (27)", "squashed", "=x10-ζ4,dsf=10.(27)"),
    ("new, Example 9, the period at N = 4", "squashed", "Hencetheminimalrecurrenceperiodisnrec=10withU10F=ζ4I=iI."),
    ("new, remark on Ref. [5]", "prose", "In Ref. [5], the authors studied recurrence times in translation-invariant dual-unitary Clifford circuits"),
    ("new, remark on Ref. [5]", "prose", "including a class related to self-dual kicked Ising"),
    ("new, remark on Ref. [5]", "prose", "Their recurrence times are defined modulo Pauli signs and spatial shifts."),
    ("new, benchmark", "prose", "promising for benchmarking quantum computers"),
    ("references", "prose", "[5] G. M. Sommers, D. A. Huse, and M. J. Gullans, Crystalline quantum circuits, PRX Quantum 4, 030313 (2023)."),
    ("references", "prose", "Physical Review X 8, 021013 (2018), arXiv:1705.08910"),
    ("references", "prose", "[49] S. V. Romero, X. Chen, and Y. Ban, Kicked-ising quantum battery, Physical Review Letters 137, 050404 (2026)."),
    ("references", "prose", "Physical Review A 91, 022318 (2015)."),
]

SNB_NEEDLES = [
    ("identity", "squashed", "arXiv:1806.08780v3[quant-ph]9May2019"),
    ("identity", "prose", "Subsystem symmetries, quantum cellular automata, and computational phases of quantum matter"),
    ("identity", "squashed", "DavidT.Stephen1,HendrikPoulsenNautrup2,JuaniBermejo-Vega3,JensEisert3,andRobertRaussendorf4,5"),
    ("1.2, signs ignored", "prose", "Note that we ignore all complex phases in front of Pauli operators throughout"),
    ("1.2, convention, Eq. (5)", "squashed", "T(X0):=t10,T(Z0):=t01(5)"),
    ("1.2, convention, Eq. (6) and (7)", "squashed", "Tg(Xi)=Xi-1ZiXi+1,Tg(Zi)=Xi.(6)"),
    ("1.2, convention, Eq. (6) and (7)", "squashed", "tg=u+u-1110.(7)"),
    ("1.2, ring", "prose", "we implement the periodic boundary conditions by taking all polynomials modulo the relation uN = 1."),
    ("1.2, classes by the trace", "prose", "Periodic CQCA. When Tr(t) = 0 or 1 the CQCA has periodic behavior."),
    ("1.2, classes by the trace", "prose", "Fractal CQCA. If neither of these conditions hold"),
    ("1.2, Eq. (8)", "squashed", "t2=Tr(t)t+I,(8)"),
    ("1.2, the automaton, Eq. (20)", "squashed", "Tf(Xi)=Xi-1YiXi+1,Tf(Zi)=Xi.(20)"),
    ("1.2, Section 5.1", "prose", "5.1 Period of the CQCA"),
    ("1.2, Section 5.1", "prose", "The task is to determine the smallest L such that tL = I"),
    ("1.2, Section 5.1, the quoted phrase", "prose", "wildly fluctuating function of N"),
    ("1.2, Section 5.1, powers of two", "squashed", "whenN=2k,wehaveeitherL=2k=NorL=2k+2k-1=32N,asproveninAppendixD."),
    ("1.2, Table 1, caption", "prose", "Table 1: The period L as a function of the circumference N for the fractal CQCA Tf in Eq. (20)."),
    ("1.2, Table 1, caption", "prose", "In general, L appears to grow with an exponential envelope."),
    ("1.2, Appendix D", "prose", "D Period of fractal CQCA"),
    ("1.2, Appendix D, no general solution", "prose", "This is in general a difficult problem to solve"),
    ("1.2, Appendix D, Eq. (66)", "squashed", "γ:=Tr(t)=β+Xiαi(ui+u-i),(66)"),
    ("1.2, Appendix D, case of constant term 0", "squashed", "β=0,wehavet2k=I,showingL=2k=N."),
    ("1.2, Appendix D, case of constant term 1", "squashed", "β=1,wegett2k+2k-1=I,soL=2k+2k-1=32N."),
]


def run_needles(tag, P, S, needles):
    for where, form, needle in needles:
        if form == "prose":
            got = prose(needle) in P
        else:
            got = squash(needle) in S
        check('%s (board %s): "%s" found (%s)' % (tag, where, needle, form), got, True)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src_pdf, snb_pdf = sys.argv[1], sys.argv[2]
    out("facts3f_quotes_check.py")
    out("")
    out("S0. The files")
    for tag, path, want in (("SRC", src_pdf, MD5_SRC), ("SNB", snb_pdf, MD5_SNB)):
        pages, date, title = info_of(path)
        out("      recorded: %s  pages %s  CreationDate %s  Title field '%s'" % (tag, pages, date, title))
        same_file("%s: md5 of the PDF equals the file read on 30 November" % tag, md5(path), want)
    psrc, _, _ = info_of(src_pdf)
    psnb, _, _ = info_of(snb_pdf)
    check("page counts (SRC, SNB)", (psrc, psnb), ("17", "21"))

    # page furniture
    rs = raw_text(src_pdf)
    nums = [int(n) for n in re.findall(r"\x0c(\d+)\n", rs)]
    rs = re.sub(r"\x0c\d+\n", "", rs)
    check("SRC: page numbers removed from the text layer", nums, list(range(2, 18)))
    rn = raw_text(snb_pdf)
    foot = [int(n) for n in re.findall(r"Accepted in Quantum 2019-05-09, click title to verify (\d+)\n", rn)]
    rn = re.sub(r"Accepted in Quantum 2019-05-09, click title to verify \d+\n", "", rn)
    check("SNB: footer lines 'Accepted in Quantum 2019-05-09, click title to verify n' removed, n", foot, list(range(1, 22)))

    Ps, Ss = prose(rs), squash(rs)
    Pn, Sn = prose(rn), squash(rn)
    out("      recorded: characters of the prose form: SRC %d, SNB %d" % (len(Ps), len(Pn)))

    out("")
    out("S1. SRC, arXiv:2610.17137v1")
    run_needles("SRC", Ps, Ss, SRC_NEEDLES)
    m = re.search(r"For N = 2, \. \. \. , 10, the corresponding periods are ([0-9, and]+?), demonstrating", Ps)
    vals = [int(v) for v in re.findall(r"\d+", m.group(1))] if m else None
    check("SRC: the nine periods parsed from the caption of Fig. 2, N = 2 to 10", vals, [NINE[n] for n in range(2, 11)])
    check("SRC: the nine periods of the caption equal the dictionary QUOTED of facts1_ki_recurrence.py (file of 24 November)",
          dict(zip(range(2, 11), vals or [])), stored_dict("facts1_ki_recurrence.py"))
    check("SRC: number of occurrences of the words 'Table' or 'TABLE' in the text layer (the periods are given in a figure and its caption, in no table)",
          len(re.findall(r"\bTABLE\b|\bTable\b|\bTab\.", Ps)), 0)
    a = Ps.find("A. Exact recurrence in the Clifford regime")
    b = Ps.find("B. Periodic and aperiodic nonClifford regimes")
    sec = Ps[a:b] if 0 <= a < b else ""
    check("SRC: occurrences of 'FIG. 2.' (the caption) and of 'Fig. 2' in the paper and inside the subsection on the Clifford regime (two mentions, both in the subsection)",
          (Ps.count("FIG. 2."), Ps.count("Fig. 2"), sec.count("Fig. 2")), (1, 2, 2))
    labels = sorted(set(int(v) for v in re.findall(r"\((\d\d)\)", sec)))
    check("SRC: equation labels inside the subsection on the Clifford regime (the family, the Clifford condition, the definition; no formula in N)",
          labels, [32, 33, 34])
    out("      recorded: the subsection on the Clifford regime has %d characters in the prose form; 'Trec' occurs %d times in the paper, 'nrec' %d times"
        % (len(sec), Ps.count("Trec"), Ps.count("nrec")))
    check("SRC: the word 'formula' inside the subsection on the Clifford regime", sec.count("formula"), 0)

    out("")
    out("S2. SNB, arXiv:1806.08780v3")
    run_needles("SNB", Pn, Sn, SNB_NEEDLES)
    # Table 1, parsed from the raw text
    lines = rn.split("\n")
    table, rows = {}, 0
    try:
        i0 = lines.index("N L N L N L")
    except ValueError:
        i0 = -1
    if i0 >= 0:
        for line in lines[i0 + 1:]:
            if line.startswith("Table 1:"):
                break
            cells = line.split()
            if len(cells) == 6 and all(c.isdigit() for c in cells):
                rows += 1
                for k in (0, 2, 4):
                    table[int(cells[k])] = int(cells[k + 1])
    check("SNB Table 1: rows of six integers between the header 'N L N L N L' and the caption", rows, 8)
    check("SNB Table 1: the circumferences are the even numbers 2 to 48", sorted(table), list(range(2, 50, 2)))
    check("SNB Table 1: the 24 periods of the text layer equal the values read on the rendered page", table, TABLE1)
    check("SNB Table 1: the 24 periods of the text layer equal the dictionary QUOTED of facts3b_ring.py",
          table, stored_dict("facts3b_ring.py"))
    check("SNB Table 1: period 3N/2 at the circumferences N = 2, 4, 8, 16, 32", [table.get(n) for n in (2, 4, 8, 16, 32)], [3, 6, 12, 24, 48])
    check("SNB: the journal reference 'Quantum 3, 142' is printed in the arXiv PDF (it is not; the PDF says 'Accepted in Quantum 2019-05-09')",
          ("Quantum 3, 142" in Pn, "Accepted in Quantum 2019-05-09" in prose(raw_text(snb_pdf))), (False, True))

    out("")
    out("SUMMARY: %d PASS, %d WARN, %d FAIL" % (NPASS, NWARN, NFAIL))
    with open(os.path.join(HERE, "facts3f_quotes_check_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
