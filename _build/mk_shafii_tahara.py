# -*- coding: utf-8 -*-
"""يبني subjects/prep1-fiqh-shafii.json من ملف نقل كتاب الطهارة (صور الصفحات)."""
import json, re, os

NOTES = '/downloads/build/text/shafii-tahara-notes.md'
OUT = '/downloads/gh-site/_build/subjects/prep1-fiqh-shafii.json'

txt = open(NOTES, encoding='utf-8').read()
pages = {}
cur = None
for line in txt.split('\n'):
    m = re.match(r'^## ص (\S+) — (.*?)(?: \(منقول[^)]*\)| \(أسئلة[^)]*\))?$', line)
    if m:
        cur = m.group(1)
        pages[cur] = {'title': m.group(2).strip(), 'lines': []}
    elif cur:
        pages[cur]['lines'].append(line)

QS = ('المناقشة والتدريبات', 'المناقشة و التدريبات')
for k, v in pages.items():
    out = []
    for ln in v['lines']:
        if any(ln.strip().startswith(q) for q in QS):
            break
        out.append(ln)
    v['lines'] = out
    v['body'] = '\n'.join(out).strip()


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
        end = idx[k+1][0] if k+1 < len(idx) else len(lines)
        if k+1 == len(idx) and not opts.get('keep_post', True):
            end = i+1
        if not rest and end == i+1 and k+1 == len(idx) and not opts.get('keep_post', True):
            continue
        seg = '\n'.join(([rest] if rest else []) + lines[i+1:end]).strip()
        disp = (opts.get('rename') or {}).get(h, h)
        out.append({'h': disp.rstrip(':'), 'raw': True, 'p': clean(seg)})
    return out


LESSONS = [
 ('t1', 'كتاب الطهارة — أهداف الباب', '٧', [('٧', ['أهداف تدريس هذا الباب'], {'pre_title': 'كتاب الطَّهارة'})]),
 ('t2', 'باب أحكام الطهارة والمياه', '٨', [('٨', ['تعريف الطهارة:', 'معنى التعريف:', 'حكمة مشروعية الطهارة:'], {})]),
 ('t3', 'مقاصد الطهارة ووسائلها', '٩', [('٩', ['أولًا: مقاصد', 'ثانيًا: وسائل'], {'keep_post': False, 'rename': {'أولًا: مقاصد': 'أولًا: مقاصد الطهارة', 'ثانيًا: وسائل': 'ثانيًا: وسائل الطهارة'}})]),
 ('t4', 'المياه التي يجوز التطهر بها', '٩-١٠',
   [('٩', ['المياه التي يجوز التطهر بها'], {'keep_pre': False}),
    ('١٠', ['أقسام المياه باعتبار وصفها وحكمها'], {'keep_post': False, 'pre_title': 'تابع المياه التي يجوز التطهر بها'})]),
 ('t5', 'أقسام المياه باعتبار وصفها وحكمها', '١٠-١١',
   [('١٠', ['أقسام المياه باعتبار وصفها وحكمها'], {'keep_pre': False}),
    ('١١', [], {'pre_title': 'تابع أقسام المياه'})]),
 ('t6', 'فصل في بيان ما يَطْهُر بالدباغ من الجلود', '١٣',
   [('١٣', ['فصل في بيان ما يَحْرُم استعماله من الأواني وما يجوز'], {'keep_post': False})]),
 ('t7', 'فصل في بيان ما يَحْرُم استعماله من الأواني وما يجوز', '١٣-١٤',
   [('١٣', ['فصل في بيان ما يَحْرُم استعماله من الأواني وما يجوز'], {'keep_pre': False}), ('١٤', [], {})]),
 ('t8', 'فصل في السواك', '١٥-١٦',
   [('١٥', ['تعريفه:', 'حكمه:', 'المواضع التي يكون فيها السِّواك أشدُّ استحبابًا:'], {}),
    ('١٦', ['سننه:', 'فضائله:'], {})]),
 ('t9', 'المقصد الأول من مقاصد الطهارة: الوضوء', '١٩-٢٤',
   [('١٩', ['تعريفه:', 'حُكْمُه:', 'حِكْمَة مشروعيته:', 'شروط الوضوء'], {}),
    ('٢٠', ['الشروط الزائدة في حقِّ صاحب الضرورة:', 'فروض الوضوء'], {'pre_title': 'تابع شروط الوضوء'}),
    ('٢١', [], {'pre_title': 'تابع فروض الوضوء'}),
    ('٢٢', ['سنن الوضوء'], {}),
    ('٢٣', ['مكروهات الوضوء'], {'pre_title': 'تابع سنن الوضوء'}),
    ('٢٤', ['نواقض الوضوء', 'ما يَحْرُم على المُحْدِث فعله'], {'keep_post': False})]),
 ('t10', 'فصل في الاستنجاء', '٢٤-٢٥',
   [('٢٤', ['فصل في الاستنجاء'], {'keep_pre': False}),
    ('٢٥', ['حكمه:', 'ما يُسْتَنجَى به:', 'شروط الاستنجاء بالحجر'], {'keep_post': False})]),
 ('t11', 'آداب قضاء الحاجة', '٢٥-٢٦',
   [('٢٥', ['آداب قضاء الحاجة'], {'keep_pre': False}), ('٢٦', [], {'pre_title': 'تابع آداب قضاء الحاجة'})]),
 ('t12', 'المقصد الثاني من مقاصد الطهارة: الغسل', '٢٨-٣١',
   [('٢٨', ['تعريفه:', 'حكمه:', 'موجبات الغسل'], {'keep_pre': False}),
    ('٢٩', ['فرائض الغُسْل', 'سنن الغسل'], {}),
    ('٣٠', ['مكروهات الغسل', 'ما يحرم على الجنب'], {'pre_title': 'تابع سنن الغسل'}),
    ('٣١', ['الأغسال المسنونة'], {})]),
 ('t13', 'فصل في المسح على الخُفَّين', '٣٢-٣٣',
   [('٣٢', ['حكم المسح على الخُفَّين:', 'حكمة مشروعيته:', 'شروط المسح على الخُفَّين:'], {}),
    ('٣٣', ['مدة المسح وبدايتها:', 'الواجب في المسح:', 'السنة في المسح:', 'مبطلات المسح:'], {})]),
 ('t14', 'المقصد الثالث من مقاصد الطهارة: التيمُّم', '٣٥-٣٧',
   [('٣٥', ['تعريفه:', 'حكمه:', 'دليله:', 'شروط التيمم'], {'keep_pre': False}),
    ('٣٦', ['فرائض التيمم', 'سنن التيمم'], {}),
    ('٣٧', ['مبطلات التيمم', 'حكم صاحب الجبائر'], {'pre_title': 'تابع سنن التيمم'})]),
 ('t15', 'المقصد الرابع من مقاصد الطهارة: إزالة النجاسة', '٣٩-٤٠',
   [('٣٩', ['تعريف النجاسة', 'حكم إزالتها:', 'أقسام النجاسة وكيفية الطهارة لكل قسم'], {'keep_pre': False}),
    ('٤٠', ['النجاسة المعفو عنها'], {'keep_post': False, 'pre_title': 'تابع أقسام النجاسة'})]),
 ('t16', 'فصل في أحكام الحيض والنفاس والاستحاضة', '٤٠-٤١',
   [('٤٠', ['فصل في أحكام الحيض والنفاس والاستحاضة', 'مدة الحيض:'], {'keep_pre': False}),
    ('٤١', ['مدة النفاس:', 'ما يحرم بالحيض والنفاس'], {'pre_title': 'تابع مدة الحيض'})]),
 ('t17', 'نماذج من الأسئلة على كتاب الطهارة', '٤٣-٤٥', []),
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
            pre = sec['p'][:i].rstrip('<br>').strip()
            post = sec['p'][i:]
            fixed.append({'h': sec['h'], 'raw': True, 'p': pre})
            fixed.append({'h': 'هوامش', 'raw': True, 'p': post})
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

d = {'lessons': lessons}
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lessons', len(lessons), 'sections', sum(len(l['sections']) for l in lessons))
for l in lessons:
    print(l['id'], l['pages'], len(l['sections']), '|', ' // '.join(s['h'] for s in l['sections'])[:160])
