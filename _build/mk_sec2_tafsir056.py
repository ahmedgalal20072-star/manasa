# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
box=lambda t:"<div style='border:1px solid #2e7d32;border-radius:8px;padding:8px 10px;margin:8px 0;text-align:center'>%s</div>"%t
mm=("<div style='text-align:center;font-weight:bold;margin:10px 0'>الخريطة الذهنية لسورة المعارج:</div>"
 +box("<b>٧٠- سورة المعارج (٤٤ آية)</b><br>أهمية حسن عبادة الله إلى جانب الأخلاق.")
 +box("<b>طلب كفار مكة تعجيل العذاب استهزاء ثم عرض مشهد من يوم القيامة.</b><br>(١-١٨)")
 +box("<b>بيان طبيعة الإنسان، واستثناء المؤمنين، وذكر صفاتهم</b><br>(١٩-٣٥)")
 +box("<b>بيان حال الكافرين مع النبي في الدنيا، ثم حالهم في الآخرة.</b><br>(٣٦-٤٤)"))
for L in d['lessons']:
    if L['id']=='l41':
        L['sections'].append({"h":"الخريطة الذهنية لسورة المعارج","raw":True,"p":mm})
        L['pages']='٨٠-٨١'
        L['notes']+=" ص٨١: صفحة الخريطة الذهنية لسورة المعارج (رسم فقط)، فجُعلت قسمًا داخل درس «بعض ما يستفاد» ولم تُبن درسًا مستقلًا."
        L['summary']+=" ومعها الخريطة الذهنية للسورة: محورها أهمية حسن عبادة الله إلى جانب الأخلاق، وفروعها ثلاثة: طلب كفار مكة تعجيل العذاب (١-١٨)، وبيان طبيعة الإنسان واستثناء المؤمنين (١٩-٣٥)، وبيان حال الكافرين في الدنيا والآخرة (٣٦-٤٤)."
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok')
