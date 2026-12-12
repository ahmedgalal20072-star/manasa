import json
path='subjects/sec1-shafii.json'
subj=json.load(open(path,encoding='utf-8'))
HAD="«مَنْ أَدْرَكَ رَكْعَةً مِنَ الصبحِ قَبْلَ أن تطلع الشمس فقد أدرك الصبح، ومَنْ أدركَ ركعةً مِنَ العصرِ قبلَ أن تغربَ الشمسُ فقدْ أدركَ العصرَ»"
# l102: complete the cut hadith
l2=next(x for x in subj["lessons"] if x["id"]=="l102")
old='<span class="ayah">«مَنْ أَدْرَكَ رَكْعَةً مِنَ الصبحِ قَبْلَ أن ...»</span>'
assert old in l2["sections"][-1]["p"]
l2["sections"][-1]["p"]=l2["sections"][-1]["p"].replace(old,'<span class="ayah">'+HAD+'</span><sup>(١)</sup>')
l2["notes"]=l2["notes"].replace("وحديث «من أدرك ركعة من الصبح...» مقطوع في آخر ص١٣٠ ويتم في ص١٣١.","وحديث «من أدرك ركعة من الصبح...» يتم في أول ص١٣١، والهامش (١) هناك: «متفق عليه».")
# l103: start from the full hadith
l3=next(x for x in subj["lessons"] if x["id"]=="l103")
l3["sections"][1]["p"]='<span class="ayah">'+HAD+'</span><sup>(١)</sup>، وروى ابن أبي شيبة: <span class="ayah">«وقتُ العصرِ ما لمْ تغربِ الشمسُ»</span>.<br>فللعصر سبعة أوقات: وقت فضيلة أول الوقت، ووقت اختيار، ووقت عذر: وهو وقت الظهر لمن يجمع، ووقت ضرورة، ووقت جواز بلا كراهة، ووقت كراهة، ووقت حرمة وهو آخر وقتها بحيث لايسعها. وإن قلنا: إنها أداء.'
json.dump(subj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
