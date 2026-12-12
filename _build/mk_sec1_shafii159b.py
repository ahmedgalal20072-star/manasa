import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l185":
        for s in l["sections"]:
            if s["p"].endswith("فورد النص ..."):
                s["p"]=s["p"][:-4]+"فورد النص في البيع، وقيس عليه غيره، فإن باع صح بيعه؛ لأن النهيَ لمعنى خارج عن العقد. ويكره قبل الأذان المذكور بعد الزوال لدخول وقت الوجوب."
        l["notes"]=l["notes"].replace("وآخر هذه الصفحة مقطوع «فورد النص ...» ويكمل في الصفحة التالية.","وأُتمَّ آخر الصفحة «فورد النص في البيع... لدخول وقت الوجوب» من أول ص٢٢٣.")
        l["questions"].append({"t":"essay","q":"لو باع بعد الشروع في الأذان، فما حكم بيعه؟ ولماذا؟","o":[],"a":-1,"ans":"صح بيعه؛ لأن النهيَ لمعنى خارج عن العقد. ويكره البيع قبل الأذان المذكور بعد الزوال لدخول وقت الوجوب."})
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 159b')
