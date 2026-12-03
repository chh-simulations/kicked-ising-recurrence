# Language checks on the LaTeX source: sentences beginning with a symbol, forbidden words, dashes
import re
src=open('/home/claude/qe_t3_audit/T3_proofs.tex').read()
body=src.split(r'\begin{document}')[1]
body=re.sub(r'(?m)%.*$','',body)
out=[]
words=['hot','churning','parked','kin','practical teeth','does not move','genuinely','honestly','straightforward']
for w in words:
    for m in re.finditer(r'\b'+re.escape(w)+r'\b',body,flags=re.I):
        ln=src[:src.find(body)].count('\n')+body[:m.start()].count('\n')+1
        out.append(f"word '{w}' at line {ln}")
for m in re.finditer(r'---|—|–',body):
    out.append(f"dash at offset {m.start()}")
# sentence starts: after '. ' or ': ' newline or start of env, a '$' or '\(' ; also lines that start with $
lines=src.split('\n')
for i,l in enumerate(lines,1):
    for m in re.finditer(r'(?:(?<=\.\s)|(?<=\.\)\s)|^\s*|(?<=\\end\{proof\}\s)|(?<=\]\s))\$',l):
        if l.strip().startswith('%'): continue
        out.append(f"line {i}: sentence may begin with a symbol: ...{l[max(0,m.start()-30):m.start()+40]}...")
    for m in re.finditer(r'(\\begin\{(lem|thm|cor|rem|proof)\}(\[[^\]]*\])?\s*|\\emph\{[^}]*\}\s*|\(\w\)\s*|\\item\[[^\]]*\]\s*)\$',l):
        out.append(f"line {i}: block/item begins with a symbol: ...{l[m.start():m.end()+30]}...")
print("\n".join(out) if out else "none")
open('/home/claude/qe_t3_audit/audit_lang_out.txt','w').write("\n".join(out)+"\n")
