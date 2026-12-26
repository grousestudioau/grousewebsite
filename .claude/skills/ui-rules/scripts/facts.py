#!/usr/bin/env python3
# facts.py <before folder> <after folder> [page...]: what each built page lost or gained. Prices, dates, times, numbers, phones, emails, links, form fields and where forms go, title, description, structured data, picture alts, headings.
import sys, os, re, html, json
from html.parser import HTMLParser
A, B, only = sys.argv[1], sys.argv[2], sys.argv[3:]
SKIP = {'script','style','svg','noscript'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.t=[]; s.skip=0; s.links=[]; s.fields=[]; s.forms=[]; s.meta={}; s.title=''; s.intitle=False; s.ld=[]; s.inld=False; s.alts=[]; s.h=[]; s.inh=None; s.js=[]; s.injs=False; s.ids=set()
    def handle_starttag(s,t,a):
        d=dict(a)
        if d.get('id'): s.ids.add(d['id'])
        if t=='script' and 'ld+json' in (d.get('type') or ''): s.inld=True; s.ld.append('')
        elif t=='script' and not d.get('src'): s.injs=True; s.js.append('')
        if t in SKIP: s.skip+=1
        if t=='title': s.intitle=True
        if t=='meta' and (d.get('name') or d.get('property')): s.meta[d.get('name') or d.get('property')]=d.get('content','')
        if t=='link' and d.get('rel')=='canonical': s.meta['canonical']=d.get('href')
        if t=='a' and d.get('href'): s.links.append(d['href'])
        if t in('input','select','textarea'): s.fields.append((d.get('name') or d.get('id') or '?', t, d.get('type',''), 'required' in d))
        if t=='option': s.fields.append(('option', d.get('value',''), '', False))
        if t=='form': s.forms.append((d.get('action',''), d.get('data-endpoint',''), d.get('method','')))
        if t=='img' and d.get('alt'): s.alts.append(d['alt'])
        if t in('h1','h2','h3'): s.inh=t; s.h.append([t,''])
    def handle_endtag(s,t):
        if t in SKIP and s.skip: s.skip-=1
        if t=='script': s.inld=False; s.injs=False
        if t=='title': s.intitle=False
        if t==s.inh: s.inh=None
        if t in('p','div','li','td','th','h1','h2','h3','span','dt','dd','a','button','summary','label'): s.t.append(' ')
    def handle_data(s,d):
        if s.inld: s.ld[-1]+=d
        elif s.injs: s.js[-1]+=d
        elif s.intitle: s.title+=d
        elif not s.skip:
            s.t.append(d)
            if s.inh: s.h[-1][1]+=d
def read(f):
    p=P(); p.feed(open(f,encoding='utf8',errors='replace').read()); p.text=re.sub(r'\s+',' ',''.join(p.t)); return p
NUM=re.compile(r'\$\d[\d,.]*|\d{1,2}(?:[:.]\d\d)?\s?(?:am|pm)|\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*|\d+(?:[.,]\d+)*\s?%?|[\w.+-]+@[\w.-]+\w')
def nums(t):
    out={}
    for m in NUM.finditer(t): k=m.group(0).strip(' .,'); out[k]=out.get(k,0)+1
    return out
def ctx(t,k): i=t.find(k); return t[max(0,i-34):i+len(k)+26].strip()
pages=sorted({os.path.relpath(os.path.join(r,f),A) for r,_,fs in os.walk(A,followlinks=False) for f in fs if f.endswith('.html')} | {os.path.relpath(os.path.join(r,f),B) for r,_,fs in os.walk(B,followlinks=False) for f in fs if f.endswith('.html')})
same=0
for pg in pages:
    if only and not any(o in pg for o in only): continue
    fa,fb=os.path.join(A,pg),os.path.join(B,pg)
    if not os.path.exists(fb): print(f'\n## {pg}: PAGE GONE'); continue
    if not os.path.exists(fa): print(f'\n## {pg}: new page'); continue
    if open(fa,'rb').read()==open(fb,'rb').read(): same+=1; continue
    a,b=read(fa),read(fb); L=[]
    wa,wb=len(a.text.split()),len(b.text.split())
    na,nb=nums(a.text),nums(b.text); js=' '.join(b.js)
    for k in na:
        if k not in nb: L.append(f'  GONE {k!r}: "{ctx(a.text,k)}"' + ('  (still in the page script)' if k.strip('$') in js else ''))
    for k in nb:
        if k not in na: L.append(f'  NEW  {k!r}: "{ctx(b.text,k)}"')
    la,lb=set(a.links),set(b.links)
    for x in sorted(la-lb): L.append(f'  LINK GONE {x}')
    for x in sorted(lb-la): L.append(f'  LINK NEW  {x}')
    for x in lb:
        if x.startswith('#') and len(x)>1 and x[1:] not in b.ids: L.append(f'  DEAD LINK {x}')
    if a.fields!=b.fields:
        for x in a.fields:
            if x not in b.fields: L.append(f'  FIELD GONE {x}')
        for x in b.fields:
            if x not in a.fields: L.append(f'  FIELD NEW {x}')
    if a.forms!=b.forms: L.append(f'  FORMS {a.forms} -> {b.forms}')
    if a.title.strip()!=b.title.strip(): L.append(f'  TITLE {a.title.strip()!r} -> {b.title.strip()!r}')
    for k in sorted(set(a.meta)|set(b.meta)):
        if a.meta.get(k)!=b.meta.get(k): L.append(f'  META {k}: {str(a.meta.get(k))[:120]!r} -> {str(b.meta.get(k))[:120]!r}')
    if [re.sub(r'\s+','',x) for x in a.ld]!=[re.sub(r'\s+','',x) for x in b.ld]: L.append('  STRUCTURED DATA changed')
    if ''.join(a.js)!=''.join(b.js): L.append('  page script changed')
    ha,hb=[f'{t} {re.sub(chr(92)+"s+"," ",x).strip()}' for t,x in a.h],[f'{t} {re.sub(chr(92)+"s+"," ",x).strip()}' for t,x in b.h]
    for x in ha:
        if x not in hb: L.append(f'  HEADING GONE {x}')
    for x in hb:
        if x not in ha: L.append(f'  HEADING NEW  {x}')
    for x in set(a.alts)-set(b.alts): L.append(f'  ALT GONE {x[:80]}')
    print(f'\n## {pg}: words {wa} -> {wb} ({round((wb-wa)*100/max(wa,1))}%)'); print('\n'.join(L))
print(f'\n{same} pages byte for byte the same')
