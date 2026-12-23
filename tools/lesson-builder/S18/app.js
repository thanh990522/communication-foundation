/* =========================================================
   S18 · At the Clinic & Pharmacy — lesson activities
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

/* ---------- warm-up: where should you go? */
function whereInit(){
  let right=0; const sc=document.getElementById('whN');
  document.querySelectorAll('.whc').forEach(c=>c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ if(c.dataset.done) return; c.dataset.done=1;
    const ans=String(DATA.WHERE[+c.dataset.w][2]); c.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.p===ans) x.classList.add('ok'); });
    if(b.dataset.p!==ans) b.classList.add('no'); else right++; sc.textContent=`${right} / ${DATA.WHERE.length}`; }));
}
/* ---------- medicine label */
function labelInit(){
  const out=document.getElementById('lqOut');
  document.querySelectorAll('.lqb').forEach(b=>b.onclick=()=>{ const [ic,q,a,k]=DATA.LABEL_Q[+b.dataset.q];
    document.querySelectorAll('.lqb').forEach(x=>x.classList.toggle('on',x===b)); document.querySelectorAll('.lbl').forEach(l=>l.classList.remove('hit'));
    out.innerHTML=`<div class="lqq">${ic} ${esc(q)}</div><button class="btn sm y" id="lqShow">👁 Check</button>`;
    document.getElementById('lqShow').onclick=()=>{ document.querySelector(`.lbl[data-k="${k}"]`).classList.add('hit'); out.innerHTML=`<div class="lqq">${ic} ${esc(q)}</div><div class="lqa">✅ ${esc(a)}</div>`; playQueue(['LQ_'+b.dataset.q]); }; });
}
/* ---------- -teen or -ty? */
function hearInit(){
  const $=id=>document.getElementById(id); let cur=null, right=0, total=0, answered=true;
  $('hlPlay').onclick=e=>{ if(answered||!cur){ const i=Math.floor(Math.random()*DATA.HEAR.length), v=Math.random()<.5?'a':'b'; cur={i,v}; answered=false; $('hlFb').innerHTML='<span class="muted">-teen or -ty?</span>'; document.querySelectorAll('.hlo').forEach(b=>b.classList.remove('ok','no')); }
    playQueue([`HR_${cur.i}_${cur.v}`],null,0,e.currentTarget); };
  document.querySelectorAll('.hlo').forEach(b=>b.onclick=()=>{ if(!cur||answered) return; answered=true; total++; const ok=b.dataset.h===cur.v; if(ok) right++;
    document.querySelector(`.hlo[data-h="${cur.v}"]`).classList.add('ok'); if(!ok) b.classList.add('no');
    const pair=DATA.HEAR[cur.i]; $('hlFb').innerHTML=`${ok?'✅':'❌'} <b>${esc(cur.v==='a'?pair[0]:pair[1])}</b><small>${esc(pair[0])} · ${esc(pair[1])}</small>`; $('hlS').textContent=`${right} / ${total}`; });
}
/* ---------- deck helper (role-play / label race) */
function deck(prefix,list,render,ex,empty){
  const $=id=>document.getElementById(id); let order=shuffle([...list.keys()]), k=-1;
  const left=()=>$(prefix+'Left').textContent=`${order.length-k-1} ${prefix==='rc'?'signs':'cards'}`;
  $(prefix+'Deal').onclick=()=>{ if(k>=order.length-1){ order=shuffle(order); k=-1; } k++; const c=$(prefix+'Card'); c.innerHTML=render(list[order[k]]);
    c.classList.remove('deal'); void c.offsetWidth; c.classList.add('deal'); $(ex.out).innerHTML=''; left(); };
  $(ex.btn).onclick=()=>{ if(k<0) return; $(ex.out).innerHTML=ex.fmt(list[order[k]]); };
  return ()=>{ order=shuffle(order); k=-1; $(prefix+'Card').innerHTML=empty; $(ex.out).innerHTML=''; left(); };
}
function medsInit(){
  const reset=deck('md',DATA.MEDS,([em,n,d,o,l,s])=>`<span class="pre">${em}</span><b>${esc(n)}</b><div class="mdinfo"><span>🔢 <i>${esc(d)}</i></span><span>⏰ <i>${esc(o)}</i></span><span>📅 <i>${esc(l)}</i></span><span>⚠️ <i>${esc(s)}</i></span></div>`,
    {btn:'mdEx',out:'mdExT',fmt:x=>'🗣 “'+esc(x[6])+'”'},'<span class="muted">The pharmacist reads the card. The customer asks the questions.</span>');
  document.getElementById('mdReset').onclick=reset;
}
function labelRaceInit(){
  const $=id=>document.getElementById(id); let sc={A:0,B:0};
  const reset=deck('rc',DATA.LRACE,([em,l,q])=>`<span class="pre">${em}</span><span class="lrl">${esc(l)}</span><span class="rct2">${esc(q)}</span>`,{btn:'rcShow',out:'rcAns',fmt:x=>'✅ “'+esc(x[3])+'”'},
    '<span class="muted">Click “Next label”. The first team to answer in a full sentence wins the point.</span>');
  document.querySelectorAll('[data-rc]').forEach(b=>b.onclick=()=>{ sc[b.dataset.rc]++; $('rc'+b.dataset.rc).textContent=sc[b.dataset.rc]; });
  $('rcReset').onclick=()=>{ sc={A:0,B:0}; $('rcA').textContent=0; $('rcB').textContent=0; reset(); };
}
/* ---------- four situations */
function situInit(){
  document.querySelectorAll('.sit').forEach(s=>{ s.querySelector('.sib').onclick=()=>s.classList.toggle('show'); s.querySelector('input').onchange=e=>s.classList.toggle('done',e.target.checked); });
  const el=document.getElementById('siTime'); let run=null;
  document.getElementById('siT').onclick=()=>{ clearInterval(run); let t=30; el.classList.remove('end'); el.textContent='0:30'; run=setInterval(()=>{ t--; el.textContent='0:'+String(t).padStart(2,'0'); if(t<=0){ clearInterval(run); el.textContent="Time's up!"; beep(); } },1000); };
}
/* ---------- pharmacy conversation: listener ticks */
function talkCheckInit(){
  const $=id=>document.getElementById(id), cbs=[...document.querySelectorAll('.tcl input')];
  const upd=()=>{ const n=cbs.filter(c=>c.checked).length; $('tcN').textContent=`${n} / ${cbs.length}`; $('tcN').classList.toggle('done',n===cbs.length); };
  cbs.forEach(c=>c.addEventListener('change',upd)); $('tcReset').onclick=()=>{ cbs.forEach(c=>c.checked=false); upd(); }; upd();
  $('tkStart').onclick=talkTimer;
}
/* ---------- my medicine card */
function medCardInit(){
  const $=id=>document.getElementById(id);
  $('mcMake').onclick=()=>{ const v=DATA.MED_CARD.map((_,i)=>$('mc'+i).value.trim().replace(/([^.]{2})[.!]+$/,'$1'));
    if(!v[0]||!v[1]||!v[2]){ $('mcTx').innerHTML='<span class="muted">Write the medicine, the dose and how often.</span>'; return; }
    const verb=/drop|cream|spray|gel/i.test(v[0]+' '+v[1])?'use':'take';
    const side=!v[5]||/^(no|none|nothing)/i.test(v[5])?'No common side effects.':`Possible side effects: ${esc(v[5])}.`;
    $('mcTx').innerHTML=[`<b>💊 ${esc(v[0])}</b>`, `I ${verb} ${esc(v[1])} ${esc(v[2])}${v[3]?', '+esc(v[3]):''}.`, v[4]?`I ${verb} it ${esc(v[4])}.`:'', side]
      .filter(Boolean).map(l=>`<p>${l}</p>`).join(''); };
}

/* =========================================================
   INIT
   ========================================================= */
window.TK_SECS=120;
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['💊','dose'],['⚪','tablet'],['2️⃣','twice a day'],['⚠️','side effect'],['📄','prescription'],['👩‍⚕️','pharmacist'],['📅','appointment'],['🚑','emergency']]);
  buildCloud('cloud2',[['🤒','symptom'],['🤕','headache'],['😴','rest'],['🚫','avoid'],['📅','appointment'],['💊','tablet'],['⚠️','side effect'],['👩‍⚕️','pharmacist']]);
  whereInit(); labelInit(); buildDialogue(); setupCard(); hearInit(); medsInit(); situInit(); talkCheckInit(); medCardInit(); labelRaceInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.lkbox,.whc')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
  const $=id=>document.getElementById(id);
  document.querySelectorAll('[data-flipall]').forEach(b=>b.onclick=()=>flipAll(b,true));
  document.querySelectorAll('[data-flipreset]').forEach(b=>b.onclick=()=>flipAll(b,false));
  document.querySelectorAll('[data-rep]').forEach(b=>b.onclick=()=>repeatQueue(b));
  $('dlgPlay').onclick=e=>playDialogue(e.currentTarget);
  $('dlgStop').onclick=stopAll;
  $('dlgScript').onclick=e=>{ const sc=$('script'); sc.classList.toggle('blur'); e.currentTarget.textContent=sc.classList.contains('blur')?'👁 Show script':'🙈 Hide script'; };
  window.addEventListener('resize',fit); document.addEventListener('fullscreenchange',fit); fit();
  const h=parseInt((location.hash||'').slice(1)); go(isNaN(h)?0:h-1);
});
