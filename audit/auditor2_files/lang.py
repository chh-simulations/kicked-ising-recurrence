import re,sys
L=open(sys.argv[1]).read().split('\n')
for i,l in enumerate(L,1):
    if l.startswith('%'): continue
    for m in re.finditer(r'(?:(?<=[.;:])\s+|^)(\$|\\\(|\(\w+\)\s*\$)',l):
        # sentence start (after . or start of line) with a math symbol
        prev = L[i-2].rstrip() if i>1 else ''
        if m.start()==0 and prev and not prev.endswith(('.', '}')) : continue
        print(i, l[max(0,m.start()-30):m.start()+60])
