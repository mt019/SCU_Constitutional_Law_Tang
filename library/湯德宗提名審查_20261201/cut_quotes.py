#!/usr/bin/python3 -I
"""從抽字檔切摘錄。用法：cut_quotes.py <txt> > 摘錄表列。
只刪版面換行與漢字間的版面空白，字句不動；頁碼取自頁底的頁碼行。"""
import re, sys, json
TXT = sys.argv[1]
L = open(TXT, encoding='utf8').read().split('\n')
mark = re.compile(r'^\s*(\d{3})(?=\s*$|立法院公報)')
pg = [None]*len(L); cur = None
for i in range(len(L)-1, -1, -1):
    m = mark.match(L[i])
    if m: cur = int(m.group(1))
    pg[i] = cur
hdr = re.compile(r'立法院公報\s+第 100 卷\s+第 50 期')
chars = []  # (ch, line)
for i, ln in enumerate(L):
    if mark.match(ln) and len(ln.strip()) == 3: continue
    s = ln
    s = re.sub(r'^\s*\d{3}(?=立法院公報)', '', s)
    s = hdr.sub('', s).replace('委員會紀錄', '', 1) if hdr.search(s) else s
    for ch in s: chars.append((ch, i))
# 去版面空白：與非 ASCII 字元相鄰的空白一律刪
out = []
for k, (ch, i) in enumerate(chars):
    if ch in ' 　\t':
        j = k-1
        while j >= 0 and chars[j][0] in ' 　\t': j -= 1
        n = k+1
        while n < len(chars) and chars[n][0] in ' 　\t': n += 1
        a = chars[j][0] if j >= 0 else ''
        b = chars[n][0] if n < len(chars) else ''
        if (a and ord(a) > 127) or (b and ord(b) > 127): continue
        if out and out[-1][0] == ' ': continue
    out.append((ch, i))
S = ''.join(c for c, _ in out)
def cut(start, end, after_line=0):
    a = None
    for k in range(len(S)):
        if S.startswith(start, k) and out[k][1] >= after_line:
            a = k; break
    if a is None: raise SystemExit('start not found: ' + start)
    b = S.find(end, a)
    if b < 0: raise SystemExit('end not found: ' + end)
    b += len(end)
    la, lb = out[a][1], out[b-1][1]
    pa, pb = pg[la], pg[lb]
    return S[a:b], pa, pb, la+1
if __name__ == '__main__':
    spec = json.load(open(sys.argv[2], encoding='utf8'))
    res = []
    for q in spec:
        t, pa, pb, ln = cut(q['start'], q['end'], q.get('after', 0))
        q.update(text=t, pa=pa, pb=pb, line=ln)
        res.append(q)
    json.dump(res, open(sys.argv[3], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for r in res: print(r['id'], r['pa'], r['pb'], r['line'], len(r['text']))
