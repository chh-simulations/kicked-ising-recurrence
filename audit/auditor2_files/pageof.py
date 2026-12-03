import sys
t=open(sys.argv[1]).read().split('\f')
for key in sys.argv[2:]:
    print(key, [i+1 for i,p in enumerate(t) if key in p])
