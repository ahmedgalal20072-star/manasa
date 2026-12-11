# -*- coding: utf-8 -*-
"""يبني دروس كتاب الزكاة والصيام والحج والعمرة (z/r/h) من ملف نقل صور الصفحات
ويدمجها في subjects/prep1-fiqh-shafii.json."""
import json, re

NOTES = '/downloads/build/text/shafii-zakah-notes.md'
OUT = '/downloads/gh-site/_build/subjects/prep1-fiqh-shafii.json'
AYAT = json.load(open('/downloads/build/text/ayat-zakah.json', encoding='utf-8'))

txt = open(NOTES, encoding='utf-8').read()
pages = {}
cur = None
for line in txt.split('\n'):
    m = re.match(r'^## ص (\S+) — (.*?)(?: \((?:منقول|أسئلة)[^)]*\))?$', line)
    if m:
        cur = m.group(1)
        pages[cur] = {'title': m.group(2).strip(), 'lines': []}
    elif cur:
        pages[cur]['lines'].append(line)

QS = ('المناقشة والتدريبات', 'السؤال الأول:', 'السؤال الثاني:', 'السؤال الثالث:',
      'س١:', 'س٢:')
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
    v['lines'] = out


def clean(t):
    t = t.strip()
    t = re.sub(r'\n+', '<br>', t)
    t = re.sub(r'\s*<br>\s*', '<br>', t)
    return t.strip('<br>')


def printed_title(p):
    for ln in pages[p]['lines']:
        s = ln.strip()
        if s:
            return s.rstrip(':')
    return pages[p]['title']


def split_sections(page, heads, opts):
    lines = pages[page]['lines']
    pre_title = opts.get('pre_title') or printed_title(page)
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
            raise SystemExit('MISSING HEADING %r in page %s' % (h, page))
        idx.append((found, h, rest))
    out = []
    pre = '\n'.join(lines[:idx[0][0]]).strip()
    if pre and opts.get('keep_pre', True):
        out.append({'h': pre_title, 'raw': True, 'p': clean(pre)})
    for k, (i, h, rest) in enumerate(idx):
        end = idx[k + 1][0] if k + 1 < len(idx) else len(lines)
        if k + 1 == len(idx) and not opts.get('keep_post', True):
            end = i + 1
        if not rest and end == i + 1 and k + 1 == len(idx) and not opts.get('keep_post', True):
            continue
        seg = '\n'.join(([rest] if rest else []) + lines[i + 1:end]).strip()
        disp = (opts.get('rename') or {}).get(h, h)
        out.append({'h': disp.rstrip(':'), 'raw': True, 'p': clean(seg)})
    return out


LESSONS = [
 # ================= الزكاة =================
 ('z1', 'كتاب الزكاة — أهداف الباب', '٨١',
  [('٨١', ['اهداف تدريس كتاب الزُّكاة'], {'pre_title': 'كتاب الزُّكاة'})]),
 ('z2', 'الزَّكاة وأحكامها الشرعية', '٨٢',
  [('٨٢', ['تعريفها:', 'حكمها ودليلها:', 'حكمة مشروعيتها:'], {})]),
 ('z3', 'ما تجب فيه الزكاة', '٨٣',
  [('٨٣', ['ما تجب فيه الزكاة', 'زكاة المواشي'], {'keep_post': False})]),
 ('z4', 'زكاة المواشي', '٨٣-٨٤',
  [('٨٣', ['زكاة المواشي'], {'keep_pre': False}),
   ('٨٤', ['نصاب زكاة المواشي:', 'زكاة الأثمان'], {'pre_title': 'تابع زكاة المواشي', 'keep_post': False})]),
 ('z5', 'زكاة الأثمان', '٨٤-٨٥',
  [('٨٤', ['زكاة الأثمان', 'نصاب الذهب والفضة وما يجب فيهما:', '١ ـ نصاب الذهب:'],
    {'keep_pre': False}),
   ('٨٥', ['٢ ـ نصاب الفضة:', 'تنبيه:', 'زكاة الزُّروع والثِّمار'],
    {'pre_title': 'تابع نصاب الذهب', 'keep_post': False})]),
 ('z6', 'زكاة الزُّروع والثِّمار', '٨٥-٨٧',
  [('٨٥', ['زكاة الزُّروع والثِّمار'], {'keep_pre': False}),
   ('٨٦', ['وأما الثمار:', 'مقدار نصاب الزُّروع والثَّمار وما يجب فيها:'],
    {'pre_title': 'تابع شروط زكاة الزُّرُوع'}),
   ('٨٧', ['زكاة عروض التجارة'], {'pre_title': 'تابع مقدار الزكاة', 'keep_post': False})]),
 ('z7', 'زكاة عروض التجارة', '٨٧',
  [('٨٧', ['زكاة عروض التجارة', 'نصاب عروض التجارة:', 'فصل في زكاة الفطر'],
    {'keep_pre': False, 'keep_post': False})]),
 ('z8', 'فصل في زكاة الفطر', '٨٧-٨٨',
  [('٨٧', ['فصل في زكاة الفطر', 'المقدار الواجب إخراجه في زكاة الفطر:'],
    {'keep_pre': False, 'keep_post': False}),
   ('٨٨', ['فصل في قسم الصَّدقات على مستحقيها'],
    {'pre_title': 'تابع زكاة الفطر', 'keep_post': False})]),
 ('z9', 'فصل في قسم الصَّدقات على مستحقيها', '٨٨-٨٩',
  [('٨٨', ['فصل في قسم الصَّدقات على مستحقيها'], {'keep_pre': False}),
   ('٨٩', [], {'pre_title': 'تابع الأصناف الثمانية'})]),
 ('z10', 'نماذج من الأسئلة على كتاب الزكاة', '٩٠-٩١',
  [('٩٠', [], {'pre_title': 'نماذج من الأسئلة على كتاب الزكاة'}),
   ('٩١', [], {'pre_title': 'تابع نماذج الأسئلة'})]),
 # ================= الصيام =================
 ('r1', 'كتاب الصيام — أهداف الباب', '٩٢',
  [('٩٢', ['أهداف تدريس كتاب الصيام'], {'pre_title': 'كتاب الصِّيام'})]),
 ('r2', 'أحكام الصيام', '٩٣',
  [('٩٣', ['تعريفه:', 'حكمه:', 'دليله:', 'حكمة مشروعيته:'], {})]),
 ('r3', 'وقت وجوب صيام رمضان', '٩٤',
  [('٩٤', ['وقت وجوب صيام رمضان', 'شروط وجوب الصيام'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r4', 'شروط وجوب الصيام', '٩٤',
  [('٩٤', ['شروط وجوب الصيام', 'شروط صحة الصيام'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r5', 'شروط صحة الصيام', '٩٤-٩٥',
  [('٩٤', ['شروط صحة الصيام'], {'keep_pre': False}),
   ('٩٥', ['أركان الصيام'], {'pre_title': 'تابع شروط صحة الصيام', 'keep_post': False})]),
 ('r6', 'أركان الصيام', '٩٥',
  [('٩٥', ['أركان الصيام', 'تعيين النية في الفرض:', 'مبطِلات الصيام'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r7', 'مبطلات الصيام', '٩٥-٩٦',
  [('٩٥', ['مبطِلات الصيام'], {'keep_pre': False}),
   ('٩٦', ['مستحبَّات الصيام'], {'pre_title': 'تابع مبطِلات الصيام', 'keep_post': False})]),
 ('r8', 'مستحبات الصيام', '٩٦-٩٧',
  [('٩٦', ['مستحبَّات الصيام'], {'keep_pre': False}),
   ('٩٧', ['ما يحرم صومه من الأيام'], {'pre_title': 'تابع مستحبَّات الصيام', 'keep_post': False})]),
 ('r9', 'ما يحرم صومه من الأيام', '٩٧',
  [('٩٧', ['ما يحرم صومه من الأيام', 'صوم يوم الشك'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r10', 'صوم يوم الشك', '٩٧',
  [('٩٧', ['صوم يوم الشك', 'من تجب عليه الكفارة بفعل مبطل للصوم'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r11', 'من تجب عليه الكفارة بفعل مبطل للصوم', '٩٧-٩٨',
  [('٩٧', ['من تجب عليه الكفارة بفعل مبطل للصوم'], {'keep_pre': False}),
   ('٩٨', ['من مات قبل قضاء ما عليه من الصوم'],
    {'pre_title': 'تابع الكفارة', 'keep_post': False})]),
 ('r12', 'من مات قبل قضاء ما عليه من الصوم', '٩٨',
  [('٩٨', ['من مات قبل قضاء ما عليه من الصوم', 'حكم الشيخ الكبير والمريض'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r13', 'حكم الشيخ الكبير والمريض', '٩٨',
  [('٩٨', ['حكم الشيخ الكبير والمريض', 'الحامل والمرضع'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r14', 'الحامل والمرضع', '٩٨',
  [('٩٨', ['الحامل والمرضع'], {'keep_pre': False})]),
 ('r15', 'المريض والمسافر', '٩٩',
  [('٩٩', ['المريض والمسافر', 'صوم التطوع'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r16', 'صوم التطوع', '٩٩',
  [('٩٩', ['صوم التطوع', 'فصل في الاعتكاف'],
    {'keep_pre': False, 'keep_post': False})]),
 ('r17', 'فصل في الاعتكاف', '٩٩-١٠٠',
  [('٩٩', ['فصل في الاعتكاف'], {'keep_pre': False}),
   ('١٠٠', ['الأحكام التي تعتري الاعتكاف:', 'أركانه وشروطه:', 'مبطِلاته:'],
    {'pre_title': 'تابع الاعتكاف'})]),
 ('r18', 'نماذج من الأسئلة على كتاب الصيام', '١٠١',
  [('١٠١', [], {'pre_title': 'نماذج من الأسئلة على كتاب الصيام'})]),
 # ================= الحج والعمرة =================
 ('h1', 'كتاب الحج والعمرة — أهداف الباب', '١٠٢',
  [('١٠٢', ['أهداف تدريس كتاب الحج والعمرة'], {'pre_title': 'كتاب الحج والعمرة'})]),
 ('h2', 'أحكام الحج والعمرة', '١٠٣-١٠٤',
  [('١٠٣', ['تعريف الحجِّ، لغةً:', 'تعريف العمرة، لغةً:', 'حكمهما:', 'الدليل عليهما:',
            'حكمة مشروعيتهما:'], {}),
   ('١٠٤', ['شروط وجوبيهما:', 'فالركن:'], {'pre_title': 'تابع حكمة مشروعيتهما'})]),
 ('h3', 'أركان الحج', '١٠٥',
  [('١٠٥', ['أركان الحج'], {'keep_pre': False})]),
 ('h4', 'أركان العمرة', '١٠٦',
  [('١٠٦', ['أركان العمرة', 'واجبات الحج'], {'keep_pre': False, 'keep_post': False})]),
 ('h5', 'واجبات الحج', '١٠٦-١٠٧',
  [('١٠٦', ['واجبات الحج'], {'keep_pre': False}),
   ('١٠٧', ['واجبات العمرة'], {'pre_title': 'تابع واجبات الحج', 'keep_post': False})]),
 ('h6', 'واجبات العمرة', '١٠٧',
  [('١٠٧', ['واجبات العمرة', 'أوجه أداء الحج والعمرة'],
    {'keep_pre': False, 'keep_post': False})]),
 ('h7', 'أوجه أداء الحج والعمرة', '١٠٧-١٠٨',
  [('١٠٧', ['أوجه أداء الحج والعمرة'], {'keep_pre': False}),
   ('١٠٨', ['سنن الحج والعمرة'], {'pre_title': 'تابع أوجه أداء الحج والعمرة', 'keep_post': False})]),
 ('h8', 'سنن الحج والعمرة', '١٠٨-١٠٩',
  [('١٠٨', ['سنن الحج والعمرة'], {'keep_pre': False}),
   ('١٠٩', [], {'pre_title': 'تابع سنن الحج والعمرة'})]),
 ('h9', 'نماذج من الأسئلة على كتاب الحج والعمرة', '١١٠',
  [('١١٠', [], {'pre_title': 'نماذج من الأسئلة على كتاب الحج والعمرة'})]),
]

lessons = []
for lid, title, pgs, spec in LESSONS:
    secs = []
    for page, heads, opts in spec:
        secs.extend(split_sections(page, heads, opts))
    fixed = []
    for sec in secs:
        i = sec['p'].find('هوامش:')
        if i > 0:
            fixed.append({'h': sec['h'], 'raw': True, 'p': sec['p'][:i].rstrip('<br>').strip()})
            fixed.append({'h': 'هوامش', 'raw': True, 'p': sec['p'][i:]})
        else:
            fixed.append(sec)
    secs = fixed
    hom = [s for s in secs if s['h'].startswith('هوامش')]
    secs = [s for s in secs if not s['h'].startswith('هوامش')]
    if hom:
        merged = ' '.join(h['p'].replace('هوامش:', '').strip() for h in hom)
        secs.append({'h': 'هوامش', 'raw': True, 'p': merged.strip()})
    lessons.append({'id': lid, 'title': title, 'pages': pgs, 'sections': secs,
                    'summary': '', 'questions': []})

# ---- استبدال الآيات بالرسم العثماني ----
PARTIAL = {
 '2_187': 'وَلَا تُبَٰشِرُوهُنَّ وَأَنتُمْ عَٰكِفُونَ فِى ٱلْمَسَٰجِدِ',
 '3_97': 'وَلِلَّهِ عَلَى ٱلنَّاسِ حِجُّ ٱلْبَيْتِ مَنِ ٱسْتَطَاعَ إِلَيْهِ سَبِيلًۭا',
 '2_196': 'وَأَتِمُّوا۟ ٱلْحَجَّ وَٱلْعُمْرَةَ لِلَّهِ',
 '22_78': 'وَءَاتُوا۟ ٱلزَّكَوٰةَ',
}
TOKENS = {
 '[[AYAH 2:183]]': AYAT['2_183'],
 '[[AYAH 2:187-PART]]': PARTIAL['2_187'],
 '[[AYAH 3:97-PART]]': PARTIAL['3_97'],
 '[[AYAH 2:196-PART]]': PARTIAL['2_196'],
}


def norm(s):
    return re.sub('[\\u064B-\\u0652\\u0670\\u06D6-\\u06ED\\u0640\\s]', '', s)


AY = re.compile('\uFD3F([^\uFD3E]*)\uFD3E')
PREFIX = [('إنماالصدقات', '9_60'), ('وآتواالزكاة', '22_78'),
          ('خذمنأموالهم', '9_103')]
found = set()
for l in lessons:
    for s in l['sections']:
        for tok, rep in TOKENS.items():
            if tok in s['p']:
                s['p'] = s['p'].replace(tok, '\uFD3F' + rep + '\uFD3E')
                found.add(tok)

        def rep(m):
            inner = m.group(1)
            n = norm(inner)
            for pre, key in PREFIX:
                if n.startswith(pre):
                    found.add(key)
                    if key == '22_78':
                        return '\uFD3F' + PARTIAL['22_78'] + '\uFD3E'
                    return '\uFD3F' + AYAT[key].lstrip('\u06de ').strip() + '\uFD3E'
            return m.group(0)
        s['p'] = AY.sub(rep, s['p'])

AY2 = re.compile('\uFD3F([^\uFD3E]*)\uFD3E')
for l in lessons:
    for s in l['sections']:
        if '\uFD3F' in s['p']:
            s['p'] = AY2.sub(lambda m: '<span class="ayah">' + m.group(1) + '</span>', s['p'])

print('ayah keys found:', sorted(found))
print('tokens found:', sorted(k for k in TOKENS if k in found))

d = json.load(open(OUT, encoding='utf-8'))
d['lessons'] = [l for l in d['lessons'] if not re.fullmatch(r'[zrh]\d+', l['id'])] + lessons
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total lessons', len(d['lessons']))
for l in lessons:
    print(l['id'], l['pages'], len(l['sections']), '|',
          ' // '.join(s['h'] for s in l['sections'])[:190])
