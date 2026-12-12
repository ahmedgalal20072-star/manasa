# -*- coding: utf-8 -*-
'''أصول الدين — الصف الثالث الإعدادي
n3: جدول متابعة الطالب (ص١٩٢-١٩٣) + صفحة باركود فيديوهات الشرح (ص١٩٥)
يُضاف إلى subject: prep3-namazeg.json'''
import json

OUT = '/downloads/gh-site/_build/subjects/prep3-namazeg.json'

def table(rows):
    h = ['<table style="width:100%;table-layout:fixed;border-collapse:collapse;margin:8px 0;font-size:13px">',
         '<thead><tr>'
         '<th style="border:1px solid #cfd8d3;padding:6px;background:#eef4f1;width:56%">م</th>'
         '<th style="border:1px solid #cfd8d3;padding:6px;background:#eef4f1;width:24%">الدرجة</th>'
         '<th style="border:1px solid #cfd8d3;padding:6px;background:#eef4f1;width:20%">التوقيع</th>'
         '</tr></thead><tbody>']
    for r in rows:
        h.append('<tr>'
                 '<td style="border:1px solid #cfd8d3;padding:6px;word-break:break-word">%s</td>'
                 '<td style="border:1px solid #cfd8d3;padding:8px">( &nbsp; ) من ( &nbsp; )</td>'
                 '<td style="border:1px solid #cfd8d3;padding:6px">&nbsp;</td>'
                 '</tr>' % r)
    h.append('</tbody></table>')
    return ''.join(h)

HEADER = 'الأزهر الشريف<br>منطقة: ...................<br>إدارة: ...................<br>معهد: ...................'

n3 = {
 "id": "n3",
 "title": "جدول متابعة الطالب",
 "pages": "١٩٢-١٩٣، ١٩٥",
 "sections": [
  {"h": "جدول متابعة الطالب — اختبارات الشهور", "raw": True,
   "p": HEADER + '<br><br><b>جدول متابعة الطالب</b>' + table(
       ['اختبار شهر أكتوبر', 'اختبار شهر نوفمبر', 'اختبار شهر ديسمبر', 'اختبار شهر يناير',
        'اختبار شهر فبراير', 'اختبار شهر مارس', 'اختبار شهر أبريل', 'اختبار شهر مايو'])},
  {"h": "جدول متابعة الطالب — التطبيقات", "raw": True,
   "p": HEADER + '<br><br><b>جدول متابعة الطالب</b>' + table(
       ['التطبيق الأول', 'التطبيق الثاني', 'التطبيق الثالث', 'التطبيق الرابع',
        'التطبيق الخامس', 'التطبيق السادس', 'التطبيق السابع'])},
  {"h": "ملاحظات", "raw": True,
   "p": '<div style="border-bottom:1px dotted #9aa9a3;height:26px"></div><div style="border-bottom:1px dotted #9aa9a3;height:26px"></div><div style="border-bottom:1px dotted #9aa9a3;height:26px"></div>'},
  {"h": "باركود فيديوهات الشرح (ص١٩٥)", "raw": True,
   "p": 'لعرض فيديوهات الشرح قم بعمل مسح لهذا الباركود.<br><span style="font-size:13px;color:#5a6b64">الباركود مطبوع في الكتاب صفحة ١٩٥، ولم يُنقل صوريًّا.</span>'},
 ],
 "summary": '''جدول متابعة الطالب المطبوع في آخر كتاب أصول الدين للصف الثالث الإعدادي: صفحة لمتابعة اختبارات الشهور (من أكتوبر إلى مايو) وصفحة لمتابعة التطبيقات السبعة، وفي كل صف خانة للدرجة ( ) من ( ) وخانة لتوقيع ولي الأمر، وأعلى الصفحتين بيانات الأزهر الشريف: المنطقة والإدارة والمعهد، ثم خانة ملاحظات. وتأتي بعدها صفحة ١٩٥ التي تحمل باركودًا لعرض فيديوهات الشرح.''',
 "notes": '''الجدولان منقولان من ص١٩٢ (اختبارات الشهور) وص١٩٣ (التطبيقات)، وكلاهما بصيغة واحدة في الكتاب: م / الدرجة ( ) من ( ) / توقيع ولي الأمر. صفحة ١٩٤ بيضاء، وصفحة ١٩٥ تحمل عبارة «لعرض فيديوهات الشرح قم بعمل مسح لهذا الباركود» وصورة الباركود، وقد أُشير إليها في قسم مستقل ولم تُنقل صورة الباركود. الصفحتان ليستا درسًا علميًّا، فوُضعتا في هذا القسم لا في وحدة دراسية.''',
 "questions": [],
}

data = json.load(open(OUT, encoding='utf-8'))
ids = {l['id']: l for l in data['lessons']}
ids[n3['id']] = n3
data['lessons'] = [ids[k] for k in sorted(ids, key=lambda x: int(x[1:]))]
json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lessons', len(data['lessons']))
