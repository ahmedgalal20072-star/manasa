import json,re,os,sys
B=os.path.dirname(os.path.abspath(__file__))
man=json.load(open(os.path.join(B,'manifest.json'),encoding='utf-8'))
SHELL='/downloads/build/shell.html'
OUT='/downloads/gh-site/v2/index.html'
grades=[{'id':g['id'],'name':g['name'],'stage':g['stage'],'on':False} for g in man['grades']]
subs=[]
for s in man['subjects']:
    p=os.path.join(B,'subjects',s['file'])
    lessons=[]
    if os.path.exists(p):
        lessons=json.load(open(p,encoding='utf-8')).get('lessons',[])
    if lessons:
        for g in grades:
            if g['id']==s['g']: g['on']=True
    subs.append({'id':s['id'],'name':s['name'],'icon':s['icon'],'g':s['g'],'lessons':lessons})
# قاعدة أحمد: التعريفات تتفصل أسطر — «لغةً» في سطر، و«اصطلاحًا/شرعًا» في سطر
DEF=re.compile(r'([.؛])\s*(وفي الاصطلاح|واصطلاحًا|واصطلاحا|واصطلاحاً|وفي الشرع|وشرعًا|وشرعا|وشرعاً|وفي اللغة|ولغةً|ولغة)\s*:')
def split_defs(t):
    if not isinstance(t,str): return t
    return DEF.sub(lambda m: m.group(1)+'<br>'+m.group(2)+':', t)
# قاعدة أحمد (١٠ ديسمبر): القوائم المرقّمة — الرقم ملزوق بنصه (مسافة غير قابلة للكسر)،
# البنود القصيرة في سطر واحد، الطويلة كل بند في سطر، ومن غير مقدمة قبل البنود.
NB='\u00a0'
MARK=re.compile(r'(^|[\s>])([\u0660-\u0669]{1,2})\s*[-\u2013)]\s*')
def fmt_lists(t,keep_lead=False):
    if not isinstance(t,str) or not t: return t
    spans=[]
    def keep(m):
        spans.append(m.group(0)); return '\x00%d\x00'%(len(spans)-1)
    masked=re.sub(r'<span class="ayah">.*?</span>',keep,t,flags=re.S)
    ms=list(MARK.finditer(masked))
    if len(ms)<2: return t
    items=[]
    for i,m in enumerate(ms):
        end=ms[i+1].start() if i+1<len(ms) else len(masked)
        items.append((m.group(2), masked[m.end():end].strip()))
    if any((not b) or (not re.search(r'[\u0600-\u06FF]',b)) for _,b in items): return t
    if any(len(b)>400 for _,b in items): return t
    prefix=masked[:ms[0].start(1)].strip()
    pieces=[n+'-'+NB+b for n,b in items]
    short = all(len(b)<=40 for _,b in items)
    body=(' ' if short else '<br>').join(pieces)
    out=body if (not prefix or (prefix.endswith(':') and not keep_lead)) else prefix+' '+body
    def back(m):
        return spans[int(m.group(1))]
    return re.sub(r'\x00(\d+)\x00',back,out)
def deep_lists(o):
    if isinstance(o,str): return fmt_lists(o)
    if isinstance(o,list): return [deep_lists(x) for x in o]
    if isinstance(o,dict): return {k:deep_lists(v) for k,v in o.items()}
    return o

for sub in subs:
    for L in sub['lessons']:
        L['summary']=fmt_lists(L.get('summary',''))
        for sec in L.get('sections',[]):
            if not sec.get('raw'):
                sec['p']=fmt_lists(sec.get('p',''), keep_lead=bool(sec.get('keep_lead')))
        for q in L.get('questions',[]):
            q['q']=fmt_lists(q.get('q',''))
            if isinstance(q.get('o'),list): q['o']=[fmt_lists(x) for x in q['o']]
for sub in subs:
    for L in sub['lessons']:
        L['summary']=split_defs(L.get('summary',''))
        for sec in L.get('sections',[]):
            sec['p']=split_defs(sec.get('p',''))
data={'grades':grades,'subjects':subs}
blob=json.dumps(data,ensure_ascii=False,separators=(',',':'))
src=open(SHELL,encoding='utf-8').read()
m=re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)',src,re.S)
out=src[:m.start(2)]+blob+src[m.end(2):]
open(OUT,'w',encoding='utf-8').write(out)
n=sum(len(s['lessons']) for s in subs)
q=sum(len(l.get('questions',[])) for s in subs for l in s['lessons'])
print('subjects',len(subs),'lessons',n,'questions',q,'bytes',len(out.encode()))
