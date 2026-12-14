/* ---------------- المناهج وخطة الدراسة */
const PLAN_KEY='manasa_plan_v1';
function planState(){
  if(!state.plan){
    let v=null; try{ v=JSON.parse(localStorage.getItem(PLAN_KEY)||'null'); }catch(e){ v=null; }
    state.plan=v||{w1:15,w2:15,hp:{}};
  }
  if(!state.plan.hp) state.plan.hp={};
  if(!state.plan.w1) state.plan.w1=15;
  if(!state.plan.w2) state.plan.w2=15;
  return state.plan;
}
function planSave(){ try{ localStorage.setItem(PLAN_KEY,JSON.stringify(planState())); }catch(e){} }
function planGrades(){ return (D.curriculum&&D.curriculum.grades)||[]; }
function hpOf(s){
  const p=planState();
  if(p.hp[s.id]!==undefined && p.hp[s.id]!==null && p.hp[s.id]!=='') return +p.hp[s.id];
  if(/نماذج/.test(s.name)) return 0;
  const w=Math.max(1,(p.w1||15)+(p.w2||15));
  const need=Math.ceil((s.n||0)/w);
  return Math.min(12,Math.max(1,need));
}
function weekAssign(n,W,hp){
  const out=[]; for(let w=0;w<W;w++) out.push([]);
  if(!n||!hp||W<1) return out;
  if(n>W*hp){ let i=0; for(let w=0;w<W&&i<n;w++){ for(let k=0;k<hp&&i<n;k++) out[w].push(i++); } return out; }
  for(let i=0;i<n;i++){
    let w=Math.floor((i+0.5)*W/n); if(w>=W) w=W-1;
    if(out[w].length>=hp){ let w2=w; while(w2<W && out[w2].length>=hp) w2++; if(w2<W) w=w2; }
    out[w].push(i);
  }
  return out;
}
function planSpan(a){
  let f=-1,l=-1;
  a.forEach(function(x,i){ if(x.length){ if(f<0) f=i; l=i; } });
  return [f,l];
}
function cadenceTxt(arr,W){
  const used=arr.filter(function(a){ return a.length; }).length;
  if(!used) return '—';
  const counts=arr.filter(function(a){ return a.length; }).map(function(a){ return a.length; });
  const mx=Math.max.apply(null,counts), mn=Math.min.apply(null,counts);
  if(mx===1){
    const gap=Math.round(W/used);
    if(gap<=1) return 'كل أسبوع';
    if(gap===2) return 'درس كل أسبوعين';
    return 'درس كل '+ar(gap)+' أسابيع';
  }
  return (mn===mx? ar(mx) : ar(mn)+'–'+ar(mx))+' كل أسبوع';
}
function planDist(s){
  const p=planState(), hp=hpOf(s), total=s.n;
  if(!hp) return {hp:0,total:total,n1:0,n2:0,a1:[],a2:[],f1:-1,l1:-1,f2:-1,l2:-1,ok:true,skip:true};
  const tot=p.w1+p.w2;
  let n1=Math.ceil(total*p.w1/tot); if(n1>total) n1=total;
  const n2=total-n1;
  const a1=weekAssign(n1,p.w1,hp), a2=weekAssign(n2,p.w2,hp);
  const s1=planSpan(a1), s2=planSpan(a2);
  const ok=(n1<=p.w1*hp)&&(n2<=p.w2*hp);
  return {hp:hp,total:total,n1:n1,n2:n2,w1:p.w1,w2:p.w2,a1:a1,a2:a2,f1:s1[0],l1:s1[1],f2:s2[0],l2:s2[1],ok:ok};
}
function planUnits(s){
  if(s.units && s.units.length){
    return s.units.map(function(u){
      const tps=(u.topics||[]).map(function(t){ return '<li>'+t+'</li>'; }).join('');
      return '<div class="un"><div class="un-h">'+u.t+' <span class="badge">'+ar(u.n)+' درسًا</span></div>'+
        (tps?'<details class="acc2"><summary>موضوعات هذا '+u.kind+'</summary><ol class="practice">'+tps+'</ol></details>':'')+
        '</div>';
    }).join('');
  }
  const tps=(s.topics||[]).map(function(t){ return '<li>'+t+'</li>'; }).join('');
  return '<details class="acc2"><summary>موضوعات المقرر ('+ar((s.topics||[]).length)+')</summary><ol class="practice">'+tps+'</ol></details>';
}
function planWeeks(g,term){
  const p=planState(), weeks=(term===1?p.w1:p.w2);
  const cols=g.subjects.map(function(s){
    const d=planDist(s);
    if(d.skip||!d.hp) return null;
    return {s:s,hp:d.hp,arr:(term===1?d.a1:d.a2)};
  }).filter(function(x){ return !!x; });
  let out='';
  for(let w=0;w<weeks;w++){
    let lines='';
    cols.forEach(function(c){
      const idx=(c.arr[w]||[]);
      if(!idx.length) return;
      const nums=ar(idx[0]+1)+(idx.length>1?'–'+ar(idx[idx.length-1]+1):'');
      const titles=idx.map(function(i){ return '<li>'+(c.s.topics||[])[i]+'</li>'; }).join('');
      lines+='<div class="wk-s"><b>'+c.s.name+'</b> <span class="badge">'+nums+'</span><ul class="wk-l">'+titles+'</ul></div>';
    });
    out+='<details class="acc2"><summary>الأسبوع '+ar(w+1)+'</summary><div class="acc-b2">'+(lines||'<p class="note">لا دروس جديدة — مراجعة</p>')+'</div></details>';
  }
  return out;
}
function planPage(gid){
  const gs=planGrades(); if(!gs.length) return home();
  const g=gs.find(function(x){ return x.id===gid; })||gs[0];
  const p=planState();
  const chips=gs.map(function(x){ return '<button data-g="'+x.id+'" class="'+(x.id===g.id?'on':'')+'">'+x.name.replace(/^الصف /,'')+'</button>'; }).join('');
  const cur=g.subjects.map(function(s){
    return '<details class="acc2"><summary><span class="acc-t">'+s.name+'</span>'+
      '<span class="badge">'+ar(s.n)+' درسًا · '+ar(s.q)+' سؤالًا</span></summary>'+
      '<div class="acc-b2">'+planUnits(s)+'</div></details>';
  }).join('');
  const rows=g.subjects.map(function(s){
    const d=planDist(s);
    let out;
    if(d.skip){
      out='<span class="note">مراجعة في آخر الترم (نماذج امتحانات)</span>';
    } else {
      const w1s=function(f,l){ return (f<0?'—':ar(f+1)); };
      const w1e=function(f,l){ return (f<0?'—':ar(l+1)); };
      out='<div class="ptab"><div class="pth"></div><div class="pth">الدروس</div><div class="pth">التباعد</div><div class="pth">يبدأ</div><div class="pth">ينتهي</div>'+
          '<div class="ptc">الترم الأول</div><div class="ptc">'+ar(d.n1)+'</div><div class="ptc pcad">'+cadenceTxt(d.a1,d.w1)+'</div><div class="ptc">'+w1s(d.f1,d.l1)+'</div><div class="ptc">'+w1e(d.f1,d.l1)+'</div>'+
          '<div class="ptc">الترم الثاني</div><div class="ptc">'+ar(d.n2)+'</div><div class="ptc pcad">'+cadenceTxt(d.a2,d.w2)+'</div><div class="ptc">'+w1s(d.f2,d.l2)+'</div><div class="ptc">'+w1e(d.f2,d.l2)+'</div></div>'+
          (d.ok?'':'<div class="warn">المقرر أكبر من أسابيع الخطة — زوّد الحصص أو الأسابيع</div>');
    }
    return '<div class="prow"><div class="pnm">'+s.name+'</div>'+
      '<div><input class="pin" type="number" min="0" max="12" step="1" data-hp="'+s.id+'" value="'+d.hp+'" aria-label="حصص أسبوعية"></div>'+
      '<div class="pout">'+out+'</div></div>';
  }).join('');
  const tot=g.subjects.reduce(function(a,s){ return {n:a.n+s.n,q:a.q+s.q}; },{n:0,q:0});
  return page(topHTML('المناهج وخطة الدراسة','#/home')+'<main>'+
    '<div class="chips">'+chips+'</div>'+
    '<div class="card"><div class="sec-title" style="margin:0 0 6px;font-size:19px">'+g.name+' — المواد والمقرر</div>'+
    '<p class="note" style="margin:0 0 10px">'+ar(g.subjects.length)+' مواد · '+ar(tot.n)+' درسًا · '+ar(tot.q)+' سؤالًا. الأبواب والفصول والموضوعات زي ما هي في كتب الأزهر.</p>'+
    cur+'</div>'+
    '<div class="card"><div class="sec-title" style="margin:0 0 6px;font-size:19px">خطة الدراسة على الترمين</div>'+
    '<div class="plan-note">الأرقام اللي تحت <b>مقترحة</b> وقابلة للتعديل: عدّل عدد أسابيع كل ترم، وعدد الحصص الأسبوعية لأي مادة، والجدول بيتوزّع لوحده، والتعديل بيتحفظ على الجهاز. ولو المقرر أقل من أسابيع الترم، الدروس بتتوزّع على الترم كله بتباعد منتظم بدل ما تتكدّس في الأول. والدرس محسوب هنا حصة واحدة، فلو الدرس بياخد أكتر من حصة زوّد عدد الحصص.</div>'+
    '<div class="plan-grid"><label for="pw1">أسابيع الترم الأول</label><input class="pin" id="pw1" type="number" min="1" max="30" step="1" value="'+p.w1+'">'+
    '<label for="pw2">أسابيع الترم الثاني</label><input class="pin" id="pw2" type="number" min="1" max="30" step="1" value="'+p.w2+'"></div>'+
    '<p class="note" style="margin:8px 0 0">عدد الحصص الأسبوعية لكل مادة (الخانة الصغيرة):</p>'+
    rows+
    '<div class="sec-title" style="margin:18px 0 8px;font-size:18px">جدول الترم الأول أسبوعًا بأسبوع</div>'+
    planWeeks(g,1)+
    '<div class="sec-title" style="margin:18px 0 8px;font-size:18px">جدول الترم الثاني أسبوعًا بأسبوع</div>'+
    planWeeks(g,2)+
    '</div></main>'+SIG);
}
