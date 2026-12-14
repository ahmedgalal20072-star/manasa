import json,re,os,sys
B=os.path.dirname(os.path.abspath(__file__))
man=json.load(open(os.path.join(B,'manifest.json'),encoding='utf-8'))
SHELL=os.path.join(B,'shell.html')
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
    ent={'id':s['id'],'name':s['name'],'icon':s['icon'],'g':s['g'],'lessons':lessons}
    _src=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else {}
    if _src.get('objectives'): ent['objectives']=_src['objectives']
    if _src.get('objLead'): ent['objLead']=_src['objLead']
    subs.append(ent)
    for c in s.get('cards') or []:
        p2=os.path.join(B,'subjects',c['file'])
        les2=json.load(open(p2,encoding='utf-8')).get('lessons',[]) if os.path.exists(p2) else []
        subs.append({'id':c['id'],'name':c['name'],'icon':c.get('icon',''),'g':s['g'],
                     'lessons':les2,'hidden':True,'parent':s['id']})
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
        end=ms[i+1].start(2) if i+1<len(ms) else len(masked)
        items.append((m.group(2), masked[m.end():end].strip()))
    if any((not b) or (not re.search(r'[\u0600-\u06FF]',b)) for _,b in items): return t
    if any(len(b)>400 for _,b in items): return t
    prefix=re.sub(r'(?:<br>\s*)+$','',masked[:ms[0].start(2)]).strip()
    pieces=[n+'-'+NB+b for n,b in items]
    short = all(len(b)<=40 for _,b in items)
    body=(' ' if short else '<br>').join(pieces)
    out=body if (not prefix or (prefix.endswith(':') and not keep_lead)) else prefix+' '+body
    out=re.sub(r'(?:<br>\s*){2,}','<br>',out)
    def back(m):
        return spans[int(m.group(1))]
    return re.sub(r'\x00(\d+)\x00',back,out)
def deep_lists(o):
    if isinstance(o,str): return fmt_lists(o)
    if isinstance(o,list): return [deep_lists(x) for x in o]
    if isinstance(o,dict): return {k:deep_lists(v) for k,v in o.items()}
    return o

# --- قواعد التنسيق العامة (قرارات أحمد ١٠ ديسمبر) ---
AR='\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669'
def fmt_verses(t):
    """ابيات الشعر: كل شطرين في سطر، و*** بين الشطرين، والتعريف بسطر لوحده."""
    if not isinstance(t,str) or '***' not in t or '&nbsp;***&nbsp;' in t: return t
    raw=[x.strip() for x in t.split('\n') if x.strip()]
    if not raw: return t
    m=re.match(r'^(.{0,80}?:)\s+(.+)$', raw[0])
    intro=''
    if m and re.match(r'^قال', m.group(1)):
        intro=m.group(1)+'<br>'; raw[0]=m.group(2)
    out=[]
    for line in raw:
        parts=[x.strip() for x in re.sub(r'\s+',' ',line).split(' *** ') if x.strip()]
        for k in range(0,len(parts),2):
            out.append(' &nbsp;***&nbsp; '.join(parts[k:k+2]))
    return intro+'<br>'.join(out)
def fmt_bullets(t):
    """النقط تتحول لأرقام عربية هندية."""
    if not isinstance(t,str) or '\u2022' not in t: return t
    n=[0]
    def rep(m):
        n[0]+=1
        return AR[n[0]]+'- '
    return re.sub(r'\u2022\s*', rep, t)
ORD={'\u0627\u0644\u0623\u0648\u0644':'\u0661','\u0627\u0644\u062b\u0627\u0646\u064a':'\u0662','\u0627\u0644\u062b\u0627\u0644\u062b':'\u0663','\u0627\u0644\u0631\u0627\u0628\u0639':'\u0664','\u0627\u0644\u062e\u0627\u0645\u0633':'\u0665'}
def fmt_ordinals(t):
    if not isinstance(t,str): return t
    if '\u0627\u0644\u062b\u0627\u0646\u064a' not in t or '\u0627\u0644\u0623\u0648\u0644' not in t: return t
    out=t
    for w,d in ORD.items():
        out=re.sub(r'(<br>\s*)?'+w+r'\s*:\s*', lambda m: (m.group(1) or '<br>')+d+'- ', out)
    return re.sub(r'^(?:<br>\s*)+','',out)
def fmt_bold(t):
    if not isinstance(t,str) or ':' not in t: return t
    parts=re.split(r'(<br\s*/?>)', t)
    out=[]
    for p in parts:
        if p.startswith('<br'): out.append(p); continue
        m=re.match(r'^([^<>:]{2,45}?)\s*:\s', p)
        if m:
            lab=m.group(1).strip()
            if len(lab.split())<=5 and not re.match(r'^(\u0642\u0627\u0644|\u0648\u0642\u0627\u0644|\u0642\u0648\u0644\u0647|\u064a\u0642\u0648\u0644|\u0623\u064a)', lab):
                out.append('<b>'+lab+'</b>: '+p[m.end():]); continue
        out.append(p)
    return ''.join(out)

for sub in subs:
    for L in sub['lessons']:
        L['summary']=fmt_lists(L.get('summary',''))
        for sec in L.get('sections',[]):
            if not sec.get('raw'):
                v=fmt_bullets(fmt_verses(sec.get('p','')))
                v=fmt_lists(v, keep_lead=bool(sec.get('keep_lead')))
                sec['p']=re.sub(r'(?:<br>\s*){2,}','<br>',fmt_bold(fmt_ordinals(v)))
                sec['p']=re.sub(r'^(?:<br>\s*)+','',sec['p'])
        for q in L.get('questions',[]):
            q['q']=fmt_lists(q.get('q',''))
            if isinstance(q.get('o'),list): q['o']=[fmt_lists(x) for x in q['o']]
for sub in subs:
    for L in sub['lessons']:
        L['summary']=split_defs(L.get('summary',''))
        for sec in L.get('sections',[]):
            sec['p']=split_defs(sec.get('p',''))
data={'grades':grades,'subjects':subs}
_cp=os.path.join(B,'curriculum.json')
if os.path.exists(_cp):
    data['curriculum']=json.load(open(_cp,encoding='utf-8'))
blob=json.dumps(data,ensure_ascii=False,separators=(',',':'))
src=open(SHELL,encoding='utf-8').read()
m=re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)',src,re.S)
out=src[:m.start(2)]+blob+src[m.end(2):]
open(OUT,'w',encoding='utf-8').write(out)
n=sum(len(s['lessons']) for s in subs)
q=sum(len(l.get('questions',[])) for s in subs for l in s['lessons'])
print('subjects',len(subs),'lessons',n,'questions',q,'bytes',len(out.encode()))
