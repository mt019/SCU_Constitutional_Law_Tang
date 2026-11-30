import csv, io
from pathlib import Path
REG=Path('/Users/iw/Documents/NTU/1142/Translation/Register')
W12=Path('/Users/iw/Documents/NTU/SCU_Constitutional_Law_Tang/1151/seminar/導讀/W12_預習')
# en | zh | class | note
T='''judicial review|違憲審查|04|限指法官所為者
constitutional review|憲法審查|04|Ghosh：依權利法案、由獨立機關為之；上位概念
counter-majoritarian difficulty|對抗多數的難題|04|新的疑慮寫「新的對抗多數的疑慮／難題」；不寫抗多數、反多數決
strong judicial review|強式違憲審查|06|Ghosh 單用 strong review 作「強式審查」
weak judicial review|弱式違憲審查|06|weak review 作「弱式審查」
Bill of Rights|權利法案|03|open-ended bill of rights 作「開放式權利法案」
guardian democracy|監護式民主|01|Goldstein
representative democracy|代議式民主|01|
Platonic Guardians|柏拉圖式的守護者|01|Hand 語
moral guardians|道德監護者|07|
extra-textualism|文本外解釋論|08|extra-textualist 作「文本外論者」
interpretivism / non-interpretivism|解釋主義／非解釋主義|08|
textualism|文本主義|08|
preservativism|文本持守論|08|preservatist、preservativist 兩拼並見
unwritten law|不成文法|03|
framers' intent|制憲者原意|08|original intent 作「原初意圖」
natural rights|自然權利|03|
popular sovereignty|人民主權|01|
substantive due process|實質正當程序|08|
moral reasoning|道德推理|08|
precedent|先例|08|
hyper-majority|超高度多數|03|與 supermajority「特別多數」分譯
supermajority|特別多數|06|
tacit consent|默示同意|02|
acquiescence|默許|02|
popular consent|人民同意|02|
dead hand|死者之手|03|
constitutional politics|憲法政治|03|
constitutional juries|憲法陪審團|06|
sortition|抽籤|06|random selection 作「隨機選任」
deliberative poll|審議式民調|09|
deliberative democracy|審議民主|01|
democratic credentials|民主正當性|02|democratic legitimacy 同譯
political equality|政治平等|01|
electoral democracy|選舉民主|01|
outcome-related considerations|結果面的考量|04|
process-related considerations|程序面的考量|04|
process-intrinsic|程序面內在價值|02|
process-instrumental|程序面工具性|02|
popular procedural legitimacy|民眾之程序正當性認同|02|
strong autonomy / weak autonomy|強自主／弱自主|01|
positive liberty|積極自由|01|
virtual representation|虛擬代表|01|
polarization|極化|09|
tyranny of the majority|多數暴政|01|
unwarranted elitism|無正當理由之菁英性|02|
Citizens' Court|公民法院|06|
social welfare rights|社會福利權|03|
override|推翻|06|abrogate 同譯
deference|尊重|08|
judicial activism|司法積極主義|08|
political feasibility|政治可行性|06|technical feasibility 作「技術可行性」
delegated legislation|委任立法|06|
'''
rows=[l.split('|') for l in T.strip().split('\n')]
def load(n):
    t=(REG/n).read_text(encoding='utf-8').split('\n')
    if t[-1]=='': t.pop()
    h=t[0].split('\t'); return h,[ (x.split('\t')+['']*len(h))[:len(h)] for x in t[1:]]
def save(n,h,b): (REG/n).write_text('\n'.join('\t'.join(r) for r in [h]+b)+'\n',encoding='utf-8')
def addw(r,i):
    w=[x for x in r[i].split(',') if x]
    if 'W12' not in w: r[i]=','.join(w+['W12'])
h,b=load('terms.tsv'); I={k:i for i,k in enumerate(h)}
byen={r[I['en']].lower():r for r in b}; byzh={r[I['zh']]:r for r in b}
GROUP={'01':'民主理論','02':'正當性與民主程序','03':'憲政主義與憲法之效力基礎','04':'違憲審查的類型與效力','06':'違憲審查的類型與效力','07':'法院之組織與功能','08':'憲法解釋與司法自制','09':'正當性與民主程序'}
existing=[]; new=[]
out=['原文\t中譯\t類\t備註']
sys_cls={'01':'01 民主理論'}
for en,zh,cls,note in rows:
    r=byen.get(en.lower()) or byzh.get(zh)
    if r is not None:
        addw(r,I['works'])
        if not r[I['seminar']]: r[I['seminar']]=cls
        if r[I['patterns_zh']]=='-': r[I['patterns_zh']]=''
        existing.append((en,r[I['en']],r[I['zh']]))
        if r[I['zh']]!=zh: print('既有譯名不同',en,r[I['zh']],zh)
        cls=r[I['seminar']]
    else:
        n=['']*len(h); n[I['group']]=GROUP[cls]; n[I['en']]=en; n[I['zh']]=zh; n[I['patterns_en']]='-'; n[I['works']]='W12'; n[I['seminar']]=cls; n[I['source']]='SCU 1151/seminar/導讀/W12_預習/tools/譯名表.tsv'
        if '／' in zh: n[I['patterns_zh']]=';'.join(zh.split('／'))
        b.append(n); new.append(zh)
    out.append(f'{en}\t{zh}\t{cls}\t{note}')
save('terms.tsv',h,b)
(W12/'tools/譯名表.tsv').write_text('\n'.join(out)+'\n',encoding='utf-8')
h,b=load('names.tsv'); I={k:i for i,k in enumerate(h)}
bys={r[0]:r for r in b}
N='''Waldron, Jeremy;Michelman, Frank I.;Eisgruber, Christopher L.;Dworkin, Ronald;Tushnet, Mark;Spector, Horacio;Held, David;Fishkin, James;Sunstein, Cass;Zurn, Christopher;Leib, Ethan;Burnheim, John;Somin, Ilya;Ewing, Keith D.;Hiebert, Janet;Thayer, James;Ely, John Hart;Bickel, Alexander M.;Rawls, John;Agresto, John;Barber, Sotirios A.;Berger, Raoul;Bobbitt, Philip;Brest, Paul;Carter, Lief;Cover, Robert;Dellinger, Walter;Fiss, Owen;Grey, Thomas;Hand, Learned;Jacobsohn, Gary;Jefferson, Thomas;Lincoln, Abraham;Marshall, John;Murphy, Walter;Patterson, Bennett;Perry, Michael;Story, Joseph;Wilson, James;Goldstein, Leslie F.;Ghosh, Eric'''.split(';')
for s in N:
    sur=s.split(',')[0]
    r=bys.get(s) or next((x for x in b if x[0]==s or (x[0].split(',')[0]==sur and x[0].split(', ')[-1][:1]==s.split(', ')[1][:1])),None)
    if r is not None: addw(r,I['works'])
    else:
        n=['']*len(h); n[0]=s; n[1]=s; n[I['patterns_en']]='-'; n[I['role']]='author'; n[I['works']]='W12'; b.append(n)
save('names.tsv',h,b)
h,b=load('cases.tsv'); I={k:i for i,k in enumerate(h)}
sc=next((r for r in b if r[I['parent']]=='United States Supreme Court' and 'Marbury' in r[I['display']]),None)
for k in ['Marbury v.','Dred Scott','Plessy v.','Lochner v.','Brown v. Board','Griswold v.','Eisenstadt','Roe v.']:
    hit=[r for r in b if r[I['kind']]=='case' and r[I['display']].startswith(k)]
    if hit: addw(hit[0],I['works'])
    else: print('cases 缺',k)
for name,yr in [('Fletcher v. Peck',1810),('Barron v. Baltimore',1833),('Slaughterhouse Cases',1873),('Bradwell v. Illinois',1873),('Minor v. Happersett',1875),('Hammer v. Dagenhart',1918),('Bailey v. Drexel Furniture',1922),('West Coast Hotel v. Parrish',1937),('United States v. Darby',1941),('Skinner v. Oklahoma',1942)]:
    n=['']*len(h); n[I['kind']]='case'; n[I['jurisdiction']]='US'; n[I['display']]=f'{name}（{yr}）'; n[I['patterns_en']]='-'; n[I['works']]='W12'
    if sc is not None: n[I['parent']]=sc[I['parent']]
    b.append(n)
save('cases.tsv',h,b)
print('terms existing',len(existing),'new',len(new)); print('sc parent', sc and sc[I['parent']])
