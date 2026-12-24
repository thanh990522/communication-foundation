/* =========================================================
   S34 · Personal Story & Short Presentation — lesson activities
   (DATA is injected by build.py from content.py)
   ========================================================= */
const DATA = /*DATA_JSON*/;
const norm = s => String(s).toLowerCase().replace(/[\s\-–.,!?'’]+/g,'').trim();
function hl(i){ document.querySelectorAll('#script .ln').forEach((l,k)=>l.classList.toggle('now',k===i)); }
function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }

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
/* ---------- listen & repeat (gap for students to repeat) */
function repeatQueue(btn){
  const ids=btn.dataset.rep.split(','), slide=btn.closest('.slide');
  const mark=k=>{ slide.querySelectorAll('.now').forEach(x=>x.classList.remove('now')); if(k>=0){ const el=slide.querySelector(`[data-a="${ids[k]}"]`); el&&el.classList.add('now'); } };
  playQueue(ids,mark,2600,btn).then(()=>mark(-1));
}

/* ---------- warm-up: good or bad habit? */
function habitsInit(){
  let right=0; const sc=document.getElementById('hbN');
  document.querySelectorAll('.hbc').forEach(c=>c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ if(c.dataset.done) return; c.dataset.done=1;
    const good=DATA.HABITS[+c.dataset.h][2]?'1':'0';
    c.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.v===good) x.classList.add('ok'); });
    if(b.dataset.v!==good) b.classList.add('no'); else right++;
    c.classList.add('show'); sc.textContent=`${right} / ${DATA.HABITS.length}`; }));
}

/* ---------- input: put the talk in order */
function orderInit(){
  const $=id=>document.getElementById(id), cards=[...document.querySelectorAll('.orc')]; let seq=[];
  const draw=()=>cards.forEach(c=>{ const p=seq.indexOf(c); c.querySelector('.orn').textContent=p<0?'':p+1; c.classList.toggle('on',p>=0); });
  const clear=()=>cards.forEach(c=>c.classList.remove('ok','no'));
  cards.forEach(c=>c.onclick=()=>{ clear(); const p=seq.indexOf(c); if(p>=0) seq.splice(p,1); else seq.push(c); draw(); $('orN').textContent=`– / ${cards.length}`; });
  $('orCheck').onclick=()=>{ let n=0; cards.forEach(c=>{ const p=seq.indexOf(c), ok=p===+c.dataset.k; if(p>=0){ c.classList.toggle('ok',ok); c.classList.toggle('no',!ok); } if(ok) n++; }); $('orN').textContent=`${n} / ${cards.length}`; };
  $('orShow').onclick=()=>{ seq=cards.slice().sort((a,b)=>a.dataset.k-b.dataset.k); draw(); cards.forEach(c=>{ c.classList.add('ok'); c.classList.remove('no'); }); };
  $('orReset').onclick=()=>{ seq=[]; draw(); clear(); $('orN').textContent=`– / ${cards.length}`; };
  $('orPlay').onclick=e=>{ const ids=DATA.ORDER.map((_,i)=>'ORD_'+i);
    playQueue(ids,i=>cards.forEach(c=>c.classList.toggle('now',i>=0&&+c.dataset.k===i)),450,e.currentTarget).then(()=>cards.forEach(c=>c.classList.remove('now'))); };
}

/* ---------- model talk (monologue with the parts of the talk) */
const SIGNPOSTS=["I'd like to tell you about",'At first','Then','The turning point came when','As a result','What I learned was','To sum up'];
function signposts(t){ let h=esc(t); SIGNPOSTS.forEach(s=>{ const x=esc(s); if(h.startsWith(x)||h.includes('. '+x)) h=h.replace(x,`<b class="sgn">${x}</b>`); }); return h; }
function buildTalk(){
  const sc=document.getElementById('script'), keys=Object.keys(DATA.TALK_PARTS);
  sc.innerHTML=DATA.TALK.map(([w,t],i)=>`<div class="ln" data-ln="${i}"><span class="who tp${keys.indexOf(w)}">${esc(DATA.TALK_PARTS[w])}</span><span class="tx">${signposts(t)}</span>${dl('DLG_'+i)}</div>`).join('');
  sc.querySelectorAll('.ln').forEach(l=>l.addEventListener('click',ev=>{ if(ev.target.closest('a')) return; const i=+l.dataset.ln; playQueue(['DLG_'+i],k=>hl(k<0?-1:i)); }));
  document.getElementById('dlgDl').innerHTML=dl('DLG_ALL','Full talk (MP3)');
  document.getElementById('dq').innerHTML=DATA.DLG_Q.map(([q,opts,ans],i)=>`<div class="lq"><span class="n">${i+1}</span><span class="qt">${esc(q)}</span><div class="co">${opts.map(o=>`<button class="opt" data-dq="${i}" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div></div>`).join('');
  document.querySelectorAll('[data-dq]').forEach(b=>b.onclick=()=>{ const i=+b.dataset.dq, box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1; const ans=DATA.DLG_Q[i][2]; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); }); if(b.dataset.o!==ans) b.classList.add('no'); });
}
function playTalk(btn){ playQueue(DATA.TALK.map((_,i)=>'DLG_'+i),i=>{ hl(i); if(i>=0){ const el=document.querySelector('#script .ln[data-ln="'+i+'"]'); el&&el.scrollIntoView({block:'nearest'}); } },500,btn); }
function setupCard(){
  const nm=v=>String(v).toLowerCase().replace(/[\s\-.,'’]+/g,'').replace(/^the/,'');
  const check=show=>DATA.CARD.forEach(([l,a,ok],i)=>{ const el=document.getElementById('cf'+i), good=ok.map(nm).includes(nm(el.value))||nm(el.value)===nm(a);
    el.classList.toggle('ok',good); el.classList.toggle('no',!good&&el.value!==''); document.getElementById('cfa'+i).textContent=show?a:''; });
  document.getElementById('cfCheck').onclick=()=>check(false); document.getElementById('cfShow').onclick=()=>check(true);
}

/* ---------- -ed endings: /t/ /d/ /ɪd/ */
function edInit(){
  const $=id=>document.getElementById(id); let cur=null, right=0, total=0, answered=true;
  const IPA={t:'/t/',d:'/d/',id:'/ɪd/'};
  $('edPlay').onclick=e=>{ if(answered||cur===null){ cur=Math.floor(Math.random()*DATA.ED.length); answered=false; $('edFb').innerHTML='<span class="muted">/t/, /d/ or /ɪd/?</span>'; document.querySelectorAll('.edo').forEach(b=>b.classList.remove('ok','no')); }
    playQueue([`ED_${cur}`],null,0,e.currentTarget); };
  document.querySelectorAll('.edo').forEach(b=>b.onclick=()=>{ if(cur===null||answered) return; answered=true; total++; const [w,s]=DATA.ED[cur], ok=b.dataset.h===s; if(ok) right++;
    document.querySelector(`.edo[data-h="${s}"]`).classList.add('ok'); if(!ok) b.classList.add('no');
    $('edFb').innerHTML=`${ok?'✅':'❌'} <b>${esc(w)}</b><small>${IPA[s]}</small>`; $('edS').textContent=`${right} / ${total}`; });
}

/* ---------- deck helper (story cards / signpost race) */
function deck(prefix,list,render,ex,empty){
  const $=id=>document.getElementById(id); let order=shuffle([...list.keys()]), k=-1;
  const left=()=>$(prefix+'Left').textContent=`${order.length-k-1} cards`;
  $(prefix+'Deal').onclick=()=>{ if(k>=order.length-1){ order=shuffle(order); k=-1; } k++; const c=$(prefix+'Card'); c.innerHTML=render(list[order[k]]);
    c.classList.remove('deal'); void c.offsetWidth; c.classList.add('deal'); if(ex) $(ex.out).innerHTML=''; left(); };
  if(ex) $(ex.btn).onclick=()=>{ if(k<0) return; $(ex.out).innerHTML=ex.fmt(list[order[k]]); };
  return ()=>{ order=shuffle(order); k=-1; $(prefix+'Card').innerHTML=empty; if(ex) $(ex.out).innerHTML=''; left(); };
}
function countdown(btn,el,secs){ let run=null; btn.onclick=()=>{ clearInterval(run); let t=secs; const draw=()=>el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); draw();
  run=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(run); el.textContent="Time's up!"; beep(); } },1000); }; }
function topicsInit(){
  const reset=deck('tp',DATA.TOPICS,([em,t,qs])=>`<span class="pre">${em}</span><b>${esc(t)}</b><ul class="tpq">${qs.map(q=>`<li>${esc(q)}</li>`).join('')}</ul>`,null,
    '<span class="muted">Take a card. Think for 30 seconds, then tell your story for 1 minute.</span>');
  document.getElementById('tpReset').onclick=reset;
  countdown(document.getElementById('tpT'),document.getElementById('tpTime'),60);
}
function signRaceInit(){
  const $=id=>document.getElementById(id); let sc={A:0,B:0};
  const reset=deck('rc',DATA.SIGNS,([em,q])=>`<span class="pre">${em}</span><span class="lrl sgq">${esc(q).replace('___','<u>_____</u>')}</span>`,{btn:'rcShow',out:'rcAns',fmt:x=>'✅ “'+esc(x[2])+'”'},
    '<span class="muted">Click “Next card”. The first team to say the full, correct sentence wins the point.</span>');
  document.querySelectorAll('[data-rc]').forEach(b=>b.onclick=()=>{ sc[b.dataset.rc]++; $('rc'+b.dataset.rc).textContent=sc[b.dataset.rc]; });
  $('rcReset').onclick=()=>{ sc={A:0,B:0}; $('rcA').textContent=0; $('rcB').textContent=0; reset(); };
}

/* ---------- plan your talk → the talk with the 7 frames */
function planInit(){
  const $=id=>document.getElementById(id);
  const end=v=>/[.!?]$/.test(v)?v:v+'.';
  $('plMake').onclick=()=>{ const v=DATA.PLAN.map((_,i)=>$('pl'+i).value.trim().replace(/([^.]{2})[.]+$/,'$1'));
    if(!v[0]){ $('plTx').innerHTML='<span class="muted">Write your topic first (box 🎤).</span>'; return; }
    const lines=DATA.PLAN.map(([em,l],i)=>v[i]?`<p><b>${esc(l)}</b> ${esc(end(v[i]))}</p>`:'').filter(Boolean);
    $('plTx').innerHTML=lines.join('')+'<p>Thank you for listening!</p>'; $('plTx').classList.remove('blur'); };
  $('plHide').onclick=()=>$('plTx').classList.toggle('blur');
}

/* ---------- presentation: audience ticks + 3-minute timer */
let tkRun=null;
function talkTimer(){
  const el=document.getElementById('tkTime'), bar=document.getElementById('tkBar'); const T0=window.TK_SECS||90; let t=T0; clearInterval(tkRun);
  const draw=()=>{ el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); bar.style.width=(t/T0*100)+'%'; }; draw();
  tkRun=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(tkRun); el.textContent="Time's up!"; beep(); } },1000);
}
function talkCheckInit(){
  const $=id=>document.getElementById(id), cbs=[...document.querySelectorAll('.tcl input')];
  const upd=()=>{ const n=cbs.filter(c=>c.checked).length; $('tcN').textContent=`${n} / ${cbs.length}`; $('tcN').classList.toggle('done',n===cbs.length); };
  cbs.forEach(c=>c.addEventListener('change',upd)); $('tcReset').onclick=()=>{ cbs.forEach(c=>c.checked=false); upd(); }; upd();
  $('tkStart').onclick=talkTimer;
}
function missionInit(){ document.querySelectorAll('.msn input').forEach(c=>c.onchange=()=>c.closest('.msn').classList.toggle('done',c.checked)); }

/* =========================================================
   INIT
   ========================================================= */
window.TK_SECS=180;
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['🎤','introduction'],['⭐','turning point'],['🖍','highlight'],['💡','lesson'],['📣','message'],['🏆','achievement'],['👥','audience'],['🏁','conclusion']]);
  buildCloud('cloud2',[['🧭','scenario'],['🤝','negotiate'],['❓','clarify'],['✅','confirm'],['🙏','apologise'],['💡','suggest'],['💬','respond'],['🔧','resolve']]);
  habitsInit(); orderInit(); buildTalk(); setupCard(); edInit(); topicsInit(); planInit(); talkCheckInit(); missionInit(); signRaceInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.lkbox,.hbc')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
  const $=id=>document.getElementById(id);
  document.querySelectorAll('[data-flipall]').forEach(b=>b.onclick=()=>flipAll(b,true));
  document.querySelectorAll('[data-flipreset]').forEach(b=>b.onclick=()=>flipAll(b,false));
  document.querySelectorAll('[data-rep]').forEach(b=>b.onclick=()=>repeatQueue(b));
  $('dlgPlay').onclick=e=>playTalk(e.currentTarget);
  $('dlgStop').onclick=stopAll;
  $('dlgScript').onclick=e=>{ const sc=$('script'); sc.classList.toggle('blur'); e.currentTarget.textContent=sc.classList.contains('blur')?'👁 Show script':'🙈 Hide script'; };
  window.addEventListener('resize',fit); document.addEventListener('fullscreenchange',fit); fit();
  const h=parseInt((location.hash||'').slice(1)); go(isNaN(h)?0:h-1);
});
