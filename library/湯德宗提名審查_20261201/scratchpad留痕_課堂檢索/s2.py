import re,glob,sys
kw=r"我(當|做|在|擔任|還在|那時).{0,6}大法官|我.{0,10}(不屬於|不加入|沒有加入|不是.{0,3}黨|黨籍|政治立場|獨立|良心|超然|不怕|不畏)|(法官|大法官|學者|老師).{0,8}(獨立|超然|不能.{0,4}政治|不應|不要.{0,4}政治)|超然|良心|黨籍|黨派|獨立審判|獨立行使"
for f in sorted(glob.glob("1151/*/asr/*/*.corrected.srt"))+sorted(glob.glob("notes/docs/1142/*/*逐字稿.md")):
    t=open(f,encoding='utf8').read()
    for b in re.split(r"\n\n+",t):
        if re.search(kw,b):
            print("##",f, " ".join(b.split("\n"))[:420])
