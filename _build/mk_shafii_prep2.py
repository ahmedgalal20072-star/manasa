# -*- coding: utf-8 -*-
"""يبني دروس الفقه الشافعي للصف الثاني الإعدادي (معاملات m / أسرة u)
من ملف نقل صور الصفحات shafii-prep2-notes.md"""
import json, re, sys
sys.path.insert(0, '/downloads/gh-site/_build')
from prep2_meta import SUMMARY
try:
    from q_prep2 import QUESTIONS
except Exception as e:
    print('WARN q_prep2:', e)
    QUESTIONS = {}

NOTES = '/downloads/build/text/shafii-prep2-notes.md'
OUT = '/downloads/gh-site/_build/subjects/prep2-fiqh-shafii.json'
AYATF = '/downloads/build/text/ayat-prep2.json'

txt = open(NOTES, encoding='utf-8').read()
pages = {}
cur = None
order = []
for line in txt.split('\n'):
    m = re.match(r'^## ص (\S+) — (.*?)(?: \((?:منقول|أسئلة)[^)]*\))?$', line)
    if m:
        cur = m.group(1)
        pages[cur] = {'title': m.group(2).strip(), 'lines': []}
        order.append(cur)
    elif cur:
        pages[cur]['lines'].append(line)

QS = ('المناقشة والتدريبات', 'تطبيق عام', 'السؤال الأول:', 'السؤال الثاني:',
      'السؤال الثالث:', 'س١:', 'س٢:')
for k, v in pages.items():
    out = []
    for ln in v['lines']:
        s = ln.strip()
        if any(s.startswith(q) for q in QS):
            break
        if s.startswith('[للمراجعة'):
            continue
        if re.fullmatch(r'[\*\s]+', s):
            continue
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    v['lines'] = out


def clean(t):
    t = t.strip()
    t = re.sub(r'\n+', '<br>', t)
    t = re.sub(r'\s*<br>\s*', '<br>', t)
    return t.strip('<br>')


# ---------- كشف العناوين داخل الصفحة ----------
BADD = ('وقوله', 'وقال', 'قال', 'مثل', 'ومنه', 'كما', 'فإن', 'فلا', 'وإذا', 'ولو',
        'ولا', 'وما', 'ومن', 'وهو', 'وهي', 'وإن', 'إلا', 'فإذا', 'ثم', 'وكذا',
        'وقد', 'ومنها', 'ومما', 'فمن', 'وذلك', 'وقيل', 'ويسن', 'ويحرم', 'ويجب',
        'أي', 'أما', 'وذكر', 'وذهب', 'والدليل', 'ودليل', 'والأصل', 'ولفظ', 'وشرط')


def is_head(s):
    if not s.endswith(':'):
        return False
    if len(s) > 62:
        return False
    if '«' in s or '﴿' in s or '(' in s or '[[AYAH' in s:
        return False
    if any(s.startswith(b) for b in BADD):
        return False
    if s[0] in '٠١٢٣٤٥٦٧٨٩0123456789':
        return False
    return True


DROP = set(x.strip() for x in """
وفي نهاية دراستهم للمعاملات يُتوقَّع من الطالب أنْ:
البيوع على ثلاثة أقسام:
يشترط في العاقد (بائعًا أو مشتريًا) ما يلي:
يشترط في المعقود عليه ما يلي:
يُشترط لصحة عقد السلم ثمانية شروط:
أركان الرهن خمسة، وهي:
أركانه خمسة، وهي:
يُشْتَرَط لصحة هذه الشركة خمسة شروط:
ولا يجوز للوكيل وَكالةً مُطلقةً أن يبيع ويشتري إلَّا بثلاثة شروط:
وإنما تصحُّ إجارةُ ما ذُكِرَ إذا قُدِّرَت منافعُه بأحد أمرين:
وإنما يجب بذله بشروط:
إن أخذ الملتقط اللقطة، وجب عليه عند تَمَلُّكها ثلاثة أمور:
الأول: أن يَعْرِفَ فيها أربعة أشياء:
الرابع: ما يحتاج إلى نفقة كالحيوان؛ وهو نوعان:
وإنما تَجِب إجابة الدعوة لوليمة العُرس، وتُسَنُّ لغيرها بشروط:
وأربعة لا يقع طلاقهم:
شروط الإكراه الذي لا يقع فيه الطلاق ما يلي:
أما إذا طلَّق زوجته ثلاثًا بعد الدخول فلا تحلُّ له إلا بخمسة شروط:
شروط كل ركن:
وفي نهاية هذا الباب يُتَوَقَّع من الطالب أن:
""".strip().split('\n'))

ADD = {
    '٨': ['شروط صحة البيع'],
    '١٢': ['ما يكون فيه الرِّبا'],
    '١٣': ['شروط صحة بيع الربويات السابقة'],
    '٢٥': ['الرَّهن'],
    '٦٠': ['إحياء الموات'],
    '٧٢': ['النوع الثاني: من أنواع اللقطة'],
    '٨٢': ['شروط الوصي (تابع)'],
    '٩٨': ['تفويض المهر'],
    '١٠٠': ['الوَليمة'],
    '١٠٣': ['تكملة أركان الخلع'],
    '١٠٨': ['تكملة تعليق الطلاق'],
    '١١٢': ['شروط تحليل المطلَّقة ثلاثًا'],
    '٥': ['أهداف تدريس المعاملات'],
    '١٥': ['بيع الغَرَر', 'الخيار'],
    '٨٧': ['الخِطْبَة'],
    '٩٠': ['أحكام النكاح'],
    '٩٤': ['فصل في المحرَّمات من النساء'],
    '٩٧': ['الصَّداق'],
    '١٠٥': ['الطلاق'],
    '١١٠': ['الرَّجْعَة'],
    '٨٦': ['أهداف تدريس أحكام الأسرة'],
}


def heads_of(page):
    hs = []
    for ln in pages[page]['lines']:
        s = ln.strip()
        if s in DROP:
            continue
        if is_head(s):
            hs.append(s)
    lines = [l.strip() for l in pages[page]['lines']]
    for extra in ADD.get(page, []):
        if extra in hs or extra not in lines:
            continue
        if extra in ('أهداف تدريس المعاملات', 'أهداف تدريس أحكام الأسرة'):
            hs.insert(0, extra)
        else:
            hs.append(extra)
    hs.sort(key=lambda h: lines.index(h) if h in lines else 0)
    return hs


def split_sections(page, heads, opts):
    lines = pages[page]['lines']
    pre_title = opts.get('pre_title')
    if opts.get('from'):
        for i, ln in enumerate(lines):
            if ln.strip().startswith(opts['from']):
                lines = lines[i:]
                break
        else:
            raise SystemExit('MISSING FROM %r in %s' % (opts['from'], page))
    if opts.get('to'):
        for i, ln in enumerate(lines):
            if ln.strip().startswith(opts['to']):
                lines = lines[:i]
                break
        else:
            raise SystemExit('MISSING TO %r in %s' % (opts['to'], page))
    lines = list(lines)
    if not heads:
        return [{'h': pre_title, 'raw': True, 'p': clean('\n'.join(lines))}]
    idx = []
    for h in heads:
        found = rest = None
        for i, ln in enumerate(lines):
            s = ln.strip()
            if s == h:
                found, rest = i, ''
                break
            if s.startswith(h):
                found, rest = i, s[len(h):].strip()
                break
        if found is None:
            if opts.get('from') or opts.get('to'):
                continue
            raise SystemExit('MISSING HEADING %r in page %s' % (h, page))
        idx.append((found, h, rest))
    idx.sort()
    out = []
    pre = '\n'.join(lines[:idx[0][0]]).strip()
    if pre and opts.get('pre', True):
        out.append({'h': pre_title, 'raw': True, 'p': clean(pre)})
    for k, (i, h, rest) in enumerate(idx):
        end = idx[k + 1][0] if k + 1 < len(idx) else len(lines)
        seg = '\n'.join(([rest] if rest else []) + lines[i + 1:end]).strip()
        if not seg:
            continue
        out.append({'h': h.rstrip(':').strip(), 'raw': True, 'p': clean(seg)})
    return out


# (id, title, pages_label, [(page, opts)])
LESSONS = [
 # ==================== المعاملات ====================
 ('m1', 'أهداف تدريس المعاملات', '٥', [('٥', {})]),
 ('m2', 'البيع', '٧', [('٧', {'pre_title': 'كتاب أحكام البيع وغيره من المعاملات'})]),
 ('m3', 'أقسام البيوع', '٨', [('٨', {'pre_title': 'أقسام البيوع', 'to': 'شروط صحة البيع'})]),
 ('m4', 'شروط صحة البيع', '٨-١٠', [('٨', {'from': 'شروط صحة البيع', 'pre': False}), ('٩', {'pre_title': 'تابع شروط صحة البيع'}),
                                 ('١٠', {'pre_title': 'تابع شروط صحة البيع'})]),
 ('m5', 'الرِّبا', '١٢', [('١٢', {})]),
 ('m6', 'شروط صحة بيع الربويات السابقة', '١٣', [('١٣', {})]),
 ('m7', 'بيع الغَرَر', '١٥', [('١٥', {'pre_title': 'بيع الغَرَر', 'to': 'الخيار'})]),
 ('m8', 'الخيار', '١٥-١٦', [('١٥', {'pre_title': 'الخيار', 'from': 'الخيار', 'pre': False}), ('١٦', {})]),
 ('m9', 'السَّلَم', '١٨-٢١', [('١٨', {}), ('١٩', {'pre_title': 'تابع السَّلَم'}),
                             ('٢٠', {'pre_title': 'تابع السَّلَم'}),
                             ('٢١', {'pre_title': 'تابع السَّلَم'})]),
 ('m10', 'الرَّهن', '٢٥-٢٧', [('٢٥', {}), ('٢٦', {'pre_title': 'تابع الرَّهن'}),
                             ('٢٧', {'pre_title': 'تابع الرَّهن'})]),
 ('m11', 'الصُّلْح', '٢٩-٣٠', [('٢٩', {}), ('٣٠', {'pre_title': 'تابع الصُّلْح'})]),
 ('m12', 'الضَّمان', '٣٢-٣٣', [('٣٢', {}), ('٣٣', {'pre_title': 'تابع الضَّمان'})]),
 ('m13', 'ضمان الأبدان، ويُسمَّى كفالة', '٣٤', [('٣٤', {})]),
 ('m14', 'الشَّرِكة', '٣٧-٣٨', [('٣٧', {}), ('٣٨', {'pre_title': 'تابع الشَّرِكة'})]),
 ('m15', 'الوَكالة', '٤٠-٤١', [('٤٠', {}), ('٤١', {'pre_title': 'تابع الوَكالة'})]),
 ('m16', 'العارية', '٤٣-٤٤', [('٤٣', {}), ('٤٤', {'pre_title': 'تابع العارية'})]),
 ('m17', 'الغَصْب', '٤٦-٤٧', [('٤٦', {}), ('٤٧', {'pre_title': 'تابع الغَصْب'})]),
 ('m18', 'الشُّفعة', '٤٩-٥٠', [('٤٩', {}), ('٥٠', {'pre_title': 'تابع الشُّفعة'})]),
 ('m19', 'القِرَاض', '٥٢-٥٣', [('٥٢', {}), ('٥٣', {'pre_title': 'تابع القِرَاض'})]),
 ('m20', 'الإجارة', '٥٧-٥٨', [('٥٧', {}), ('٥٨', {'pre_title': 'تابع الإجارة'})]),
 ('m21', 'إحياء الموات', '٦٠', [('٦٠', {})]),
 ('m22', 'ما يتعلق بالماء من أحكام', '٦١', [('٦١', {})]),
 ('m23', 'الوَقْف', '٦٣-٦٤', [('٦٣', {}), ('٦٤', {'pre_title': 'تابع الوَقْف'})]),
 ('m24', 'الهبة', '٦٦-٦٧', [('٦٦', {}), ('٦٧', {'pre_title': 'تابع الهبة'})]),
 ('m25', 'اللُّقَطة', '٦٩-٧٢', [('٦٩', {}), ('٧٠', {'pre_title': 'تابع اللُّقَطة'}),
                             ('٧١', {'pre_title': 'تابع اللُّقَطة'}),
                             ('٧٢', {'pre_title': 'تابع اللُّقَطة'})]),
 ('m26', 'الوَديعة', '٧٤-٧٥', [('٧٤', {}), ('٧٥', {'pre_title': 'تابع الوَديعة'})]),
 ('m27', 'الوَصِيَّة', '٧٧-٧٩', [('٧٧', {}), ('٧٨', {'pre_title': 'تابع الوَصِيَّة'}),
                               ('٧٩', {'pre_title': 'تابع الوَصِيَّة'})]),
 ('m28', 'الإيصاء', '٨١-٨٢', [('٨١', {}), ('٨٢', {'pre_title': 'تابع الإيصاء'})]),
 # ==================== أحكام الأسرة ====================
 ('u1', 'أهداف تدريس أحكام الأسرة', '٨٦', [('٨٦', {})]),
 ('u2', 'الخِطْبَة', '٨٧-٨٨', [('٨٧', {}), ('٨٨', {'pre_title': 'تابع الخِطْبَة'})]),
 ('u3', 'أحكام النكاح', '٩٠-٩١', [('٩٠', {}), ('٩١', {'pre_title': 'تابع أحكام النكاح'})]),
 ('u4', 'أولياء النكاح', '٩٢', [('٩٢', {})]),
 ('u5', 'فصل في المُحَرَّمات من النساء', '٩٤-٩٥',
  [('٩٤', {}), ('٩٥', {'pre_title': 'تابع المُحَرَّمات من النساء'})]),
 ('u6', 'الصَّداق', '٩٧-٩٨', [('٩٧', {}), ('٩٨', {'pre_title': 'تابع الصَّداق'})]),
 ('u7', 'الوَليمة', '١٠٠', [('١٠٠', {})]),
 ('u8', 'الخُلْع', '١٠٢-١٠٣', [('١٠٢', {}), ('١٠٣', {'pre_title': 'تابع الخُلْع'})]),
 ('u9', 'الطلاق', '١٠٥-١٠٨', [('١٠٥', {}), ('١٠٦', {'pre_title': 'تابع الطلاق'}),
                             ('١٠٧', {'pre_title': 'تابع الطلاق'}),
                             ('١٠٨', {'pre_title': 'تابع الطلاق'})]),
 ('u10', 'الرَّجْعة', '١١٠-١١٢', [('١١٠', {}), ('١١١', {'pre_title': 'تابع الرَّجْعة'}),
                                ('١١٢', {'pre_title': 'تابع الرَّجْعة'})]),
]

lessons = []
for lid, title, pgs, spec in LESSONS:
    secs = []
    for page, opts in spec:
        o = dict(opts)
        o.setdefault('pre_title', title if page == spec[0][0] else 'تابع ' + title)
        secs.extend(split_sections(page, heads_of(page), o))
    # هوامش
    fixed = []
    for sec in secs:
        i = sec['p'].find('هوامش:')
        if i > 0:
            fixed.append({'h': sec['h'], 'raw': True, 'p': sec['p'][:i].rstrip('<br>').strip()})
            fixed.append({'h': 'هوامش', 'raw': True, 'p': sec['p'][i:]})
        else:
            fixed.append(sec)
    fixed = [x for x in fixed if x['p'].strip() != x['h'].strip()]
    secs = fixed
    hom = [s for s in secs if s['h'].startswith('هوامش')]
    secs = [s for s in secs if not s['h'].startswith('هوامش')]
    if hom:
        merged = ' '.join(h['p'].replace('هوامش:', '').strip() for h in hom)
        secs.append({'h': 'هوامش', 'raw': True, 'p': merged.strip()})
    lessons.append({'id': lid, 'title': title, 'pages': pgs, 'sections': secs,
                    'summary': SUMMARY.get(lid, ''), 'questions': QUESTIONS.get(lid, [])})

# ---------- الآيات ----------
AYAT = json.load(open(AYATF, encoding='utf-8'))
TOK = re.compile(r'\[\[AYAH ([^\]]+)\]\]')
missing = set()
for l in lessons:
    for s in l['sections']:
        def rep(m):
            k = m.group(1).strip()
            if k not in AYAT:
                missing.add(k)
                return m.group(0)
            return '\uFD3F' + AYAT[k] + '\uFD3E'
        s['p'] = TOK.sub(rep, s['p'])
if missing:
    raise SystemExit('MISSING AYAT: %s' % sorted(missing))

AY2 = re.compile('\uFD3F([^\uFD3E]*)\uFD3E')
for l in lessons:
    for s in l['sections']:
        if '\uFD3F' in s['p']:
            s['p'] = AY2.sub(lambda m: '<span class="ayah">' + m.group(1) + '</span>', s['p'])

try:
    d = json.load(open(OUT, encoding='utf-8'))
except Exception:
    d = {'lessons': []}
d['lessons'] = [l for l in d['lessons'] if not re.fullmatch(r'[mu]\d+', l['id'])] + lessons
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total lessons', len(d['lessons']))
for l in lessons:
    print(l['id'], l['pages'], len(l['sections']), len(l['questions']), '|',
          ' // '.join(s['h'] for s in l['sections'])[:200])
