# -*- coding: utf-8 -*-
import json,os
P='subjects/sec3-tawhid.json'
d={"id":"sec3-tawhid","name":"التوحيد","g":"sec3","lessons":[]} if not os.path.exists(P) else json.load(open(P,encoding='utf-8'))
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
o=lambda t:"<div style='line-height:2;margin-right:18px'>- "+t+"</div>"
cenT=lambda t:"<div style='text-align:center;color:#c2185b;font-weight:bold;font-size:1.15em;margin:10px 0'>"+t+"</div>"
sub=lambda t:"<div style='text-align:center;color:#c2185b;font-weight:bold;margin:10px 0'>"+t+"</div>"
body=(cenT("أهداف مقرر الصف الثالث الثانوي")
 +sub("يتوقع بعد دراسة هذا المقرر تحقيق ما يلي:")
 +o("١- يوضح الطالب المقصود بالسمعيات وطرق إثباتها، معدِّدًا قضاياها.")
 +o("٢- يتعرف طبيعة الملائكة، وأصنافهم، وصفاتهم، وحكم الإيمان بهم، مستدلًّا بالنقل والعقل على ذلك.")
 +o("٣- يفرق بين الجن والشياطين، موضحًا آراء العلماء في حقيقتهما، مستدلًّا على ما يذكر.")
 +o("٤- يذكر حقيقة الموت، موضِّحًا حكم الإيمان به.")
 +o("٥- يوضح آراء أهل السنة والمعتزلة في أجل المقتول، مستدلًّا على ما يذكر.")
 +o("٦- يبيّن مذاهب العلماء في الروح وعَجْب الذنب، مستدلًّا على ما يذكر.")
 +o("٧- يوضح حقيقة الروح وآراء العلماء في حدوثها، مستدلًّا على ما يذكر من آراء.")
 +o("٨- يتعرف على المقصود بالحياة البرزخية وحقيقة عذاب القبر ونعيمه، مفندًا الشبهات المثارة حول عذاب القبر، مستدلًّا على ما يذكر.")
 +o("٩- يتعرف على حقيقة البعث والحساب والحشر، موضِّحًا أنواع الحشر، وما يرتبط بها من أحكام.")
 +o("١٠- يحدِّد المقصود باليوم الآخر، معدِّدًا أسماءه، ذاكرًا المراد بهول الموقف، معدِّدًا أهوال يوم القيامة."))
l={"id":"l1","title":"أهدافُ مقرر الصف الثالث الثانوي","pages":"٦",
 "sections":[{"h":"أهداف المقرر","raw":True,"p":body}],
 "summary":"أهداف مقرر التوحيد للصف الثالث الثانوي العشرة كما وردت في مقدمة الكتاب.",
 "notes":"صفحة أهدافٍ فقط، لا هوامش فيها.",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
m=json.load(open('manifest.json',encoding='utf-8'))
if not any(s['id']=='tawhid' and s['g']=='sec3' for s in m['subjects']):
    m['subjects'].append({"id":"tawhid","g":"sec3","name":"التوحيد","icon":"١","file":"sec3-tawhid.json","on":True})
json.dump(m,open('manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']),'subjects',len(m['subjects']))
