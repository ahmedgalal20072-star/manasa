# -*- coding: utf-8 -*-
import json, os
P='subjects/sec2-hadith.json'
if os.path.exists(P):
    d=json.load(open(P,encoding='utf-8'))
else:
    d={'lessons':[]}

S=[{"h":"أهداف الدراسة","raw":True,
 "p":"<div style='text-align:center'><b>أهداف الدراسة</b></div>"
 +"<br><div style='text-align:center'><b>بنهاية دراسة مادة الحديث يُتَوَقَّع من الطالب أن:</b></div>"
 +"<br>١ ـ يدرك معاني الأحاديث المتعلقة بالإيمان، والبر، والصلة، والآداب، والفضائل، ورعاية المسلم لأخيه المسلم، والحث على النفقة، وحفظ اللسان، وفضل العلم وتعليمه، وفضيلة الذكر، وآداب الدعاء، ويسر الإسلام وسماحته، وغير ذلك."
 +"<br>٢ ـ يعرف معاني المفردات الغامضة."
 +"<br>٣ ـ يقف على شرح الأحاديث المقررة وبيانها."
 +"<br>٤ ـ يقف على أوجه الإعراب الواردة في الأحاديث."
 +"<br>٥ ـ يتذوق الأسرار البلاغية الواردة في الأحاديث."
 +"<br>٦ ـ يستنبط الدروس المستفادة من الأحاديث."
 +"<br><div style='text-align:center'>✻✻✻</div>"}]

les={"id":"l1","title":"أهداف الدراسة","pages":"٥","sections":S,
 "summary":"أهداف دراسة مادة الحديث للصف الثاني الثانوي: إدراك معاني الأحاديث في الإيمان والبر والصلة والآداب والفضائل، ومعرفة المفردات الغامضة، والوقوف على شرح الأحاديث وأوجه الإعراب والأسرار البلاغية، واستنباط الدروس المستفادة.",
 "notes":"ص١ الغلاف، وص٢-٤ بيضاء، وص٥ صفحة «أهداف الدراسة» تنتهي بعلامة ✻✻✻ فجُعلت درسًا مستقلًا بلا أسئلة. الكتاب: «تيسير فتح المجيد بشرح مختصر الزبيدي» — حديث ٢ ث.",
 "questions":[]}

d['lessons']=[x for x in d['lessons'] if x['id']!='l1']
d['lessons'].insert(0,les)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)

M='manifest.json'
m=json.load(open(M,encoding='utf-8'))
cards=m['subjects']
if not any(c.get('file')=='sec2-hadith.json' for c in cards):
    idx=[i for i,c in enumerate(cards) if c.get('file')=='sec2-aqeedah.json']
    card={"id":"hadith","g":"sec2","name":"الحديث","icon":"٢","file":"sec2-hadith.json","on":True}
    if idx: cards.insert(idx[0]+1,card)
    else: cards.append(card)
json.dump(m,open(M,'w'),ensure_ascii=False,indent=1)
print('hadith lessons',len(d['lessons']),'cards',len(cards))
