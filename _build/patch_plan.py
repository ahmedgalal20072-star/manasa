# -*- coding: utf-8 -*-
"""يركّب قسمَي «المناهج وخطة الدراسة» و«روابط مهمة» على shell.html النقي (shell.base.html)."""
import os
B=os.path.dirname(os.path.abspath(__file__))
sh=open(os.path.join(B,'shell.base.html'),encoding='utf-8').read()
css=open(os.path.join(B,'plan_style.css'),encoding='utf-8').read()+open(os.path.join(B,'links_style.css'),encoding='utf-8').read()
js=open(os.path.join(B,'plan.js'),encoding='utf-8').read()
ljs=open(os.path.join(B,'links.js'),encoding='utf-8').read()

def once(old,new,label):
    global sh
    assert sh.count(old)==1,(label,sh.count(old))
    sh=sh.replace(old,new); print('ok',label)

# CSS
once('</style>', css+'\n</style>','css')
# nav: «المناهج»
once("'<a href=\"#/books\">الكتب</a></nav>'","'<a href=\"#/books\">الكتب</a>' + '<a href=\"#/plan\">المناهج</a></nav>'",'nav')
# بطاقتا الرئيسية: المناهج + روابط مهمة
PLANCARD = ("'<a class=\"card\" href=\"#/plan\" style=\"display:block;text-align:center\"><div style=\"font-size:18px;font-weight:900\">المناهج وخطة الدراسة</div>'+"
            "\n    '<div class=\"note\" style=\"margin-top:4px\">المقرر من كل كتاب زي ما هو في الأزهر، وتوزيع الدروس على أسابيع الترمين</div></a>'+")
LINKCARD = ("\n    '<a class=\"card\" href=\"#/links\" style=\"display:block;text-align:center\"><div style=\"font-size:18px;font-weight:900\">روابط مهمة</div>'+"
            "\n    '<div class=\"note\" style=\"margin-top:4px\">نتائج ومواقع رسمية — كل لينك بيفتح في تاب جديد</div></a>'+")
once("ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+",
     "ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+\n    "+PLANCARD+LINKCARD,'homecards')
# JS
once('function render(){', js+'\n'+ljs+'\nfunction render(){','plan+links js')
# routes
once("  else if(h[0]==='books') html=booksPage();",
     "  else if(h[0]==='books') html=booksPage();\n  else if(h[0]==='plan') html=planPage(h[1]);\n  else if(h[0]==='links') html=linksPage();",'routes')
# bindings
once("  chips.forEach(b=>b.onclick=()=>{ state.bankFilter=b.dataset.f; render(); });",
     "  chips.forEach(b=>b.onclick=()=>{ state.bankFilter=b.dataset.f; render(); });\n"
     "  document.querySelectorAll('.chips button[data-g]').forEach(b=>b.onclick=()=>{ location.hash='#/plan/'+b.dataset.g; });\n"
     "  document.querySelectorAll('input[data-hp]').forEach(inp=>inp.onchange=()=>{\n"
     "    const v=Math.max(0,Math.min(12,parseInt(inp.value||'0',10)||0));\n"
     "    planState().hp[inp.dataset.hp]=v; planSave(); render();\n"
     "  });\n"
     "  const pw1=document.getElementById('pw1'), pw2=document.getElementById('pw2');\n"
     "  if(pw1) pw1.onchange=()=>{ const v=Math.max(1,Math.min(30,parseInt(pw1.value||'15',10)||15)); planState().w1=v; planSave(); render(); };\n"
     "  if(pw2) pw2.onchange=()=>{ const v=Math.max(1,Math.min(30,parseInt(pw2.value||'15',10)||15)); planState().w2=v; planSave(); render(); };",'bind')

# ---- إصلاحات جودة العرض ----
# ١) ما يتعرضش فقرة فاضية تحت العنوان، ولا كارت فاضي لدرس مالوش نص
once("  let body=l.sections.map(x=>'<h3>'+x.h+'</h3><p>'+x.p+'</p>').join('');",
     "  let body=l.sections.map(x=>'<h3>'+x.h+'</h3>'+((x.p&&x.p.trim())?'<p>'+x.p+'</p>':'')).join('');",'lesson-empty-p')
once("    '<div class=\"card prose\">'+body+'</div>'+",
     "    (body?'<div class=\"card prose\">'+body+'</div>':'')+",'lesson-empty-card')
# ٢) سؤال مطبوع خياراته مش مطابقة لنص الكتاب (a=-1): تنبيه واضح في بنك الأسئلة
once("""      opts='<div style="margin-top:6px">'+(q.o||[]).map((o,i)=>'<div class="opt'+(i===q.a?' correct':'')+'" style="cursor:default">'+
        (q.t==='tf'?o:['أ','ب','ج','د'][i]+') '+o)+'</div>').join('')+'</div>';""",
     """      opts='<div style="margin-top:6px">'+(q.o||[]).map((o,i)=>'<div class="opt'+(i===q.a?' correct':'')+'" style="cursor:default">'+
        (q.t==='tf'?o:['أ','ب','ج','د'][i]+') '+o)+'</div>').join('')+'</div>';
      if(q.a===-1) opts+='<p class="note" style="color:#B71C1C">الخيارات المطبوعة مش مطابقة لنص الكتاب — السؤال محتاج مراجعة الشيخ.</p>';""",'bank-a-minus1')
# ٣) نفس السؤال في الاختبار: ما يتحسبش غلط، ويظهر تنبيه المراجعة
once("""    if(q.picked!==null){
      const ok = q.picked===cur.a;
      inner+='<p class="note" style="color:'+(ok?'#2E7D32':'#C62828')+'">'+(ok?'إجابة صحيحة.':'الإجابة الصحيحة: '+(cur.t==='tf'?cur.o[cur.a]:letters[cur.a]+') '+cur.o[cur.a]))+""",
     """    if(q.picked!==null){
      const review=(cur.a===-1);
      const ok = review?true:(q.picked===cur.a);
      const msg = review?'السؤال محتاج مراجعة: الخيارات المطبوعة مش مطابقة لنص الكتاب.':(ok?'إجابة صحيحة.':'الإجابة الصحيحة: '+(cur.t==='tf'?cur.o[cur.a]:letters[cur.a]+') '+cur.o[cur.a]));
      inner+='<p class="note" style="color:'+(review?'#8A6D00':(ok?'#2E7D32':'#C62828'))+'">'+msg+""",'quiz-a-minus1-msg')
once("    q.picked=+b.dataset.i; if(q.picked===cur.a) q.score++;",
     "    q.picked=+b.dataset.i; if(cur.a===-1||q.picked===cur.a) q.score++;",'quiz-a-minus1-score')


# ---- أسئلة «املأ الفراغ» تتعرض زي المقالي (نص + إظهار الإجابة) ----
once("    } else if(q.t!=='essay'){", "    } else if(q.t==='mcq'||q.t==='tf'){",'bank-branch')
once("  const label = {mcq:'اختيار من متعدد',tf:'صح وغلط',essay:'مقالي',match:'توصيل'};",
     "  const label = {mcq:'اختيار من متعدد',tf:'صح وغلط',essay:'مقالي',match:'توصيل',fill:'املأ الفراغ'};",'bank-label')
once("      opts='<p class=\"note\">إجابة مقالية — اكتب محاولتك ثم أظهر الإجابة.</p>'+",
     "      opts='<p class=\"note\">'+(q.t==='fill'?'إجابة الفراغات من الكتاب — اكتب محاولتك ثم أظهر الإجابة.':'إجابة مقالية — اكتب محاولتك ثم أظهر الإجابة.')+'</p>'+",'bank-fill-note')
once("  const typeLabel={mcq:'اختيار من متعدد',tf:'صح وغلط',essay:'مقالي',match:'توصيل'}[cur.t]||'';",
     "  const typeLabel={mcq:'اختيار من متعدد',tf:'صح وغلط',essay:'مقالي',match:'توصيل',fill:'املأ الفراغ'}[cur.t]||'';",'quiz-label')

open(os.path.join(B,'shell.html'),'w',encoding='utf-8').write(sh)
print('shell bytes',len(sh.encode()))
