#!/usr/bin/env python3
"""
facts3i_quotes_check2.py   (quantum-emergence session, topic T3, 1 December 2026)

The statements that the T3 board takes from three further papers, against the text layer of the PDFs.

  SHG  arXiv:2210.10808v3, Sommers, Huse, Gullans, Crystalline Quantum Circuits: the definition of the
       recurrence time, its scaling by class, the self-dual kicked Ising class and its matrix, the
       formulas of Appendix C, the references.
  VT   arXiv:2502.10898v2, Vadali, Turner: the Jordan form of the path matrix over GF(2), the
       polynomials of the path, the cycle length of a matrix, what is credited to Sutner.
  RCB  arXiv:2511.17835v2, Romero, Chen, Ban, Kicked-Ising Quantum Battery: the model without
       longitudinal field, the stated periodicities, the monodromy.

Usage:  python3 -I facts3i_quotes_check2.py SHG.pdf VT.pdf RCB.pdf
The PDFs are data: keep them outside this folder and pass their paths.  Standard library only;
needs pdftotext and pdfinfo (poppler).

The comparison is made as in facts3f_quotes_check.py: text layer in reading order (pdftotext -raw);
form feeds and the page numbers next to them removed; two normal forms, "prose" (typographic
characters to ASCII, private-use glyphs and control characters dropped, a hyphen between two
letters dropped together with a line break after it, white space collapsed) and "squashed" (the
same replacements, all white space removed, hyphens kept, so a line-break hyphen stays where the
text layer has one).  Indices and exponents are flattened by the text layer ("2k" is 2^k, "ud" is
u^d).  The needles are written as the text layer gives them.

Check lines:  [PASS]/[WARN]/[FAIL] label: got X, expected Y (tol 0).  A WARN is issued only when a
PDF is not the file read on 1 December (other bytes, same text possible).
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NPASS = NFAIL = NWARN = 0
LINES = []

MD5 = {"SHG": "15a9b0c5c6c8051ad4e6d4e4b410ed47", "VT": "307b27ec6cd63ebce8c9c41538c6a55e", "RCB": "a600525f5269007afdb94dfe178e957e"}
PAGES = {"SHG": "40", "VT": "20", "RCB": "37"}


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


SHG_NEEDLES = [
    ("identity", "squashed", "arXiv:2210.10808v3[quant-ph]1Aug2023"),
    ("identity", "squashed", "CrystallineQuantumCircuitsGraceM.Sommers,1DavidA.Huse,1andMichaelJ.Gullans2"),
    ("definition, overview", "squashed", "themini-mumpowersuchthatMτ=1mod(um-1)uptoglobalshifts."),
    ("definition, overview", "prose", "repeats modulo signs and shifts after an interval that divides τ(m)"),
    ("periodic boundary conditions", "prose", "or m = L/a unit cells (with periodic boundary conditions) is denoted τ(m)"),
    ("two groups of classes", "squashed", "threeforwhichτ(m)≤3mforallm,andthreeforwhichτ(m)islinearinmform=2k,butgrowsmuchfasterforgenericm."),
    ("powers of two, earlier proofs", "prose", "has been proven for m = 2k in a = 1 CQCA over qubits [4, 70]"),
    ("the observed trend of the dense class", "prose", "A curious trend, left for the interested reader to ponder"),
    ("the observed trend of the dense class", "squashed", "thenτ(m)/2kiseither2p+2or2p-2forsomep,wherepisafunctionofjalone."),
    ("Fig. 3", "prose", "FIG. 3: Recurrence time τ(m) of the unitary, modulo signs and shifts"),
    ("definition, Section V A", "squashed", "suchthatMτ=ud1moduloum-1,forsomed∈Z."),
    ("glider class", "prose", "recurrence time τ(m) <= m on a system with periodic boundary conditions [70]".replace("<=", chr(0x2264))),
    ("fractal class", "prose", "the recurrence time for fractal CSCA is exponentially large for generic m"),
    ("bound at powers of two", "squashed", "τ(m)≤3m/2form=2k[70][86]."),
    ("good and poor scramblers", "squashed", "whereasτ(m)growssuperlinearlyform!=2kinthe"),
    ("self-dual kicked Ising class", "prose", "3. SDKI class"),
    ("self-dual kicked Ising class, Eq. (53)", "squashed", "UKI=e-ibPjXje-iPjJ(ZjZj+1+hjZj)(53)"),
    ("self-dual kicked Ising class", "prose", "Focusing on the Clifford point hj = h = π/4"),
    ("its matrix, credited to their Ref. [4]", "squashed", "whichasana=1automatonis[4]:MSDKI=u-1+u1u-1+1+u1.(59)"),
    ("its characteristic polynomial, Eq. (60)", "squashed", "(y)=(y2+(u+1+u-1)y+1)2=χSDKI(y)2(60)"),
    ("Appendix C, traceless glider class", "squashed", "fromwhichwededucetherecurrencetime:τ(m)=(mmmod2=02motherwise.(C10)"),
    ("Appendix C, empirical rule", "squashed", "Weempiricallyobservethatτ(m)=mmmod6=03m/2mmod2=0,mmod3!=02mmmod2=1,mmod3=03motherwise.(C15)"),
    ("kagome classes", "prose", "τ(m) is linear in m for m = 2k but grows superlinearly for generic m"),
    ("references", "prose", "Phys. Rev. X 8, 021013 (2018), arXiv:1705.08910."),
    ("references", "prose", "[70] D. T. Stephen, H. P. Nautrup, J. Bermejo-Vega, J. Eisert, and R. Raussendorf"),
    ("references", "prose", "phases of quantum matter, Quantum 3, 142 (2019), arXiv:1806.08780."),
    ("footnote on the bound with signs", "prose", "[86] Ref. [4] quotes a weaker upper bound of 12m, but this for the recurrence of U itself, not M, i.e. taking signs into account."),
]

VT_NEEDLES = [
    ("identity", "squashed", "arXiv:2502.10898v2[cs.FL]22Feb2026"),
    ("identity", "prose", "Equality of cycle lengths in one- and two-dimensional σ automata"),
    ("identity", "squashed", "AviVadali1,*,AriTurner2"),
    ("cycle length of a matrix", "prose", "Theorem 2.3. The cycle length of a matrix (with entries in Z2) is t2s where t is the least common multiple of the orders of the nonzero eigenvalues."),
    ("cycle length of a matrix", "prose", "such that m is the size of the largest Jordan block with a nonzero eigenvalue."),
    ("one block per eigenvalue, credited to Sutner", "prose", "The following theorem is proven in Ref. [17]: Theorem 3.1. Each eigenvalue λ of An has exactly 1 eigenvector, and thus corresponds to exactly one Jordan block"),
    ("the polynomials of the path", "squashed", "pi(λ)=λpi-1(λ)+pi-2(λ)(3)withinitialconditionsp0(λ)=1,p1(λ)=λ."),
    ("the two identities, credited to Sutner", "squashed", "Theorem3.2.p2i(λ)=(pi(λ)+pi-1(λ))2,p2i+1(λ)=λ(pi(λ))2Theserecursions(provenin[17])"),
    ("Jordan form of the path matrix", "squashed", "Theorem3.4.Ifn+1=2abwherebisodd,thenforeachnonzeroeigenvalueofAnthereisoneJordanblockwhosesizeis2a+1.Forthezeroeigenvalue,thereisoneblockwhosesizeis2a-1,unlessa=0."),
    ("eigenvalues", "squashed", "Theseeigenvaluesareαk+α-kwhereαb=1,and1≤k≤b-12."),
    ("cycle length of the path matrix", "squashed", "Corollary3.6.1.CL[An]=2a+1twheretistheleastcommonmultipleoftheordersoftheelementsαk+α-k"),
    ("the exponent", "prose", "Here sord2(b) is defined as the least j such that 2j = ±1 mod b (as in [12])"),
    ("references", "prose", "[7] Guan, P.-H. and He, Y. (1986). Exact results for deterministic cellular automata with additive rules."),
    ("references", "prose", "[12] Martin, O., Odlyzko, A. M., and Wolfram, S. (1984). Algebraic properties of cellular automata."),
    ("references", "prose", "[17] Sutner, K. (2000). σ-automata and Chebyshev-polynomials. Theoretical Computer Science, 230:49-73."),
]

RCB_NEEDLES = [
    ("identity", "squashed", "arXiv:2511.17835v2[quant-ph]28Jul2026"),
    ("identity", "prose", "Kicked-Ising Quantum Battery"),
    ("identity", "prose", "Xi Chen"),
    ("identity", "prose", "and Yue Ban"),
    ("model, Eq. (3)", "squashed", "HzzI=X⟨ij⟩Jijσziσzj,HzzK=NXi=1biσxi.(3)"),
    ("model, the cells", "squashed", "FortheHxx1(Hzz1)charger,cellsaretakenasσαi=σzi(σαi=σyi)."),
    ("model, no longitudinal field", "prose", "We consider the self-dual operator regime, Jij = J = π/4, bi = b = -π/4 [17]. The absence of longitudinal fields makes the model integrable"),
    ("model, both boundary conditions", "prose", "Both open and periodic boundary conditions"),
    ("model, Eq. (4)", "squashed", "U(1,0)=Texp-iZ10dtH(t)=e-iHKe-iHI.(4)"),
    ("Clifford automaton", "prose", "In the self-dual regime, Eq. (4) becomes a Clifford unitary, which renders the dynamics of a CQCA [18]"),
    ("periodicities, ring, second charger", "squashed", "FortheHzz1charger:•EvenN(periodicityU(m+N,0)=U(m,0)):samedynamicsastheodd-NcaseforHxx1.•OddN(periodicityU(m+4N,0)=U(m,0)):"),
    ("periodicities, open chain", "prose", "regardless of the parity of N, both chargers under OBC behave as their relatives under PBC with odd N."),
    ("monodromy", "prose", "returns every state or operator to itself up to a global phase and parity operator P"),
    ("monodromy", "prose", "we can see that the monodromy under OBC (PBC) is 2N (N)."),
    ("monodromy, the sign after 2N steps (needle added after the audit of the proofs)", "prose", "after 2N conjugations of the Floquet operator over every Majorana operator"),
    ("monodromy, the sign after 2N steps (needle added after the audit of the proofs)", "prose", "we obtain the exact same operator but with a minus sign."),
    ("references", "prose", "[18] D.-M. Schlingemann, H. Vogts, and R. F. Werner, J. Math. Phys. 49, 112104 (2008)."),
]


def run_needles(tag, P, S, needles):
    for where, form, needle in needles:
        got = (prose(needle) in P) if form == "prose" else (squash(needle) in S)
        check('%s (%s): "%s" found (%s)' % (tag, where, needle, form), got, True)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    paths = dict(zip(("SHG", "VT", "RCB"), sys.argv[1:4]))
    out("facts3i_quotes_check2.py")
    out("")
    out("S0. The files")
    P, S = {}, {}
    for tag in ("SHG", "VT", "RCB"):
        pages, date = info_of(paths[tag])
        t, n_ff = raw_text(paths[tag])
        P[tag], S[tag] = prose(t), squash(t)
        out("      recorded: %s  pages %s  CreationDate %s  form feeds %d  characters of the prose form %d" % (tag, pages, date, n_ff, len(P[tag])))
        same_file("%s: md5 of the PDF equals the file read on 1 December" % tag, md5(paths[tag]), MD5[tag])
        check("%s: number of pages" % tag, pages, PAGES[tag])

    out("")
    out("S1. SHG, arXiv:2210.10808v3")
    run_needles("SHG", P["SHG"], S["SHG"], SHG_NEEDLES)
    words = ("cyclotomic", "multiplicative order", "Fibonacci", "Chebyshev", "closed form", "closedform", "open boundary", "open chain")
    low = P["SHG"].lower()
    check("SHG: occurrences of the words %s (the paper has no formula through such objects and no open chain)" % (words,),
          [low.count(w.lower()) for w in words], [0] * len(words))
    check("SHG: occurrences of 'periodic boundary conditions' and of 'recurrence time'", (P["SHG"].count("periodic boundary conditions") > 0, P["SHG"].count("recurrence time") > 0), (True, True))
    i53, i59 = S["SHG"].find("(53)"), S["SHG"].find(".(59)")
    sec = S["SHG"][i53:i59] if 0 <= i53 < i59 else ""
    check("SHG: the string 'τ(m)' between Eq. (53) and Eq. (59), the passage that introduces the self-dual kicked Ising class (no period is given for it there)",
          sec.count("τ(m)"), 0)
    out("      recorded: 'τ(m)' occurs %d times in the paper; 'SDKI' %d times" % (S["SHG"].count("τ(m)"), S["SHG"].count("SDKI")))

    out("")
    out("S2. VT, arXiv:2502.10898v2")
    run_needles("VT", P["VT"], S["VT"], VT_NEEDLES)

    out("")
    out("S3. RCB, arXiv:2511.17835v2")
    run_needles("RCB", P["RCB"], S["RCB"], RCB_NEEDLES)
    c = (S["RCB"].count("EvenN(periodicityU(m+N,0)=U(m,0))"), S["RCB"].count("OddN(periodicityU(m+N,0)=U(m,0))"),
         S["RCB"].count("OddN(periodicityU(m+4N,0)=U(m,0))"), S["RCB"].count("periodicityU(m+2N,0)"))
    check("RCB: counts of the stated periodicities (even N with N: both chargers; odd N with N: first charger; odd N with 4N: second charger; none with 2N)", c, (2, 1, 1, 0))
    check("RCB: the journal reference 'Physical Review Letters 137' or '050404' is printed in the arXiv PDF (it is not; the PDF points to a supplement at link.aps.org)",
          ("Letters 137" in P["RCB"] or "050404" in P["RCB"], "link.aps.org/supplemental/10.1103/j35sxv5k" in P["RCB"] or "link.aps.org/ supplemental/10.1103/j35sxv5k" in P["RCB"]), (False, True))

    out("")
    out("SUMMARY: %d PASS, %d WARN, %d FAIL" % (NPASS, NWARN, NFAIL))
    with open(os.path.join(HERE, "facts3i_quotes_check2_out.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    return 1 if NFAIL else 0


if __name__ == "__main__":
    sys.exit(main())
