# -*- coding: utf-8 -*-
"""تالت إعدادي — الفقه الشافعي — l22 أهداف تدريس (الأيمان ـ النذور ـ الأقضية ـ الشهادات ـ الدعوى ـ البيّنات) (ص٨١)."""
import json, os, io

base = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(base, "subjects", "prep3-fiqh-shafii.json")
data = json.load(io.open(path, encoding="utf-8"))
lessons = [l for l in data["lessons"] if l["id"] != "l22"]

T = "أهداف تدريس (الأيمان ـ النذور ـ الأقضية ـ الشهادات ـ الدعوى ـ البيّنات)"
objs = [
 "يوضِّح المقصود بالأيمان والنذور.",
 "يبيِّن ما ينعقد به اليمين.",
 "يوضِّح الحكم في المسائل المتعلقة باليمين.",
 "يُبيِّن حكم كفَّارة اليمين.",
 "يذكر أنواع النذر ويوضِّح كلَّ قسم.",
]

l22 = {
 "id": "l22",
 "title": T,
 "pages": "٨١",
 "sections": [
  {"h": T, "raw": True,
   "p": "يتوقع من الطالب أن:<br>" +
        "<br>".join("%s ـ %s" % (["١","٢","٣","٤","٥"][i], o) for i, o in enumerate(objs))},
 ],
 "summary": "أهداف تدريس موضوعات: الأيمان ـ النذور ـ الأقضية ـ الشهادات ـ الدعوى ـ البيّنات، وهي خمسة أهداف: توضيح المقصود بالأيمان والنذور، وبيان ما ينعقد به اليمين، وتوضيح الحكم في المسائل المتعلقة باليمين، وبيان حكم كفَّارة اليمين، وذكر أنواع النذر وتوضيح كل قسم.",
 "notes": "صفحة أهداف فقط تنتهي بعلامة ✻✻✻، ولا تدريبات مطبوعة عليها.",
 "questions": [],
}

lessons.append(l22)
data["lessons"] = lessons
with io.open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("lessons", len(lessons), "sections", sum(len(l["sections"]) for l in lessons), "q", sum(len(l["questions"]) for l in lessons))
