# W13 引文表：自 Teile/[1-8]0_*.tex 抽出英文原句與其後〔中譯〕，依英文分組，存 tools/quotes.tsv。
# 同一英文句有兩種以上中譯者印出，合稿時統一。用法：python3 -I tools/extract_quotes.py（於書目錄下執行）
import re
from pathlib import Path
from collections import defaultdict

R = Path(__file__).resolve().parent.parent
IX = re.compile(r'\\ix\{[^}]*\}\{[^}]*\}')
CITE = re.compile(r'\\footcites?(?:\[[^\]]*\]|\{[^}]*\})+')
# 「英文」〔中譯〕、“英文”〔中譯〕、‘英文’〔中譯〕，或 \noindent 引文段後接〔〕
PAIR = re.compile(r'[「“‘"]([^」”’"]*[A-Za-z][^」”’"]*)[」”’"][^〔「」]{0,40}?〔([^〕]+)〕')


def norm(t):
    return re.sub(r'\s+', ' ', t).strip()


groups = defaultdict(list)
for f in sorted((R / 'Teile').glob('[1-8]0_*.tex')):
    lines = [l for l in f.read_text(encoding='utf-8').split('\n') if not l.lstrip().startswith('%')]
    txt = CITE.sub('', IX.sub('', '\n'.join(lines)))
    txt = re.sub(r'\s*\n\s*', ' ', txt)
    for m in PAIR.finditer(txt):
        en, zh = norm(m.group(1)), norm(m.group(2))
        if len(re.findall(r'[A-Za-z]', en)) < 4:
            continue
        groups[en.lower().rstrip('.,;:')].append((f.stem, en, zh))

out = ['原句\t中譯\t所在部\t譯法數']
conflicts = 0
for key, rows in sorted(groups.items()):
    zhs = sorted({z for _, _, z in rows})
    if len(zhs) > 1:
        conflicts += 1
        print('一句多譯：', rows[0][1][:80])
        for z in zhs:
            print('   〔' + z + '〕', '／'.join(sorted({p for p, _, zz in rows if zz == z})))
    for z in zhs:
        out.append('\t'.join([rows[0][1], z, ','.join(sorted({p for p, _, zz in rows if zz == z})), str(len(zhs))]))
(R / 'tools/quotes.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(f'引文 {len(groups)} 句，一句多譯 {conflicts} 句；寫入 tools/quotes.tsv')
