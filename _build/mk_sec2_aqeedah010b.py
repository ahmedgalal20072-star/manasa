import json
P='subjects/sec2-aqeedah.json'
d=json.load(open(P))
l10=[x for x in d['lessons'] if x['id']=='l10'][0]
l10['pages']='٣٣-٣٦'
fig={"h":"شكل توضيحي: الصلاح والأصلح","raw":True,
 "p":"<b>الصلاح والأصلح</b><br>ـ إذا كان هناك أمران صلاح وأصلح وجب على الله فعل الأصلح.<br>ـ آراء المعتزلة فيما يشمل الصلاح والأصلح.<br>ـ إذا وجد أمران صلاح وفساد وجب على الله فعل الصلاح منهما للعبد.<br><b>معتزلة البصرة:</b> يجب على الله مراعاة الصلاح والأصلح في الدين فقط.<br><b>معتزلة بغداد:</b> يجب على الله مراعاة الصلاح والأصلح في الدين والدنيا."}
secs=[s for s in l10['sections'] if s['h']!='شكل توضيحي: الصلاح والأصلح']
i=[k for k,s in enumerate(secs) if s['h']=='الهوامش'][0]
secs.insert(i,fig)
l10['sections']=secs
l10['notes']=l10['notes']+' الشكل التوضيحي في ص٣٦ (صفحة شكل فقط) أُدرج نصًّا في آخر الدرس.'
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok',l10['pages'],len(l10['sections']))
