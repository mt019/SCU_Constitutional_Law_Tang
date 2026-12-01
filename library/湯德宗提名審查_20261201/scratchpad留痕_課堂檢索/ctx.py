import sys,re
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
t=open(f,encoding='utf8').read()
for blk in re.split(r"\n\n+",t):
    l=blk.split("\n")
    if l[0].strip().isdigit() and a<=int(l[0])<=b:
        print(l[0],l[1][:12]," ".join(l[2:]))
