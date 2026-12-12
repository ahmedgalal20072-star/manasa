import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l182":
        for s in l["sections"]:
            if s["p"].endswith("وذلك أولى من السكوت، ..."):
                s["p"]=s["p"][:-4]+"وذلك أولى من السكوت."
        l["notes"]=l["notes"].replace("وآخر الصفحة مقطوع «وذلك أولى من السكوت، ...» ويكمل في الصفحة التالية.","وآخر الصفحة «وذلك أولى من السكوت» تامٌّ في معناه.")
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 156b')
