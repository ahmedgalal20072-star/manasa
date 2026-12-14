/* ---------------- روابط مهمة */
const LINKS_KEY='manasa_links_v1';
function linksCache(){ try{ return JSON.parse(localStorage.getItem(LINKS_KEY)||'null'); }catch(e){ return null; } }
function linksCard(L){
  const u=String(L.url||'').trim();
  if(!/^https?:\/\//i.test(u)) return '';
  return '<a class="card lnk" href="'+esc(u)+'" target="_blank" rel="noopener">'+
    '<div class="lnk-t">'+esc(L.title||'')+'</div>'+
    (L.note?'<div class="note" style="margin:4px 0 0">'+esc(L.note)+'</div>':'')+
    '<div class="lnk-u">'+esc(u.replace(/^https?:\/\//,''))+' ↗</div></a>';
}
function linksRender(list,msg){
  const box=document.getElementById('linksBox'); if(!box) return;
  const cards=(list||[]).map(linksCard).filter(function(x){ return !!x; }).join('');
  box.innerHTML=cards||('<div class="card"><div class="note" style="margin:0">'+(msg||'ما فيش روابط مضافة لحد الآن.')+'</div></div>');
}
function linksPage(){
  const cached=linksCache();
  setTimeout(function(){
    fetch('links.json',{cache:'no-store'}).then(function(r){ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
      .then(function(d){
        const list=(d&&d.links)||[];
        try{ localStorage.setItem(LINKS_KEY,JSON.stringify(list)); }catch(e){}
        linksRender(list);
      })
      .catch(function(){ linksRender(cached, 'مش قادر أحمّل ملف الروابط دلوقتي — افتح الصفحة والإنترنت شغال.'); });
  },0);
  const first=(cached&&cached.length)?cached.map(linksCard).join(''):'<div class="card"><div class="note" style="margin:0">جارٍ التحميل…</div></div>';
  return page(topHTML('روابط مهمة','#/home')+'<main>'+
    '<div class="card"><div style="font-size:18px;font-weight:900;margin-bottom:6px">روابط مهمة</div>'+
    '<p class="note" style="margin:0">كل بند بيوديك على موقعه في تاب جديد. القائمة بتتقرأ من ملف <b>links.json</b> في المنصة، فأي إضافة بتبان من غير بناء جديد.</p></div>'+
    '<div id="linksBox">'+first+'</div>'+
    '</main>'+SIG);
}
