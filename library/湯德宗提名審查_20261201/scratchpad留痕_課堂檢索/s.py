import re,glob,sys
kw=r"政黨|黨派|超然|自處|立身|良心|獨立性|中立|政治壓力|政治立場|不選邊|品格|清廉|自我期許|執政|在野|民進黨|國民黨|馬英九|蔡英文|不畏|操守|風骨"
for f in sorted(glob.glob("1151/*/asr/*/*.corrected.srt")):
    t=open(f,encoding='utf8').read()
    for b in re.split(r"\n\n+",t):
        if re.search(kw,b):
            l=b.split("\n")
            print(f.split("/")[1],f.split("/")[3],l[1] if len(l)>1 else "", " ".join(l[2:])[:260])
