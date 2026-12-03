import re,sys
def parse(fn):
    items=[];cur=None
    for line in open(fn,encoding='utf-8'):
        m2=re.match(r'^(\d+)\. (.*)$',line)
        if m2 and not line.startswith(' '):
            cur={'n':int(m2.group(1)),'k':re.search(r'\[(\d+) place',line)};items.append(cur)
        elif line.startswith('   old: '): cur['old']=line[8:].rstrip('\n').replace(' \\n ','\n')
        elif line.startswith('   new: '): cur['new']=line[8:].rstrip('\n').replace(' \\n ','\n')
    return items
def replay(src,chg,dst):
    t=open(src,encoding='utf-8').read();ok=True
    for it in parse(chg):
        o,nw=it['old'],it['new']
        # trailing ' \n ' at end of old/new lines (item 1)
        c=t.count(o)
        exp=int(it['k'].group(1)) if it['k'] else 1
        if c!=exp: print("item",it['n'],"count",c,"expected",exp); ok=False
        t=t.replace(o,nw)
    d=open(dst,encoding='utf-8').read()
    tl=t.splitlines();dl=d.splitlines()
    import difflib
    diffs=[l for l in difflib.unified_diff(tl,dl,lineterm='',n=0) if l[:1] in '+-' and not l.startswith(('+++','---'))]
    print(src,'->',dst,"remaining diff lines:",len(diffs));[print('  ',x[:160]) for x in diffs]
replay(sys.argv[1],sys.argv[2],sys.argv[3])
