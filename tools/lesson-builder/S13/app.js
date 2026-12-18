/* =========================================================
   S13 · Plans, Goals & Intentions — lesson activities
   (DATA is injected by build.py from content.py)
   ========================================================= */
const DATA = /*DATA_JSON*/;
const pbtn = (id,cls) => `<button class="play sm${cls?' '+cls:''}" data-a="${id}">${PLAY_SVG}</button>`;
const norm = s => String(s).toLowerCase().replace(/[\s\-–.,!?'’]+/g,'').trim();
function hl(i){ document.querySelectorAll('#script .ln').forEach((l,k)=>l.classList.toggle('now',k===i)); }


/* ---------- cover cloud */
function buildCloud(id,words){
  const el=document.getElementById(id); if(!el) return;
  words=words||[['🕒','3:30'],['📅','Friday'],['🗓','schedule'],['✅','confirm'],['🔁','reschedule'],['⏰','deadline'],['📞','call'],['🟢','free']];
  const pos=[[20,10,-6],[230,0,5],[110,120,8],[300,140,-6],[10,250,4],[200,270,-8],[60,380,-4],[260,390,6]];
  el.innerHTML=words.map((w,i)=>`<div class="wtag" style="left:${pos[i][0]}px;top:${pos[i][1]}px;transform:rotate(${pos[i][2]}deg);background:${i%3===0?'var(--yellow)':i%3===1?'var(--blue)':'var(--navy)'};color:${i%3===0?'var(--navy)':i%3===1?'#fff':'var(--yellow)'}"><span>${w[0]}</span>${w[1]}</div>`).join('');
}

/* ---------- flip cards */
document.addEventListener('click',e=>{
  if(e.target.closest('button,a,input')) return;
  const f=e.target.closest('[data-flip]'); if(f) f.classList.toggle('on');
});
function flipAll(btn,on){ btn.closest('.slide').querySelectorAll('[data-flip]').forEach(f=>f.classList.toggle('on',on)); }
/* ---------- multiple-choice rows (collocation check · map) */
function setupMC(pre,items,scoreId,aid){
  let n=0; const score=()=>document.getElementById(scoreId).textContent=`✓ ${n} / ${items.length}`;
  document.querySelectorAll(`[data-${pre}]`).forEach(b=>b.onclick=()=>{
    const i=+b.dataset[pre], box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1;
    const ans=items[i][2];
    box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); });
    if(b.dataset.o!==ans) b.classList.add('no'); else n++;
    const g=document.querySelector(`#${pre}q${i} .gap`); if(g) g.textContent=ans; score(); play(`${aid}_${i}`);
  });
  return ()=>{ n=0; score(); document.querySelectorAll(`[id^="${pre}q"] .co`).forEach(c=>{ delete c.dataset.done; c.querySelectorAll('.opt').forEach(o=>o.classList.remove('ok','no')); }); document.querySelectorAll(`[id^="${pre}q"] .gap`).forEach(g=>g.textContent='___'); };
}
/* ---------- listen & repeat (gap for students to repeat) */
function repeatQueue(btn){
  const ids=btn.dataset.rep.split(','), slide=btn.closest('.slide');
  const mark=k=>{ slide.querySelectorAll('.now').forEach(x=>x.classList.remove('now')); if(k>=0){ const el=slide.querySelector(`[data-a="${ids[k]}"]`); el&&el.classList.add('now'); } };
  playQueue(ids,mark,1900,btn).then(()=>mark(-1));
}
/* ---------- listening (real recording) */
function buildListen(){
  const L=DATA.LISTEN;
  document.getElementById('lgist').innerHTML=`<div class="lq"><span class="n">1</span><span class="qt">${esc(L.gist[0])}</span><div class="co">${L.gist[1].map(o=>`<button class="opt" data-lg="${esc(o)}">${esc(o)}</button>`).join('')}</div></div>`;
  document.getElementById('ldetail').innerHTML=L.detail.map(([s,opts,ans],i)=>`<div class="lq" id="ld${i}"><span class="n">${i+2}</span><span class="qt">${esc(s).replace('___','<span class="gap">___</span>')}</span><div class="co">${opts.map(o=>`<button class="opt" data-ld="${i}" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div></div>`).join('')
    + L.times.map(([s,ans],i)=>`<div class="lq"><span class="n">${i+2+L.detail.length}</span><span class="qt">${esc(s).replace('___',`<input class="tin" id="lt${i}" autocomplete="off" spellcheck="false">`)}</span><span class="tans" id="lta${i}"></span></div>`).join('');
  document.querySelectorAll('[data-lg]').forEach(b=>b.onclick=()=>{ const box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.lg===L.gist[2]) x.classList.add('ok'); }); if(b.dataset.lg!==L.gist[2]) b.classList.add('no'); });
  document.querySelectorAll('[data-ld]').forEach(b=>b.onclick=()=>{
    const i=+b.dataset.ld, box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1;
    const ans=L.detail[i][2]; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); });
    if(b.dataset.o!==ans) b.classList.add('no'); { const g=document.querySelector('#ld'+i+' .gap'); if(g) g.textContent=ans; }
  });
}
function listenCheck(){ DATA.LISTEN.times.forEach(([s,ans],i)=>{ const el=document.getElementById('lt'+i), ok=ans.map(norm).includes(norm(el.value)); el.classList.toggle('ok',ok); el.classList.toggle('no',!ok&&el.value!==''); document.getElementById('lta'+i).textContent=ans[0]; }); }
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
let tkRun=null;
function talkTimer(){
  const el=document.getElementById('tkTime'), bar=document.getElementById('tkBar'); const T0=window.TK_SECS||90; let t=T0; clearInterval(tkRun);
  const draw=()=>{ el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); bar.style.width=(t/T0*100)+'%'; }; draw();
  tkRun=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(tkRun); el.textContent="Time's up!"; beep(); } },1000);
}
/* ---------- appointment card */
function setupCard(){
  const nm=v=>String(v).toLowerCase().replace(/[\s\-.,'’]+/g,'').replace(/^the/,'');
  const check=show=>DATA.CARD.forEach(([l,a,ok],i)=>{ const el=document.getElementById('cf'+i), good=ok.map(nm).includes(nm(el.value))||nm(el.value)===nm(a);
    el.classList.toggle('ok',good); el.classList.toggle('no',!good&&el.value!==''); document.getElementById('cfa'+i).textContent=show?a:''; });
  document.getElementById('cfCheck').onclick=()=>check(false); document.getElementById('cfShow').onclick=()=>check(true);
}
function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }

/* ---------- warm-up: vision board (pick 3) */
function visionInit(){
  const $=id=>document.getElementById(id); let pick=[];
  const draw=()=>{ document.querySelectorAll('.vbc').forEach(b=>b.classList.toggle('on',pick.includes(+b.dataset.vb))); $('vbN').textContent=`${pick.length} / 3`;
    $('vbTx').innerHTML=pick.length?pick.map((i,k)=>`<p>${DATA.BOARD[i][0]} <b>${k?'I also want to':'Next year, I want to'}</b> ${esc(DATA.BOARD[i][1])}.</p>`).join(''):'<span class="muted">Click 3 goals on the board.</span>'; };
  document.querySelectorAll('.vbc').forEach(b=>b.onclick=()=>{ const i=+b.dataset.vb, k=pick.indexOf(i); if(k>=0) pick.splice(k,1); else if(pick.length<3) pick.push(i); draw(); });
  $('vbReset').onclick=()=>{ pick=[]; draw(); }; draw();
}
/* ---------- 12-month timeline reveal */
function timelineInit(){
  const $=id=>document.getElementById(id);
  const show=i=>{ document.querySelector(`.tlp[data-tl="${i}"]`).classList.add('on'); $('tlx'+i).classList.add('on'); };
  document.querySelectorAll('.tlp').forEach(b=>b.onclick=()=>show(+b.dataset.tl));
  $('tlAll').onclick=()=>DATA.TIMELINE.forEach((_,i)=>show(i));
  $('tlReset').onclick=()=>document.querySelectorAll('.tlp,.tlx').forEach(x=>x.classList.remove('on'));
}
/* ---------- find someone who… */
function findInit(){
  const $=id=>document.getElementById(id), ins=[...document.querySelectorAll('.fwin')];
  const upd=()=>{ const n=ins.filter(i=>i.value.trim()).length; $('fwN').textContent=`${n} / ${ins.length} names`; ins.forEach(i=>i.closest('.fwc').classList.toggle('on',!!i.value.trim())); };
  ins.forEach(i=>i.addEventListener('input',upd)); upd();
  $('fwStart').onclick=miniTimer('ttTime','ttBar',180);
}
/* ---------- plan builder */
function planInit(){
  const $=id=>document.getElementById(id), E={goal:'',reason:'',time:'',und:'',step:[]}; let st=JSON.parse(JSON.stringify(E));
  const draw=()=>{ document.querySelectorAll('.pbo').forEach(b=>{ const k=b.dataset.pb, v=b.dataset.v; const on=k==='step'?st.step.includes(v):st[k]===v; b.classList.toggle('sel',on); b.dataset.k=k==='step'&&on?st.step.indexOf(v)+1:''; });
    if(!st.goal&&!st.reason&&!st.time&&!st.und&&!st.step.length){ $('pbTx').innerHTML='<span class="muted">Choose a goal, a reason, two steps, a time and one thing you haven\'t decided.</span>'; return; }
    const g=v=>v?esc(v):'<span class="muted">…</span>';
    $('pbTx').innerHTML=[`<b>My main goal is to</b> ${g(st.goal)}, <b>because</b> ${g(st.reason)}.`,
      `<b>First, I'm going to</b> ${g(st.step[0])}. <b>After that, I'm planning to</b> ${g(st.step[1])}.`,
      `<b>Finally, I hope to</b> ${g(st.goal)} ${g(st.time)}. <b>I haven't decided</b> ${g(st.und)} <b>yet.</b>`].map(l=>`<p>${l}</p>`).join(''); };
  document.querySelectorAll('.pbo').forEach(b=>b.onclick=()=>{ const k=b.dataset.pb, v=b.dataset.v;
    if(k==='step'){ const i=st.step.indexOf(v); if(i>=0) st.step.splice(i,1); else if(st.step.length<2) st.step.push(v); } else st[k]=st[k]===v?'':v; draw(); });
  $('pbReset').onclick=()=>{ st=JSON.parse(JSON.stringify(E)); draw(); }; draw();
}
/* ---------- 90-second checklist */
function checkInit(){
  const $=id=>document.getElementById(id), cbs=[...document.querySelectorAll('.tcl input')];
  const upd=()=>{ const n=cbs.filter(c=>c.checked).length; $('tcN').textContent=`${n} / ${cbs.length}`; $('tcN').classList.toggle('done',n===cbs.length); };
  cbs.forEach(c=>c.addEventListener('change',upd)); $('tcReset').onclick=()=>{ cbs.forEach(c=>c.checked=false); upd(); }; upd();
}
/* ---------- goal card */
function goalInit(){
  const $=id=>document.getElementById(id);
  $('gcMake').onclick=()=>{ const v=DATA.GOAL_CARD.map((_,i)=>$('gc'+i).value.trim()), nm=v[3]||'friend';
    if(!v[0]){ $('gcTx').innerHTML='<span class="muted">Write your English goal first.</span>'; return; }
    $('gcTx').innerHTML=[`Hi ${esc(nm)}! I have a new English goal. 🎯`, `My main goal is to ${esc(v[0])}.`,
      v[1]?`The first step is to ${esc(v[1])}.`:'', v[2]?`I'm going to start ${esc(v[2])}.`:'', 'Can you check on me next week? 😊'].filter(Boolean).map(l=>`<p>${l}</p>`).join(''); };
}
/* ---------- game: fix it! */
function fixInit(){
  const $=id=>document.getElementById(id), N=DATA.FIXIT.length; let r=-1, score=0, done=true, order=shuffle([...Array(N).keys()]);
  const upd=()=>{ $('fxN').textContent=`Sentence ${Math.max(r+1,0)} / ${N}`; $('fxScore').textContent='Score: '+score; };
  $('fxGo').onclick=()=>{ if(!done) return;
    if(r>=N-1){ $('fxQ').innerHTML=`<b>🏆 Finished!</b><span>Score: ${score} / ${N}</span>`; $('fxO').innerHTML=''; r=-1; score=0; order=shuffle(order); $('fxGo').textContent='Next sentence →'; return; }
    r++; done=false; const [w,opts,ans]=DATA.FIXIT[order[r]];
    $('fxQ').innerHTML=`<s>${esc(w)}</s><span>Which sentence is correct?</span>`;
    $('fxO').innerHTML=shuffle(opts).map(o=>`<button class="opt fxo" data-o="${esc(o)}">${esc(o)}</button>`).join(''); upd();
    $('fxO').querySelectorAll('.fxo').forEach(b=>b.onclick=()=>{ if(done) return; done=true; const ok=b.dataset.o===ans; if(ok) score++;
      $('fxO').querySelectorAll('.fxo').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); }); if(!ok) b.classList.add('no');
      $('fxQ').querySelector('span').textContent=ok?'✅ Correct! Now say it aloud.':'❌ Not quite — read the green one aloud.'; upd(); $('fxGo').textContent=r>=N-1?'🏆 See score':'Next sentence →'; }); };
  upd();
}
function miniTimer(tId,bId,secs){ let t=secs, run=null; const el=document.getElementById(tId), bar=document.getElementById(bId);
  const draw=()=>{ el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); bar.style.width=(t/secs*100)+'%'; };
  return ()=>{ clearInterval(run); t=secs; draw(); run=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(run); el.textContent="Time's up!"; beep(); } },1000); }; }

/* =========================================================
   INIT
   ========================================================= */
window.TK_SECS=90;
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['🎯','goal'],['📚','course'],['💰','save up'],['📈','improve'],['💼','apply'],['🚚','move'],['🤝','volunteer'],['💡','intention']]);
  buildCloud('cloud2',[['💌','invitation'],['🟢','available'],['📅','arrange'],['❌','cancel'],['✅','accept'],['🙏','decline'],['👥','join'],['⏰','convenient']]);
  visionInit(); timelineInit(); buildDialogue(); setupCard(); findInit(); planInit(); checkInit(); goalInit(); fixInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.tlgrid,.lkbox')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
  const $=id=>document.getElementById(id);
  document.querySelectorAll('[data-flipall]').forEach(b=>b.onclick=()=>flipAll(b,true));
  document.querySelectorAll('[data-flipreset]').forEach(b=>b.onclick=()=>flipAll(b,false));
  document.querySelectorAll('[data-rep]').forEach(b=>b.onclick=()=>repeatQueue(b));
  $('dlgPlay').onclick=e=>playDialogue(e.currentTarget);
  $('dlgStop').onclick=stopAll;
  $('dlgScript').onclick=e=>{ const sc=$('script'); sc.classList.toggle('blur'); e.currentTarget.textContent=sc.classList.contains('blur')?'👁 Show script':'🙈 Hide script'; };
  $('tkStart').onclick=talkTimer;
  window.addEventListener('resize',fit); document.addEventListener('fullscreenchange',fit); fit();
  const h=parseInt((location.hash||'').slice(1)); go(isNaN(h)?0:h-1);
});
