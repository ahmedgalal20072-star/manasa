# -*- coding: utf-8 -*-
"""يبني curriculum.json: المقرر (أبواب/فصول/موضوعات) لكل مادة من دروس المنصة نفسها."""
import json, os, re

B = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(B, 'manifest.json'), encoding='utf-8'))

ORD = r'(?:الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر|الحادي عشر|الثاني عشر)'
HEAD = [
    ('كتاب', re.compile(r'^\s*كتاب\s+(.{2,60})')),
    ('باب', re.compile(r'^\s*باب\s+(.{2,60})')),
    ('فصل', re.compile(r'^\s*فصل\s+(?:في\s+)?(.{2,60})')),
    ('وحدة', re.compile(r'^\s*الوحدة\s*[::]?\s*(.{2,60})')),
    ('مبحث', re.compile(r'^\s*المبحث\s+(' + ORD + r')\s*[::]\s*(.{2,60})')),
    ('سورة', re.compile(r'^\s*سورة\s+([^\s:—]+)')),
    ('حديث', re.compile(r'^\s*الحديث\s+(' + ORD + r')')),
]

def clean(t):
    return re.sub(r'\s+', ' ', t).strip(' —-:')

def build_units(lessons, name=''):
    titles = [clean(l.get('title') or '') for l in lessons]
    is_tafsir = 'تفسير' in name
    is_hadith = 'حديث' in name
    units = []
    cur = None
    seen = set()
    for i, t in enumerate(titles):
        hit = None
        for kind, rx in HEAD:
            if kind == 'سورة' and not is_tafsir:
                continue
            if kind in ('حديث', 'مبحث') and not is_hadith:
                continue
            m = rx.match(t)
            if not m:
                continue
            if kind == 'فصل' and re.match(r'^\s*فصل\s+(?:في\s+)?(أحكام|ال)', t) is None:
                pass
            if kind == 'سورة':
                name = m.group(1)
                if name in seen:
                    continue
                seen.add(name)
                hit = ('سورة ' + name, 'السورة')
            elif kind == 'مبحث':
                hit = ('المبحث ' + m.group(1), 'المبحث')
            elif kind == 'حديث':
                hit = ('الحديث ' + m.group(1), 'الحديث')
            elif kind == 'وحدة':
                hit = ('الوحدة ' + clean(m.group(1)), 'الوحدة')
            elif kind == 'كتاب':
                hit = ('كتاب ' + clean(m.group(1)), 'الكتاب')
            elif kind == 'باب':
                hit = ('باب ' + clean(m.group(1)), 'الباب')
            else:
                hit = ('فصل ' + clean(m.group(1)), 'الفصل')
            break
        if hit:
            cur = {'t': hit[0], 'kind': hit[1], 'from': i, 'topics': [t]}
            units.append(cur)
        else:
            if cur is None:
                cur = {'t': 'مدخل الكتاب', 'kind': 'المدخل', 'from': i, 'topics': []}
                units.append(cur)
            cur['topics'].append(t)
    for u in units:
        u['n'] = len(u['topics'])
        u['topics'] = u['topics']
        del u['from']
    # لو التقسيم طلع وحدة واحدة بس أو وحدة شايلة أغلب الدروس، نعرض موضوعات مباشرة
    if len(units) < 2:
        return [], titles
    if max(u['n'] for u in units) > 0.6 * len(titles):
        return [], titles
    return units, titles

grades = []
tot_s = tot_l = tot_q = 0
for g in man['grades']:
    subs = []
    for s in man['subjects']:
        if s['g'] != g['id']:
            continue
        p = os.path.join(B, 'subjects', s['file'])
        if not os.path.exists(p):
            continue
        L = json.load(open(p, encoding='utf-8')).get('lessons', [])
        if not L:
            continue
        units, titles = build_units(L, s['name'])
        q = sum(len(l.get('questions') or []) for l in L)
        subs.append({'id': s['id'], 'name': s['name'], 'icon': s.get('icon', ''),
                     'n': len(L), 'q': q, 'units': units, 'topics': titles})
        tot_s += 1; tot_l += len(L); tot_q += q
        for c in s.get('cards') or []:
            p2 = os.path.join(B, 'subjects', c['file'])
            if not os.path.exists(p2):
                continue
            L2 = json.load(open(p2, encoding='utf-8')).get('lessons', [])
            u2, t2 = build_units(L2, c.get('name',''))
            q2 = sum(len(l.get('questions') or []) for l in L2)
            subs.append({'id': c['id'], 'name': c.get('name', ''), 'icon': c.get('icon', ''),
                         'n': len(L2), 'q': q2, 'units': u2, 'topics': t2, 'card': True})
            tot_s += 1; tot_l += len(L2); tot_q += q2
    grades.append({'id': g['id'], 'name': g['name'], 'stage': g['stage'], 'subjects': subs})

out = {'grades': grades, 'totals': {'subjects': tot_s, 'lessons': tot_l, 'questions': tot_q},
       'weeks': {'w1': 15, 'w2': 15}}
json.dump(out, open(os.path.join(B, 'curriculum.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('grades', len(grades), 'subjects', tot_s, 'lessons', tot_l, 'questions', tot_q)
for g in grades:
    for s in g['subjects']:
        print('  %-6s %-34s n=%-4d q=%-5d units=%d' % (g['id'], s['name'][:34], s['n'], s['q'], len(s['units'])))
