import re,sys
def parse(path,section):
    txt=open(path).read()
    part=txt.split('\nSUPPLEMENT\n')[0 if section=='P' else 1]
    items=[]
    for m in re.finditer(r'^\s+old: (.*)\n\s+new: ?(.*)$',part,re.M):
        f=lambda s:s.replace(' \\n ','\n').replace(' \\n','\n').replace('\\n ','\n')
        items.append((f(m.group(1)),f(m.group(2))))
    return items
def apply(src,items,label):
    s=src
    for k,(o,n) in enumerate(items,1):
        c=s.count(o)
        if c!=1: print(label,k,'old occurs',c,'times:',o[:80].replace('\n','|'))
        s=s.replace(o,n,1)
    return s
base='/home/claude/qe_t3_audit5/input/'
d7=open(base+'T3_paper_d7.tex').read(); d8=open(base+'T3_paper_d8.tex').read(); d9=open(base+'T3_paper.tex').read()
i78=parse(base+'changes_d7_to_d8.txt','P'); i89=parse(base+'changes_d8_to_d9.txt','P')
print(len(i78),len(i89))
r8=apply(d7,i78,'d7->d8'); r9=apply(d8,i89,'d8->d9')
import difflib
for a,b,l in [(r8,d8,'d8'),(r9,d9,'d9')]:
    if a==b: print(l,'reconstructed exactly')
    else:
        print(l,'DIFFERS'); 
        for x in difflib.unified_diff(a.splitlines(),b.splitlines(),lineterm='',n=0): print(x[:300])
