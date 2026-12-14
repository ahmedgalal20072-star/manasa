# -*- coding: utf-8 -*-
"""يركّب قسم «المناهج وخطة الدراسة» على shell.html النقي (من git)."""
import os,subprocess
B=os.path.dirname(os.path.abspath(__file__))
pristine=subprocess.run(['git','-C',os.path.dirname(B),'show','HEAD:_build/shell.html'],capture_output=True,text=True,check=True).stdout
css=open(os.path.join(B,'plan_style.css'),encoding='utf-8').read()
js=open(os.path.join(B,'plan.js'),encoding='utf-8').read()
sh=pristine
def once(old,new,label):
    global sh
    assert sh.count(old)==1,(label,sh.count(old))
    sh=sh.replace(old,new); print('ok',label)
once('</style>', css+'\n</style>','css')
once("'<a href=\"#/books\">الكتب</a></nav>'","'<a href=\"#/books\">الكتب</a>' + '<a href=\"#/plan\">المناهج</a></nav>'",'nav')
once("ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+",
     "ar(allQ('prep1').length)+' سؤالًا على منهج الصف الأول الإعدادي</div></a>'+\n    '<a class=\"card\" href=\"#/plan\" style=\"display:block;text-align:center\"><div style=\"font-size:18px;font-weight:900\">المناهج وخطة الدراسة</div>'+\n    '<div class=\"note\" style=\"margin-top:4px\">المقرر من كل كتاب زي ما هو في الأزهر، وتوزيع الدروس على أسابيع الترمين</div></a>'+",'homecard')
once('function render(){', js+'\nfunction render(){','planjs')
once("  else if(h[0]==='books') html=booksPage();",
     "  else if(h[0]==='books') html=booksPage();\n  else if(h[0]==='plan') html=planPage(h[1]);",'route')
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
open(os.path.join(B,'shell.html'),'w',encoding='utf-8').write(sh)
print('shell bytes',len(sh.encode()))
