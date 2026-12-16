/* =========================================================
   S12 · Checkpoint 1: Everyday Life Simulation — lesson activities
   (DATA is injected by build.py from content.py)
   ========================================================= */
const DATA = /*DATA_JSON*/;
function hl(i){ document.querySelectorAll('#script .ln').forEach((l,k)=>l.classList.toggle('now',k===i)); }
const pick=a=>a[Math.floor(Math.random()*a.length)];
function pickNew(a,cur){ if(a.length<2) return 0; let i; do{ i=Math.floor(Math.random()*a.length); }while(i===cur); return i; }

/* ---------- cover cloud */
function buildCloud(id,words){
  const el=document.getElementById(id); if(!el) return;
  const pos=[[20,10,-6],[230,0,5],[110,120,8],[300,140,-6],[10,250,4],[200,270,-8],[60,380,-4],[260,390,6]];
  el.innerHTML=words.map((w,i)=>`<div class="wtag" style="left:${pos[i][0]}px;top:${pos[i][1]}px;transform:rotate(${pos[i][2]}deg);background:${i%3===0?'var(--yellow)':i%3===1?'var(--blue)':'var(--navy)'};color:${i%3===0?'var(--navy)':i%3===1?'#fff':'var(--yellow)'}"><span>${w[0]}</span>${w[1]}</div>`).join('');
}

/* ---------- flip cards */
document.addEventListener('click',e=>{
  if(e.target.closest('button,a,input')) return;
  const f=e.target.closest('[data-flip]'); if(f) f.classList.toggle('on');
});
function flipAll(btn,on){ btn.closest('.slide').querySelectorAll('[data-flip]').forEach(f=>f.classList.toggle('on',on)); }
/* ---------- listen & repeat */
function repeatQueue(btn){
  const ids=btn.dataset.rep.split(','), slide=btn.closest('.slide');
  const mark=k=>{ slide.querySelectorAll('.now').forEach(x=>x.classList.remove('now')); if(k>=0){ const el=slide.querySelector(`[data-a="${ids[k]}"]`); el&&el.classList.add('now'); } };
  playQueue(ids,mark,2200,btn).then(()=>mark(-1));
}
/* ---------- model dialogue */
function buildDialogue(){
  const sc=document.getElementById('script');
  sc.innerHTML=DATA.DIALOGUE.map(([w,t],i)=>`<div class="ln" data-ln="${i}"><span class="who ${w===Object.keys(DATA.DLG_NAMES)[0]?'R':'S'}">${w}</span><span class="tx">${esc(t)}</span>${dl('DLG_'+i)}</div>`).join('');
  sc.querySelectorAll('.ln').forEach(l=>l.addEventListener('click',ev=>{ if(ev.target.closest('a')) return; const i=+l.dataset.ln; playQueue(['DLG_'+i],k=>hl(k<0?-1:i)); }));
  document.getElementById('dlgDl').innerHTML=dl('DLG_ALL','Full dialogue (MP3)');
  document.getElementById('dq').innerHTML=DATA.DLG_Q.map(([q,opts,ans],i)=>`<div class="lq"><span class="n">${i+1}</span><span class="qt">${esc(q)}</span><div class="co">${opts.map(o=>`<button class="opt" data-dq="${i}" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div></div>`).join('');
  document.querySelectorAll('[data-dq]').forEach(b=>b.onclick=()=>{ const i=+b.dataset.dq, box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1; const ans=DATA.DLG_Q[i][2]; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); }); if(b.dataset.o!==ans) b.classList.add('no'); });
}
function playDialogue(btn){ playQueue(DATA.DIALOGUE.map((_,i)=>'DLG_'+i),i=>{ hl(i); if(i>=0){ const el=document.querySelector('#script .ln[data-ln="'+i+'"]'); el&&el.scrollIntoView({block:'nearest'}); } },450,btn); }
function setupCard(){
  const nm=v=>String(v).toLowerCase().replace(/[\s\-.,'’:]+/g,'').replace(/^the/,'');
  const check=show=>DATA.CARD.forEach(([l,a,ok],i)=>{ const el=document.getElementById('cf'+i), good=ok.map(nm).includes(nm(el.value))||nm(el.value)===nm(a);
    el.classList.toggle('ok',good); el.classList.toggle('no',!good&&el.value!==''); document.getElementById('cfa'+i).textContent=show?a:''; });
  document.getElementById('cfCheck').onclick=()=>check(false); document.getElementById('cfShow').onclick=()=>check(true);
}
/* ---------- timers (one per simulation slide) */
const tkRun={};
function startTimer(btn){
  const lab=btn.dataset.tk, T0=+btn.dataset.secs, el=document.getElementById('tkTime'+lab), bar=document.getElementById('tkBar'+lab); let t=T0; clearInterval(tkRun[lab]);
  const draw=()=>{ el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); bar.style.width=(t/T0*100)+'%'; }; draw();
  tkRun[lab]=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(tkRun[lab]); el.textContent="Time's up!"; beep(); } },1000);
}
/* ---------- warm-up: 11 quick questions */
function warmInit(){
  const cards=[...document.querySelectorAll('[data-wq]')]; let cur=-1;
  cards.forEach(c=>c.addEventListener('click',e=>{ if(e.target.closest('button')) return; cards.forEach(x=>x.classList.remove('hot')); c.classList.add('hot','done'); }));
  document.getElementById('wqPick').onclick=()=>{ const left=cards.filter(c=>!c.classList.contains('done')); const pool=left.length?left:cards; const c=pick(pool);
    cards.forEach(x=>x.classList.remove('hot')); c.classList.add('hot','done'); play('WQ_'+c.dataset.wq); };
  document.getElementById('wqReset').onclick=()=>cards.forEach(c=>c.classList.remove('hot','done'));
}
/* ---------- grammar clinic */
function fixInit(){
  const rows=[...document.querySelectorAll('[data-fx]')];
  rows.forEach(r=>r.addEventListener('click',e=>{ if(e.target.closest('button')) return; if(!r.classList.contains('on')){ r.classList.add('on'); play('FX_'+r.dataset.fx); } }));
  document.getElementById('fxAll').onclick=()=>rows.forEach(r=>r.classList.add('on'));
  document.getElementById('fxReset').onclick=()=>rows.forEach(r=>r.classList.remove('on'));
}
/* ---------- repair practice */
function repairInit(){
  let n=0; const sc=()=>document.getElementById('rqScore').textContent=`✓ ${n} / ${DATA.REPAIR_Q.length}`;
  document.querySelectorAll('[data-rq]').forEach(b=>b.onclick=()=>{ const i=+b.dataset.rq, box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1;
    const ans=DATA.REPAIR_Q[i][2]; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); }); if(b.dataset.o!==ans) b.classList.add('no'); else n++; sc(); });
  document.getElementById('rqReset').onclick=()=>{ n=0; sc(); document.querySelectorAll('.rq .co').forEach(c=>{ delete c.dataset.done; c.querySelectorAll('.opt').forEach(o=>o.classList.remove('ok','no')); }); };
}
/* ---------- test practice (online-test format: one question per screen + palette) */
function tpInit(){
  const T=DATA.TEST_PRACTICE, $=id=>document.getElementById(id); let cur=0, n=0;
  const qs=[...document.querySelectorAll('.tpq')], dots=[...document.querySelectorAll('[data-tpgo]')];
  const show=i=>{ cur=i; qs.forEach((q,k)=>q.classList.toggle('on',k===i)); dots.forEach(d=>d.classList.toggle('cur',+d.dataset.tpgo===i)); $('tpPrev').disabled=i===0; $('tpNext').disabled=i===T.length-1; };
  const sc=()=>$('tpScore').textContent=`✓ ${n} / ${T.length}`;
  dots.forEach(d=>d.onclick=()=>show(+d.dataset.tpgo));
  $('tpPrev').onclick=()=>cur>0&&show(cur-1); $('tpNext').onclick=()=>cur<T.length-1&&show(cur+1);
  document.querySelectorAll('[data-tp]').forEach(b=>b.onclick=()=>{ const i=+b.dataset.tp, q=b.closest('.tpq'); if(q.dataset.done) return; q.dataset.done=1;
    const a=T[i][4], ok=+b.dataset.o===a; q.querySelectorAll('.opt').forEach(x=>{ if(+x.dataset.o===a) x.classList.add('ok'); }); if(!ok) b.classList.add('no'); else n++;
    q.classList.add('shown'); dots.find(d=>+d.dataset.tpgo===i).classList.add(ok?'ok':'no'); sc(); });
  $('tpReset').onclick=()=>{ n=0; sc(); qs.forEach(q=>{ delete q.dataset.done; q.classList.remove('shown'); q.querySelectorAll('.opt').forEach(o=>o.classList.remove('ok','no')); }); dots.forEach(d=>d.classList.remove('ok','no')); show(0); };
  show(0);
}
/* ---------- simulation 1: student card */
function sim1Init(){
  let cur=-1; const $=id=>document.getElementById(id);
  $('s1New').onclick=()=>{ cur=pickNew(DATA.SIM1_CARDS,cur); const [nm,em,rt,ar,th,bz,mv]=DATA.SIM1_CARDS[cur];
    $('s1Card').innerHTML=`<div class="rh">🪪 Student card ${cur+1} / ${DATA.SIM1_CARDS.length}</div><dl>
      <dt>Name</dt><dd>${esc(nm)}</dd><dt>Email</dt><dd>${esc(em)}</dd><dt>Weekdays</dt><dd>${esc(rt)}</dd>
      <dt>Area</dt><dd>${esc(ar)} · near: ${esc(th)}</dd><dt>Busy</dt><dd>Saturday — ${esc(bz)}</dd><dt>Free</dt><dd>${esc(mv)}</dd></dl>`;
    const c=$('s1Card'); c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); };
}
/* ---------- simulation 2: four stops */
function sim2Init(){
  let stop=0; const cur={}; const $=id=>document.getElementById(id);
  const show=k=>{ stop=k; document.querySelectorAll('[data-stop]').forEach(b=>b.classList.toggle('on',+b.dataset.stop===k)); document.querySelectorAll('[data-pane]').forEach(p=>p.classList.toggle('on',+p.dataset.pane===k));
    $('s2Card').innerHTML=`<div class="rh">${DATA.STOPS[k].em} ${esc(DATA.STOPS[k].name)}</div><p class="muted">Click “New card”.</p>`; };
  document.querySelectorAll('[data-stop]').forEach(b=>b.onclick=()=>show(+b.dataset.stop));
  $('s2New').onclick=()=>{ const s=DATA.STOPS[stop]; cur[stop]=pickNew(s.cards,cur[stop]??-1);
    $('s2Card').innerHTML=`<div class="rh">${s.em} ${esc(s.name)} · card ${cur[stop]+1} / ${s.cards.length}</div><p class="scx">${esc(s.cards[cur[stop]])}</p>`;
    const c=$('s2Card'); c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); };
}
/* ---------- simulation 3: call card + story card */
function sim3Init(){
  let a=-1,b=-1; const $=id=>document.getElementById(id);
  $('s3New').onclick=()=>{ a=pickNew(DATA.CALL_CARDS,a); b=pickNew(DATA.STORY_CARDS,b);
    $('s3Call').innerHTML=`<b>☎️ Call card</b><span>${esc(DATA.CALL_CARDS[a])}</span>`; $('s3Story').innerHTML=`<b>📖 Story card</b><span>${esc(DATA.STORY_CARDS[b])}</span>`;
    document.querySelectorAll('.stgs input').forEach(x=>x.checked=false);
    [$('s3Call'),$('s3Story')].forEach(c=>{ c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }); };
}
/* ---------- wrap-up self-check */
function candoInit(){
  const boxes=[...document.querySelectorAll('.cd input')], sc=()=>document.getElementById('cdScore').textContent=`${boxes.filter(x=>x.checked).length} / ${boxes.length}`;
  boxes.forEach(x=>x.onchange=sc);
}

/* =========================================================
   INIT
   ========================================================= */
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['🏆','challenge'],['✅','complete'],['🔎','clarify'],['🗣','explain'],['💡','solution'],['😎','confident'],['🤝','interaction'],['📝','feedback']]);
  buildCloud('cloud2',[['🎯','goal'],['📚','course'],['💰','save up'],['📈','improve'],['💼','apply'],['🚚','move'],['🤝','volunteer'],['💡','intention']]);
  warmInit(); fixInit(); repairInit(); tpInit(); buildDialogue(); setupCard(); sim1Init(); sim2Init(); sim3Init(); candoInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]) return; if(b.closest('.fgrid,.bkgrid,.wqgrid,.fxgrid,.lkbox')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
  const $=id=>document.getElementById(id);
  document.querySelectorAll('[data-flipall]').forEach(b=>b.onclick=()=>flipAll(b,true));
  document.querySelectorAll('[data-flipreset]').forEach(b=>b.onclick=()=>flipAll(b,false));
  document.querySelectorAll('[data-rep]').forEach(b=>b.onclick=()=>repeatQueue(b));
  document.querySelectorAll('[data-tk]').forEach(b=>b.onclick=()=>startTimer(b));
  $('dlgPlay').onclick=e=>playDialogue(e.currentTarget);
  $('dlgStop').onclick=stopAll;
  $('dlgScript').onclick=e=>{ const sc=$('script'); sc.classList.toggle('blur'); e.currentTarget.textContent=sc.classList.contains('blur')?'👁 Show script':'🙈 Hide script'; };
  window.addEventListener('resize',fit); document.addEventListener('fullscreenchange',fit); fit();
  const h=parseInt((location.hash||'').slice(1)); go(isNaN(h)?0:h-1);
});
