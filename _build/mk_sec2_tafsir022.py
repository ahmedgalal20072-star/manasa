# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
def li(t): return "<div style='margin:7px 0'>■ %s</div>"%t

p=("<div style='text-align:center;margin:8px 0'><b>٦٨ - سورة القلم (١-٥٢)</b></div>"
 +"<div style='text-align:center;margin:8px 0'><b>الثناء على النبي ﷺ بأخلاقه العظيمة</b></div>"
 +"<div style='margin:6px 0'>فروع الخريطة المطبوعة:</div>"
 +li("رفعة قدر النبي ﷺ وبيان أخلاقه العظيمة. (١-٧)")
 +li("تحقير قدر المكذبين وبيان أخلاقهم الذميمة. (٨-١٦)")
 +li("قصة أصحاب الجنة. (١٧-٣٢)")
 +li("مقارنة بين المؤمنين والكافرين. (٣٤-٤٧)")
 +li("أمر النبي ﷺ بالصبر على أذى المشركين. (٤٨-٥٢)"))

for L in d['lessons']:
    if L['id']=='l23':
        L['sections'].append({"h":"الخريطة الذهنية لسورة القلم","raw":True,"p":p})
        L['pages']="٤٢-٤٣"
        L['notes']=L['notes']+" (٢) ص٤٣: الخريطة الذهنية لسورة القلم أُدرجت كقسم في هذا الدرس، وفروعها الخمسة كما في المطبوع بترتيبها من اليمين."
        print('patched', L['id'])
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok lessons',len(d['lessons']))
