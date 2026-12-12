# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
box=lambda t:"<div style='border:2px solid #0aa2c0;border-radius:10px;padding:12px;margin:10px 0'>%s</div>"%t
body=("<div style='text-align:center;font-weight:bold;margin:6px 0 14px'>٧٢ - سورة الجن (١-٢٨)<br>نماذج للدعاة إلى الله من عالم آخر</div>"
 +"<div style='margin:7px 0'>■ استماع فريق من الجن للقرآن وإيمانهم به. (١-٢)</div>"
 +"<div style='margin:7px 0'>■ تمجيد الجن لله وافرادهم له بالعبادة. (٣-٧)</div>"
 +"<div style='margin:7px 0'>■ استراق الجن للسمع من السماء ثم منعهم من ذلك واحراق من يفعل ذلك بعد بعثة النبي ﷺ (٨-١٠)</div>"
 +"<div style='margin:7px 0'>■ انقسام الجن إلى فريقين: مؤمنين وكافرين. (١١-١٩)</div>"
 +"<div style='margin:7px 0'>■ أمر النبي بتبليغ الدعوة واختصاص الله بعلم الغيب. (٢٠-٢٨)</div>")
l66={"id":"l66","title":"الخريطة الذهنية لسورة الجن","pages":"١١٧",
 "sections":[{"h":"الخريطة الذهنية","raw":True,"p":box(body)}],
 "summary":"خريطة ذهنية لسورة الجن (٧٢، ١-٢٨) عنوانها: نماذج للدعاة إلى الله من عالم آخر، وفروعها خمسة: استماع فريق من الجن للقرآن وإيمانهم به (١-٢)، وتمجيد الجن لله وإفرادهم له بالعبادة (٣-٧)، واستراق الجن السمع ثم منعهم وإحراق من يفعل ذلك بعد البعثة (٨-١٠)، وانقسامهم إلى مؤمنين وكافرين (١١-١٩)، وأمر النبي بتبليغ الدعوة واختصاص الله بعلم الغيب (٢٠-٢٨).",
 "notes":"ص١١٧: صفحة «الخريطة الذهنية لسورة الجن» بُنيت درسًا مستقلًّا بلا أسئلة، ونُقلت فروعها الخمسة بنصها وأرقام آياتها.",
 "questions":[]}
d['lessons'].append(l66)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok',len(d['lessons']))
