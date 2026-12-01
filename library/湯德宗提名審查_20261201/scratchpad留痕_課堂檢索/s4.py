import re,glob
kw=r"從政|入閣|政務官|婉拒|拒絕|推辭|出來選|不當官|當官|立委|不參加.{0,4}政治|學者.{0,10}(政治|從政|立場|角色)|知識分子|書生|立場.{0,6}(中立|客觀)|客觀中立|價值中立|說真話|說實話|講真話"
for f in sorted(glob.glob("1151/*/asr/*/*.corrected.srt")):
    t=open(f,encoding='utf8').read()
    for b in re.split(r"\n\n+",t):
        if re.search(kw,b) and re.search(r"我",b):
            l=b.split("\n"); print("##",f.split("/")[1],f.split("/")[3],l[0],l[1][:12]," ".join(l[2:])[:240])
