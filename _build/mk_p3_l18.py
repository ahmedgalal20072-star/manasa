# -*- coding: utf-8 -*-
"""تالت إعدادي — الفقه الشافعي — l18 أهداف درس الصيد والذبائح والضحايا والأطعمة والعقيقة (ص٦٥)."""
import json, os, io

base = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(base, "subjects", "prep3-fiqh-shafii.json")
data = json.load(io.open(path, encoding="utf-8"))
lessons = [l for l in data["lessons"] if l["id"] != "l18"]

objs = [
 "يفرِّق بين الصيد، والذبائح، والأضحية، والعقيقة.",
 "يعرف الشروط المتعلقة بالصيد والذبائح والأضحية والعقيقة.",
 "يفرِّق بين ما يحل أكله من الأطعمة وما لا يحل.",
 "يبَيِّن كيفية الذبح الصحيح.",
 "يتعرَّف سنن الأضحية والعقيقة.",
 "يستشعر رحمة التشريع الإسلامي.",
]

l18 = {
 "id": "l18",
 "title": "أهداف تدريس (أحكام الصيد والذبائح ـ الضحايا ـ الأطعمة ـ العقيقة)",
 "pages": "٦٥",
 "sections": [
  {"h": "أهداف تدريس (أحكام الصيد والذبائح ـ الضحايا ـ الأطعمة ـ العقيقة)", "raw": True,
   "p": "يتوقع من الطالب بعد دراسته لهذه الموضوعات أن:<br>" +
        "<br>".join("%s ـ %s" % (["١","٢","٣","٤","٥","٦"][i], o) for i, o in enumerate(objs))},
 ],
 "summary": "أهداف تدريس موضوعات: أحكام الصيد والذبائح ـ الضحايا ـ الأطعمة ـ العقيقة، وهي ستة أهداف: التفريق بين الصيد والذبائح والأضحية والعقيقة، ومعرفة الشروط المتعلقة بها، والتفريق بين ما يحل أكله من الأطعمة وما لا يحل، وبيان كيفية الذبح الصحيح، والتعرُّف على سنن الأضحية والعقيقة، واستشعار رحمة التشريع الإسلامي.",
 "notes": "صفحة أهداف فقط، ولا تدريبات مطبوعة عليها.",
 "questions": [],
}

lessons.append(l18)
data["lessons"] = lessons
with io.open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("lessons", len(lessons), "sections", sum(len(l["sections"]) for l in lessons), "q", sum(len(l["questions"]) for l in lessons))
