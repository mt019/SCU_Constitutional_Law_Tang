import json,sys
Q=json.load(open('quotes2.json'))
rows=[]
for q in Q:
    pg=f"{q['pa']}" if q['pa']==q['pb'] else f"{q['pa']}-{q['pb']}"
    t=q['text'].replace('|','｜').strip()
    rows.append(f"| {q['id']} | {t} | 公報第 100 卷第 50 期（總 3902）頁 {pg} | 民國 100 年 6 月 9 日 | {q['ctx']}（{q['topic']}） |")
hdr=open('hdr.md',encoding='utf8').read().replace('NNN',str(len(Q)))
open('摘錄.draft.md','w',encoding='utf8').write(hdr+'\n'.join(rows)+'\n')
