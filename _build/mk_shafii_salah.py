# -*- coding: utf-8 -*-
"""يبني دروس كتاب الصلاة (s1-s19) من ملف نقل صور الصفحات ويدمجها في subjects/prep1-fiqh-shafii.json."""
import json, re

NOTES = '/downloads/build/text/shafii-salah-notes.md'
OUT = '/downloads/gh-site/_build/subjects/prep1-fiqh-shafii.json'
AYAT = json.load(open('/downloads/build/text/ayat-salah.json', encoding='utf-8'))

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

QS = ('المناقشة والتدريبات',)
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
 ('s1', 'كتاب الصلاة — أهداف الباب', '٤٦',
  [('٤٦', ['أهداف تدريس كتاب الصلاة'], {'pre_title': 'كتاب الصلاة'})]),
 ('s2', 'باب في أحكام الصلاة', '٤٧-٥٠',
  [('٤٧', ['تعريف الصلاة:'], {}),
   ('٤٨', ['تاريخ فرضيتها:', 'حكمها:', 'دليلها:', 'حكمة مشروعيتها:'], {'pre_title': 'تابع تعريف الصلاة'}),
   ('٤٩', ['الصلوات المفروضة:'], {'keep_pre': False}),
   ('٥٠', ['شروط وجوب الصلاة', 'الصلوات المسنونة'], {'keep_post': False})]),
 ('s3', 'الصلوات المسنونة', '٥٠-٥١',
  [('٥٠', ['الصلوات المسنونة', 'أولًا: الصلوات التي تُسَنُّ فيها الجماعة:', 'ثانيًا: السنن التابعة للفرائض:'],
    {'keep_pre': False}),
   ('٥١', ['ثالثًا: النوافل المؤكدة المستقلة:', 'وهناك سنن أخرى منها:'], {'pre_title': 'تابع السنن التابعة للفرائض'})]),
 ('s4', 'شروط صحة الصلاة', '٥٢-٥٣',
  [('٥٢', ['شروط صحة الصلاة', 'الشرط: لغة:', 'ويشترط لأداء الصلاة وصحتها سبعة شروط:'], {}),
   ('٥٣', ['جواز ترك استقبال القبلة في الصلاة'], {'pre_title': 'تابع شروط صحة الصلاة', 'keep_post': False})]),
 ('s5', 'أركان الصلاة', '٥٣-٥٥',
  [('٥٣', ['أركان الصلاة'], {'keep_pre': False}),
   ('٥٤', [], {'pre_title': 'تابع أركان الصلاة'}),
   ('٥٥', ['سنن الصلاة قبل الدخول فيها'],
    {'pre_title': 'تابع أركان الصلاة (الركنان السابع عشر والثامن عشر)', 'keep_post': False})]),
 ('s6', 'سنن الصلاة قبل الدخول فيها', '٥٥',
  [('٥٥', ['سنن الصلاة قبل الدخول فيها', 'سنن الصلاة بعد الدخول فيها'],
    {'keep_pre': False, 'keep_post': False})]),
 ('s7', 'سنن الصلاة بعد الدخول فيها', '٥٥',
  [('٥٥', ['سنن الصلاة بعد الدخول فيها'], {'keep_pre': False})]),
 ('s8', 'هيئات الصلاة', '٥٧-٥٨',
  [('٥٧', ['هيئات الصلاة', 'وهيئات الصلاة خمس عشرة هيئة:'], {}),
   ('٥٨', [], {'pre_title': 'تابع هيئات الصلاة'})]),
 ('s9', 'ما تتخالف فيه المرأة الرجل في الصلاة', '٥٩',
  [('٥٩', ['ما تتخالف فيه المرأةُ الرجلَ في الصلاة', 'مبطلات الصلاة'], {'keep_post': False})]),
 ('s10', 'مبطلات الصلاة', '٥٩-٦٠',
  [('٥٩', ['مبطلات الصلاة'], {'keep_pre': False}),
   ('٦٠', ['حكم العجز عن القيام ونحوه في الصلاة'], {'pre_title': 'تابع مبطلات الصلاة', 'keep_post': False})]),
 ('s11', 'حكم العجز عن القيام ونحوه في الصلاة', '٦٠',
  [('٦٠', ['حكم العجز عن القيام ونحوه في الصلاة'], {'keep_pre': False})]),
 ('s12', 'فصل في سجود السهو', '٦٢-٦٣',
  [('٦٢', ['فصل في سجود السهو', 'حكمة مشروعية سجود السَّهو'], {}),
   ('٦٣', ['حكم سجود السَّهو', 'الأوقات التي تُكره فيها الصلاة'], {'keep_post': False})]),
 ('s13', 'الأوقات التي تُكره فيها الصلاة', '٦٣',
  [('٦٣', ['الأوقات التي تُكره فيها الصلاة'], {'keep_pre': False})]),
 ('s14', 'فصل في صلاة الجماعة', '٦٥-٦٦',
  [('٦٥', ['فصل في صلاة الجماعة', 'الأعذار المبيحة لترك صلاة الجماعة', 'حكم المسبوق'], {}),
   ('٦٦', ['الاقتداء بإمام تذاع صلاته بواسطة المذيع أو التلفاز'], {'pre_title': 'تابع حكم المسبوق'})]),
 ('s15', 'فصل في قصر الصلاة وجمعها', '٦٧-٦٩',
  [('٦٧', ['فصل في قصر الصلاة وجمعها', 'أولًا: قصر الصلاة:'], {}),
   ('٦٨', ['ثانيًا: جمع الصلاة', 'شروط جمع التقديم', 'شروط جمع التأخير'], {'pre_title': 'تابع قصر الصلاة'}),
   ('٦٩', ['الجمع بالمطر'], {'pre_title': 'تابع شروط جمع التأخير'})]),
 ('s16', 'فصل في صلاة الجمعة', '٧٠-٧٢',
  [('٧٠', ['فصل في صلاة الجمعة', 'عدد ركعاتها وحكمة مشروعيتها', 'شروط وجوبها', 'شروط صحتها'], {}),
   ('٧١', ['أركان الخطبتين', 'شروط الخطبتين', 'سنن الجمعة'], {'pre_title': 'تابع شروط صحتها'}),
   ('٧٢', [], {'pre_title': 'تابع سنن الجمعة'})]),
 ('s17', 'فصل في صلاة العيدين', '٧٣-٧٤',
  [('٧٣', ['فصل في صلاة العيدين', 'التكبير للعيدين'], {}),
   ('٧٤', ['صيغة التكبير'], {})]),
 ('s18', 'فصل في ما يتعلق بالميت', '٧٥-٧٧',
  [('٧٥', ['فصل في ما يتعلق بالميت', 'غسل الميت', 'تكفين الميت'], {}),
   ('٧٦', ['الصلاة على الميت', 'دفن الميت', 'البكاء على الميت'], {}),
   ('٧٧', ['التعزية', 'وقت التعزية:'], {'pre_title': 'تابع البكاء على الميت'})]),
 ('s19', 'نماذج من الأسئلة على كتاب الصلاة', '٧٨-٧٩',
  [('٧٨', [], {'pre_title': 'نماذج من الأسئلة على كتاب الصلاة'}),
   ('٧٩', [], {'pre_title': 'تابع نماذج الأسئلة'})]),
]

lessons = []
for lid, title, pgs, spec in LESSONS:
    secs = []
    for page, heads, opts in spec:
        secs.extend(split_sections(page, heads, opts))
    # افصل الهوامش المطبوعة داخل نص قسم إلى قسم مستقل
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

# استبدال الآيات الكاملة بالرسم العثماني من المصحف
FULL = {
 'ٱتْلُ مَآ أُوحِىَ إِلَيْكَ مِنَ ٱلْكِتَٰبِ وَأَقِمِ ٱلصَّلَوٰةَ ۖ إِنَّ ٱلصَّلَوٰةَ تَنْهَىٰ عَنِ ٱلْفَحْشَآءِ وَٱلْمُنكَرِ': 'ankabut45',
 'وَإِذَا ضَرَبْتُمْ فِي الْأَرْضِ فَلَيْسَ عَلَيْكُمْ جُنَاحٌ أَن تَقْصُرُوا مِنَ الصَّلَاةِ إِنْ خِفْتُمْ أَن يَفْتِنَكُمُ الَّذِينَ كَفَرُوا': 'nisaa101',
 'يَا أَيُّهَا الَّذِينَ آمَنُوا إِذَا نُودِيَ لِلصَّلَاةِ مِن يَوْمِ الْجُمُعَةِ فَاسْعَوْا إِلَى ذِكْرِ اللَّهِ وَذَرُوا الْبَيْعَ ذَلِكُمْ خَيْرٌ لَّكُمْ إِن كُنتُمْ تَعْلَمُونَ': 'jumuah9',
 'بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ': 'fatiha1',
}
found = set()
for l in lessons:
    for s in l['sections']:
        for inner, key in FULL.items():
            if inner in s['p']:
                s['p'] = s['p'].replace(inner, AYAT[key])
                found.add(key)

AY = re.compile('\uFDFC([^\uFDFD]*)\uFDFD')
for l in lessons:
    for s in l['sections']:
        if '\uFDFC' in s['p']:
            s['p'] = AY.sub(lambda m: '<span class="ayah">' + m.group(1) + '</span>', s['p'])

print('replaced full ayat:', sorted(found))
missing = [k for k in FULL.values() if k not in found]
print('NOT FOUND:', missing)

d = json.load(open(OUT, encoding='utf-8'))
d['lessons'] = [l for l in d['lessons'] if not re.fullmatch(r's\d+', l['id'])] + lessons
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total lessons', len(d['lessons']))
for l in lessons:
    print(l['id'], l['pages'], len(l['sections']), '|', ' // '.join(s['h'] for s in l['sections'])[:170])
