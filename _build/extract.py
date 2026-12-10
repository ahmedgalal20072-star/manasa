import pymupdf, sys, re, json, os

LETTERS=set('ابتثجحخدذرزسشصضطظعغفقكلمنهويىءأإآؤئة')
TATWEEL='\u0640'

def fix(chars):
    buf=[]; i=0
    while i<len(chars):
        c=chars[i]; ch=c['c']; x0,y0,x1,y1=c['bbox']
        zero=abs(x1-x0)<0.05
        if zero and ch in LETTERS and i+1<len(chars) and chars[i+1]['c'] in LETTERS:
            buf.append(chars[i+1]['c']); buf.append(ch); i+=2; continue
        buf.append(ch); i+=1
    return ''.join(buf)

def page_lines(doc,pno):
    out=[]
    for b in doc[pno].get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            chars=[c for s in l['spans'] for c in s['chars']]
            if not chars: continue
            y0=min(c['bbox'][1] for c in chars); x1=max(c['bbox'][2] for c in chars)
            size=max(c['bbox'][3]-c['bbox'][1] for c in chars)
            fonts={s['font'] for s in l['spans']}
            out.append({'y':y0,'x1':x1,'size':size,'text':fix(chars).replace(TATWEEL,''),'fonts':fonts})
    out.sort(key=lambda l:(round(l['y']/6), -l['x1']))
    return out

def page_text(doc,pno,drop_headers=()):
    lines=[]
    for l in page_lines(doc,pno):
        t=l['text'].strip()
        if not t: continue
        if re.fullmatch(r'[0-9\u0660-\u0669]{1,3}', t): continue
        if t=='X' or t in drop_headers: continue
        lines.append(t)
    return '\n'.join(lines)

def dump(pdf, out, first, last, drop=()):
    doc=pymupdf.open(pdf)
    with open(out,'w',encoding='utf-8') as f:
        for p in range(first-1, min(last, doc.page_count)):
            f.write(f'\n===== p{p+1} =====\n')
            f.write(page_text(doc,p,drop)+'\n')
    print('wrote',out,os.path.getsize(out))

if __name__=='__main__':
    pdf,out,first,last=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    drop=tuple(sys.argv[5:])
    dump(pdf,out,first,last,drop)
