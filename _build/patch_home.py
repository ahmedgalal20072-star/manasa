import sys

CSS_ANCHOR = ".sec-title{font-size:22px;font-weight:900;margin:6px 4px 12px}"
CSS_ADD = (CSS_ANCHOR +
 ".acc{background:#fff;border-radius:18px;box-shadow:0 2px 10px rgba(20,40,20,.05);margin:0 4px 12px;overflow:hidden}"
 ".acc>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;padding:20px 18px;font-size:clamp(17px,5vw,21px);font-weight:900;color:var(--brand-d)}"
 ".acc>summary::-webkit-details-marker{display:none}"
 ".acc>summary .acc-t{flex:1;text-align:right}"
 ".acc>summary::after{content:'';width:0;height:0;border-right:7px solid transparent;border-left:7px solid transparent;border-top:9px solid var(--brand);flex:0 0 auto;transition:transform .2s}"
 ".acc[open]>summary::after{transform:rotate(180deg)}"
 ".acc-b{padding:0 12px 6px}"
 ".acc-b .grade:last-child,.acc-b .subj:last-child{margin-bottom:8px}")

OLD_APP = ".app{background:var(--brand);"
NEW_APP = ".app{background:linear-gradient(165deg,#3A8A3E 0%,#2E7D32 48%,#1B5E20 100%);"

OLD_HOME = """  const g = ['إعدادي','ثانوي'].map(st=>'<div class="sec-title" style="margin:0 4px 10px">المرحلة ال'+st+'ة</div>'+
    '<div class="grades">'+D.grades.filter(x=>x.stage===st).map(card).join('')+'</div>').join('');"""
NEW_HOME = """  const acc = (t,inner) => '<details class="acc"><summary><span class="acc-t">'+t+'</span></summary><div class="acc-b">'+inner+'</div></details>';
  const g = st => D.grades.filter(x=>x.stage===st).map(card).join('');"""

OLD_RET = """  return page(headerHTML()+navHTML()+'<main>'+
    '<div class="sec-title">المراحل الدراسية</div>'+g+
    '<div class="sec-title" style="margin-top:22px">مواد الصف الأول الإعدادي</div>'+s+
    '<a class="card" href="#/bank/prep1" style="display:block"><div style="font-size:18px;font-weight:900">بنك الأسئلة</div>'+
    '<div class="note" style="margin-top:4px">اختيار من متعدد · صح وغلط · مقالي — '+ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+
    '</main>'+SIG);"""
NEW_RET = """  return page(headerHTML()+navHTML()+'<main>'+
    '<div class="sec-title">المراحل الدراسية</div>'+
    acc('المرحلة الإعدادية', g('إعدادي'))+
    acc('المرحلة الثانوية', g('ثانوي'))+
    acc('مواد الصف الأول الإعدادي', s)+
    '<a class="card" href="#/bank/prep1" style="display:block;text-align:center"><div style="font-size:18px;font-weight:900">بنك الأسئلة</div>'+
    '<div class="note" style="margin-top:4px">اختيار من متعدد · صح وغلط · مقالي — '+ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+
    '</main>'+SIG);"""

for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    counts = (s.count(CSS_ANCHOR), s.count(OLD_APP), s.count(OLD_HOME), s.count(OLD_RET))
    if counts != (1, 1, 1, 1):
        print(f, 'SKIP counts', counts)
        continue
    s = s.replace(CSS_ANCHOR, CSS_ADD).replace(OLD_APP, NEW_APP).replace(OLD_HOME, NEW_HOME).replace(OLD_RET, NEW_RET)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'patched')
