import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l181":
        for s in l["sections"]:
            if s["p"].endswith("فإن عجز عنه خطب جالسًا، ..."):
                s["p"]=s["p"][:-4]+"خطب جالسًا."
        l["notes"]=l["notes"].replace("وآخر الصفحة مقطوع «فإن عجز عنه خطب جالسًا، ...» ويكمل في الصفحة التالية.","وآخر الصفحة «فإن عجز عنه خطب جالسًا» تامٌّ في معناه، ويليه شرط جديد في ص٢١٩.")
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 155b')
