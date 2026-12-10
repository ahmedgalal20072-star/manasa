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
