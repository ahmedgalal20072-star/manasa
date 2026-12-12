import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l183":
        l["sections"]=[s for s in l["sections"] if not s["p"].startswith("<b>الأول:</b> (الغسل)")]
        l["notes"]="ص٢٢٠: أُدرج سطرا الفهرس المطبوعين في أول الدرس، وأُتمّ آخر ص٢١٩ في l182. وبند «الأول: (الغسل)» المقطوع في آخر الصفحة نُقل إلى الدرس التالي (ص٢٢١) ليبدأ به تمام الكلام على الغسل."
        l["questions"]=[q for q in l["questions"] if "هيئات الجمعة" not in q["q"]]
        l["questions"].append({"t":"essay","q":"كم هيئات الجمعة المذكورة هنا؟","o":[],"a":-1,"ans":"أربع خصال: الغسل، وتنظيف الجسد، وأخذ الظفر، والطيب."})
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 157b')
