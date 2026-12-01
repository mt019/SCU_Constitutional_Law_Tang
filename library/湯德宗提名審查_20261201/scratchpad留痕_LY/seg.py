import re,json
L=open('E1178362.txt',encoding='utf8').read().split('\n')
# page markers: line that is only digits (3 digits) 
pg=[None]*len(L);cur=None
for i in range(len(L)-1,-1,-1):
    s=L[i].strip()
    if re.fullmatch(r'\d{3}',s): cur=int(s)
    pg[i]=cur
spk=re.compile(r'^\s{0,2}(主席|[^\s：]{1,6}(委員|先生|女士|院長)[^\s：]{0,3})：')
segs=[];lastq=None;i=0
while i<len(L):
    m=spk.match(L[i])
    if m:
        name=m.group(1)
        j=i+1
        while j<len(L) and not spk.match(L[j]): j+=1
        if name.startswith('湯德宗'):
            segs.append(dict(start=i+1,end=j,page=pg[i],q=lastq,text='\n'.join(L[i:j])))
        elif name!='主席' and ('委員' in name): lastq=(name,i+1)
        i=j
    else: i+=1
json.dump(segs,open('segs.json','w'),ensure_ascii=False,indent=1)
for k,s in enumerate(segs): print(k,s['start'],s['page'],s['q'],len(s['text']))
