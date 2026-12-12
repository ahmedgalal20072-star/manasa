# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
li=lambda t:"<div style='line-height:2;margin-top:4px'>■ "+t+"</div>"
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
cen=lambda:"<div style='text-align:center;margin:18px 0;letter-spacing:12px'>✻ ✻ ✻</div>"
add="<div style='line-height:2;margin-top:8px'>وللاقطِ استقلالٌ بحفظ مالِه كحفظه، وإنّما يَمُونَهُ(١) منه بإذن الحاكم؛ لأنّ ولاية المال لا تثبت لغير أبٍ وجدٍّ من الأقارب، فالأجنبيّ أولى، فإن لم يجد الحاكم أنفق عليه بإشهادٍ، فإن أنفق بدون ذلك ضمن.</div>"+cen()
for L in d['lessons']:
    if L['id']=='l144':
        L['pages']='١٧١-١٧٢'
        L['sections'][0]['p']=L['sections'][0]['p']+add
        if len(L['sections'])>1 and L['sections'][1].get('h')=='الهوامش':
            L['sections'][1]['p']=L['sections'][1]['p']+li("(١) أي: ينفق عليه.")
        else:
            L['sections'].append({"h":"الهوامش","raw":True,"p":H("الهوامش:")+li("(١) أي: ينفق عليه.")})
        L['summary']="وجوب كون اللقيط في يد أمين، والإشهاد على ما معه، وتعريف اللقيط، وحكم المال الموجود معه ونفقته من بيت المال، واستقلال اللاقط بحفظ ماله."
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('patched',len(d['lessons']))
