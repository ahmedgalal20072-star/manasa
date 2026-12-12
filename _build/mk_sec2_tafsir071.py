# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
box=lambda t:"<div style='border:1px solid #cfd8dc;border-radius:8px;padding:8px 12px;margin:8px 0;background:#f7fbfa'>%s</div>"%t
p=(box("<div style='text-align:center'><b>٧١ - سورة نوح (١-٢٨)</b></div>"
      "<div style='text-align:center;margin-top:6px'>الدعوة إلى الله تعالى</div>")
 +box("<b>إرسال نوح إلى قومه.</b> (١-٤)")
 +box("<b>جهاد نوح وصبره في سبيل تبليغ الدعوة.</b> (٥-٩)")
 +box("<b>تذكير نوح قومه بنعم الله عليهم.</b> (١٠-٢٠)")
 +box("<b>تمادي قوم نوح في العصيان، ودعاؤه عليهم بالهلاك.</b> (٢١-٢٨)"))
l51={"id":"l51","title":"الخريطة الذهنية لسورة نوح","pages":"٩٨",
 "sections":[{"h":"الخريطة الذهنية لسورة نوح","raw":True,"p":p}],
 "summary":"خريطة سورة نوح (٧١): الدعوة إلى الله تعالى، وأقسامها الأربعة: إرسال نوح إلى قومه (١-٤)، وجهاده وصبره في تبليغ الدعوة (٥-٩)، وتذكيره قومه بنعم الله عليهم (١٠-٢٠)، وتمادي قومه في العصيان ودعاؤه عليهم بالهلاك (٢١-٢٨).",
 "notes":"ص٩٨: صفحة الخريطة الذهنية لسورة نوح، بُنيت درسًا مستقلًّا بلا أسئلة.",
 "questions":[]}
d['lessons'].append(l51)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok',len(d['lessons']))
