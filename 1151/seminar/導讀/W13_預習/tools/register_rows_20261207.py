# W13 譯名表與 Register（works=W13）登錄。寫法照 W12 tools/register_rows_20261130.py。
# 類號依翻譯倉 Skripte/build_index.py 之 CLASSES。既有條目只加 works=W13，譯名不同者印出待決。
from pathlib import Path
REG = Path('/Users/iw/Documents/NTU/1142/Translation/Register')
W = Path('/Users/iw/Documents/NTU/SCU_Constitutional_Law_Tang/1151/seminar/導讀/W13_預習')
WK = 'W13'
# en | zh | class | note
T = '''counter-majoritarian difficulty|對抗多數的難題|04|Friedman 拼作 countermajoritarian；不寫抗多數、反多數決
judicial review|違憲審查|04|
judicial supremacy|司法至上|04|
popular constitutionalism|人民憲政主義|04|
majoritarianism|多數決主義|01|Friedman I.A 之定義；majoritarian 作「多數決的」
substance majoritarianism|實體多數決主義|01|Friedman 589–590：以來源（sources）與結果（results）二者衡量
process majoritarianism|程序多數決主義|01|Friedman 589、609
majority will|多數意志|01|majority sentiment 作「多數民意」
deviant institution|脫軌制度|04|Bickel 語，照 Register 既有譯名
electoral accountability|選舉課責|02|Friedman II.B.1
constituency|選民群體|01|constituency representation 作「選民群體之代表」；Friedman 654「numerous constituencies」
judicial finality|司法終局性|04|finality 單用作「終局性」
spaciousness|寬廣性|03|spacious（憲法文本）作「寬廣」
dynamism|動態性|03|dynamic 作「動態的」
dialogue|對話|04|dialogic 作「對話的」「對話式」
dialogic theory|對話理論|04|課綱第 13 週標題 Dialogue theory
checks and balances|制衡|03|
Framers' Constitution|制憲者之憲法|03|Friedman II.A
public opinion|公眾意見|01|W11 既用
cosmopolitan legal order|世界主義法秩序|03|Stone Sweet、Ryan 之 CLO；首見附縮寫
trustee court|受託法院|07|trusteeship 作「受託地位」
dialogic constitutionalism|對話式憲政主義|03|Benhabib
dialogic cosmopolitanism|對話式世界主義|03|Benhabib 512–514
democratic iterations|民主迭代|01|Benhabib 508 註 12 自述之概念
circumstances of politics|政治的處境|02|W06 既用
reasonable disagreement|合理歧見|02|W11 既用
participatory majoritarianism|參與式多數決主義|01|Waldron 語，Benhabib 510 轉述
political constitutionalism|政治憲政主義|03|Bellamy
dignity of legislation|立法的尊嚴|01|Waldron 書名《立法的尊嚴》
elitist paternalism|菁英父權主義|02|Benhabib 509
contestatory democracy|抗辯式民主|01|Pettit 語；contestatory 作「抗辯式」
authorial democracy|作者式民主|01|editorial 作「編修式」；authorial／editorial power 作「作者權力／編修權力」
precommitment|預先承諾|03|
institutional guardrails|制度護欄|03|Benhabib 511
Universal Principle of Right|法權之普遍原則|03|Kant；縮寫 UPR
constituent power|制憲權|01|constitution-creating power 同譯
weak judicial review|弱式違憲審查|06|
strong judicial review|強式違憲審查|06|
proportionality analysis|比例原則分析|08|縮寫 PA
margin of appreciation|判斷餘地|06|課程問答既用
new commonwealth model|新大英國協模式|06|Benhabib 512 轉引
private autonomy / public autonomy|私人自主／公共自主|01|Habermas
popular sovereignty|人民主權|01|
'''
rows = [l.split('|') for l in T.strip().split('\n')]
GROUP = {'01': '民主理論', '02': '正當性與合理歧見', '03': '憲政主義與憲法之效力基礎', '04': '違憲審查權限之歸屬',
         '06': '審查制度之類型', '07': '法院之組織與功能', '08': '憲法解釋與司法自制'}


def load(n):
    t = (REG / n).read_text(encoding='utf-8').split('\n')
    if t[-1] == '':
        t.pop()
    h = t[0].split('\t')
    return h, [(x.split('\t') + [''] * len(h))[:len(h)] for x in t[1:]]


def save(n, h, b):
    (REG / n).write_text('\n'.join('\t'.join(r) for r in [h] + b) + '\n', encoding='utf-8')


def addw(r, i):
    w = [x for x in r[i].split(',') if x]
    if WK not in w:
        r[i] = ','.join(w + [WK])


h, b = load('terms.tsv'); I = {k: i for i, k in enumerate(h)}
byen = {r[I['en']].lower(): r for r in b if r[I['en']]}
byzh = {r[I['zh']]: r for r in b if r[I['zh']]}
out = ['原文\t中譯\t類\t備註']; new = []; old = []
for en, zh, cls, note in rows:
    r = byen.get(en.lower()) or byzh.get(zh)
    if r is not None:
        addw(r, I['works'])
        if not r[I['seminar']]:
            r[I['seminar']] = cls
        if r[I['zh']] != zh:
            print('既有譯名不同', en, r[I['zh']], zh)
        cls = r[I['seminar']]; old.append(zh)
    else:
        n = [''] * len(h); n[I['group']] = GROUP[cls]; n[I['en']] = en; n[I['zh']] = zh; n[I['patterns_en']] = '-'
        n[I['works']] = WK; n[I['seminar']] = cls; n[I['source']] = 'SCU 1151/seminar/導讀/W13_預習/tools/譯名表.tsv'
        if '／' in zh:
            n[I['patterns_zh']] = ';'.join(zh.split('／'))
        b.append(n); new.append(zh)
    out.append(f'{en}\t{zh}\t{cls}\t{note}')
save('terms.tsv', h, b)
(W / 'tools/譯名表.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')

h, b = load('names.tsv'); I = {k: i for i, k in enumerate(h)}
N = ('Friedman, Barry;Benhabib, Seyla;Bickel, Alexander M.;Ely, John Hart;Ackerman, Bruce A.;Dahl, Robert A.;'
     'Waldron, Jeremy;Bellamy, Richard;Stone Sweet, Alec;Ryan, Clare;Kant, Immanuel;Pettit, Philip;Habermas, Jürgen;'
     'Ferrara, Alessandro;Resnik, Judith;Freeman, Samuel;Nagel, Robert F.;Burt, Robert A.;Carter, Stephen L.;'
     'Michelman, Frank I.;Hand, Learned;Chemerinsky, Erwin;Thayer, James').split(';')
newn = []
for s in N:
    sur, giv = s.split(', ')
    r = next((x for x in b if x[0] == s), None) or next(
        (x for x in b if x[0].split(', ')[0] == sur and x[0].split(', ')[-1][:1] == giv[:1]), None)
    if r is not None:
        addw(r, I['works'])
    else:
        n = [''] * len(h); n[0] = s; n[1] = s; n[I['patterns_en']] = '-'; n[I['role']] = 'author'; n[I['works']] = WK
        b.append(n); newn.append(s)
save('names.tsv', h, b)

h, b = load('cases.tsv'); I = {k: i for i, k in enumerate(h)}
sc = next((r for r in b if r[I['parent']] == 'United States Supreme Court'), None)
newc = []
for k, full, yr in [('Marbury v.', 'Marbury v. Madison', 1803), ('Dred Scott', 'Dred Scott v. Sandford', 1857),
                    ('Lochner v.', 'Lochner v. New York', 1905), ('Brown v. Board', 'Brown v. Board of Education', 1954),
                    ('Roe v.', 'Roe v. Wade', 1973), ('Webster v.', 'Webster v. Reproductive Health Services', 1989),
                    ('Planned Parenthood', 'Planned Parenthood of Southeastern Pennsylvania v. Casey', 1992)]:
    hit = [r for r in b if r[I['kind']] == 'case' and r[I['display']].startswith(k)]
    if hit:
        addw(hit[0], I['works'])
    else:
        n = [''] * len(h); n[I['kind']] = 'case'; n[I['jurisdiction']] = 'US'; n[I['display']] = f'{full}（{yr}）'
        n[I['patterns_en']] = '-'; n[I['works']] = WK
        if sc is not None:
            n[I['parent']] = sc[I['parent']]
        b.append(n); newc.append(full)
save('cases.tsv', h, b)
print('terms 既有', len(old), '新增', len(new), new)
print('names 新增', newn)
print('cases 新增', newc)
