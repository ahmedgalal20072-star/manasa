import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l184":
        for s in l["sections"]:
            if s["p"].endswith("أن يتخطى رقاب ..."):
                s["p"]=s["p"][:-3]+"الناس؛ لأنه ﷺ رأى رجلًا يتخطى رقاب الناس فقال له: <span class=\"ayah\">«اجْلِسْ؛ فَقَدْ آذَيْتَ وَآنَيْتَ»</span> أي تأخرت."
        l["notes"]=l["notes"].replace("وآخر الصفحة مقطوع «أن يتخطى رقاب ...» ويكمل في الصفحة التالية.","وأُتمَّ آخر الصفحة «أن يتخطى رقاب الناس؛ لأنه ﷺ رأى رجلًا...» من أول ص٢٢٢.")
        l["questions"].append({"t":"essay","q":"ما دليل كراهة تخطي رقاب الناس يوم الجمعة؟","o":[],"a":-1,"ans":"أنه ﷺ رأى رجلًا يتخطى رقاب الناس فقال له: «اجْلِسْ؛ فَقَدْ آذَيْتَ وَآنَيْتَ» أي تأخرت."})
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 158b')
