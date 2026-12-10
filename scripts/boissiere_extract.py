"""Extract (headword, word, definition) links from the OCR text of Boissière's
Dictionnaire analogique (1862, archive.org fre_b1216405, *_hocr_searchtext.txt).

Usage: python3 boissiere_extract.py book.txt headwords.csv out.csv
headwords.csv needs a column 'Headword (FR)' (and 'English').
Method: find body entries ("Word, definition"), split them into runs wherever
the alphabetical order resets (each idea group is alphabetical), then label
each run with the headword that best matches its definitions plus any capitalised
heading just before it. Confidence: high / medium / low.
"""
import re,sys,csv,math,unicodedata
from collections import Counter
book,headcsv,outcsv=sys.argv[1:4]
txt=open(book,encoding='utf-8',errors='replace').read()
txt=re.sub(r"-\s*\n\s*(?=[a-zà-ÿ])","",txt)
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
H={r['Headword (FR)']:r.get('English','') for r in csv.DictReader(open(headcsv))}
# exact (accent-kept) lowercase match first; accent-stripped only when unambiguous
HX={h.lower():h for h in H}
_g={}
for h in H: _g.setdefault(norm(h),[]).append(h)
HN={k:v[0] for k,v in _g.items() if len(v)==1}
def head_of(tok):
    t=tok.lower()
    return HX.get(t) or HN.get(norm(t))
ent=re.compile(r"(?:(?<=\n)|(?<=[.;!?»] )|(?<=  ))[^A-Za-zÀ-ÿ\n]{0,6}?(?:([1-9])\s+)?([A-ZÀ-Ý][a-zà-ÿœ'\-]{2,}(?:\s\([a-zà-ÿ' ]{1,25}\))?)\s{0,2}[,:;]\s+(?!(?:sm|sf|v|a|adv|s|smpl|sfpl)\s?\.)(?=[a-zà-ÿ(«'\"])(.{0,160})")
E=[dict(pos=m.start(),word=re.sub(r"\s+"," ",m.group(2)),defn=re.sub(r"\s+"," ",m.group(3))) for m in ent.finditer(txt)]
runs,cur,prev=[],[],''
for e in E:
    k=norm(e['word'])
    if cur and (k[:2]<prev[:2] or e['pos']-cur[-1]['pos']>4000): runs.append(cur);cur=[]
    cur.append(e);prev=k
runs.append(cur); runs=[r for r in runs if len(r)>=4]
toks=lambda s:[h for h in (head_of(t) for t in re.findall(r"[A-Za-zÀ-ÿœ]{3,}",s)) if h]
df=Counter(); N=len(runs)
for r in runs: df.update({t for e in r for t in toks(e['defn']+' '+e['word'])})
CAP=re.compile(r"[A-ZÀ-Ý][A-ZÀ-Ý\-]{2,}")
rows,seen,pe=[],set(),0
for r in runs:
    gap=txt[max(pe,r[0]['pos']-400):r[0]['pos']]; pe=r[-1]['pos']
    capc=[h for h in (head_of(c) for c in CAP.findall(gap)) if h]
    sc=Counter()
    for e in r:
        for t in set(toks(e['defn']+' '+e['word'])):
            sc[t]+=math.log(N/df[t])
    for c in capc[-2:]: sc[c]+=8
    if not sc: continue
    lab,s=sc.most_common(1)[0]; h=lab
    conf='high' if s>=15 or (capc and capc[-1]==lab) else 'medium' if s>=8 else 'low'
    for e in r:
        if (h,norm(e['word'])) in seen: continue
        seen.add((h,norm(e['word'])))
        d=re.sub(r"\s+"," ",re.sub(r"[^\w\s,;:'()«»\-—.!?]","",e['defn'])).strip()[:140]
        rows.append([h,H[h],e['word'],d,conf])
rows.sort(key=lambda x:(norm(x[0]),norm(x[2])))
with open(outcsv,'w',newline='') as f:
    w=csv.writer(f); w.writerow(['Headword','Headword (EN)','Word','Definition (OCR, raw)','Group match']); w.writerows(rows)
print(f"{len(rows)} links across {len({x[0] for x in rows})} headwords")
