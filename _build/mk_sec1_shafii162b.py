import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
for l in subj["lessons"]:
    if l["id"]=="l188":
        for s in l["sections"]:
            if s["p"].endswith("سبحان الله والحمد لله ولا إله إلا ..."):
                s["p"]=s["p"][:-4]+"سبحان الله والحمد لله ولا إله إلا الله، والله أكبر؛ لأنه لائق بالحال وهي الباقيات الصالحات، ثم يتعوذ بعد التكبيرة الأخيرة ويقرأ الفاتحة كغيرها من الصلوات."
        l["notes"]=l["notes"].replace("وآخر الصفحة مقطوع «سبحان الله والحمد لله ولا إله إلا ...» ويكمل في الصفحة التالية.","وأُتمَّ آخر الصفحة «سبحان الله والحمد لله ولا إله إلا الله... كغيرها من الصلوات» من أول ص٢٢٦.")
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok 162b')
