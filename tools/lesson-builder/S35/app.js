/* =========================================================
   S35 · Integrated Real-life Rotation — lesson activities
   (DATA is injected by build.py from content.py)
   ========================================================= */
const DATA = /*DATA_JSON*/;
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
  playQueue(ids,mark,3200,btn).then(()=>mark(-1));
}

/* ---------- deck helper */
function deck(prefix,list,render,ex,empty){
  const $=id=>document.getElementById(id); let order=shuffle([...list.keys()]), k=-1;
  const left=()=>$(prefix+'Left').textContent=`${order.length-k-1} cards`;
  $(prefix+'Deal').onclick=()=>{ if(k>=order.length-1){ order=shuffle(order); k=-1; } k++; const c=$(prefix+'Card'); c.innerHTML=render(list[order[k]],order[k]);
    c.classList.remove('deal'); void c.offsetWidth; c.classList.add('deal'); if(ex) $(ex.out).innerHTML=''; left(); };
  if(ex) $(ex.btn).onclick=()=>{ if(k<0) return; $(ex.out).innerHTML=ex.fmt(list[order[k]],order[k]); };
  return { reset:()=>{ order=shuffle(order); k=-1; $(prefix+'Card').innerHTML=empty; if(ex) $(ex.out).innerHTML=''; left(); }, cur:()=>k<0?-1:order[k] };
}

/* ---------- warm-up: what's the word? */
function describeInit(){
  const $=id=>document.getElementById(id);
  const d=deck('ds',DATA.DESCRIBE,([em,t])=>`<span class="dsq">“${esc(t)}”</span><span class="dsa" id="dsA"><span class="muted">What’s the word?</span></span>`,null,'');
  $('dsPlay').onclick=e=>{ const i=d.cur(); if(i<0) return; playQueue([`DS_${i}`],null,0,e.currentTarget); };
  $('dsShow').onclick=e=>{ const i=d.cur(); if(i<0) return; const [em,t,w]=DATA.DESCRIBE[i]; const a=$('dsA'); if(a) a.innerHTML=`<span class="pre">${em}</span><b>${esc(w)}</b>`; playQueue([`DSW_${i}`],null,0,e.currentTarget); };
}

/* ---------- which strategy is it? */
function strategyInit(){
  let right=0; const sc=document.getElementById('stN');
  document.querySelectorAll('.stc').forEach(c=>c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ if(c.dataset.done) return; c.dataset.done=1;
    const ans=DATA.STRATS[+c.dataset.s][2];
    c.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); });
    if(b.dataset.o!==ans) b.classList.add('no'); else right++;
    sc.textContent=`${right} / ${DATA.STRATS.length}`; }));
}

/* ---------- model dialogue: structures & linkers highlighted */
const KEYS=['Let me make sure I understand',"What I'm trying to say is",'Would this solution work for you?','Thanks for your patience','First,','In other words,','However,','If ','Finally,'];
function keyHL(t){ let h=esc(t); KEYS.forEach(k=>{ const x=esc(k); h=h.replace(x,`<b class="sgn">${x.trim()}</b>${x.endsWith(' ')?' ':''}`); }); return h; }
function buildDialogue(){
  const sc=document.getElementById('script'), first=Object.keys(DATA.DLG_NAMES)[0];
  sc.innerHTML=DATA.DIALOGUE.map(([w,t],i)=>`<div class="ln" data-ln="${i}"><span class="who ${w===first?'R':'S'}">${w}</span><span class="tx">${keyHL(t)}</span>${dl('DLG_'+i)}</div>`).join('');
  sc.querySelectorAll('.ln').forEach(l=>l.addEventListener('click',ev=>{ if(ev.target.closest('a')) return; const i=+l.dataset.ln; playQueue(['DLG_'+i],k=>hl(k<0?-1:i)); }));
  document.getElementById('dlgDl').innerHTML=dl('DLG_ALL','Full dialogue (MP3)');
  document.getElementById('dq').innerHTML=DATA.DLG_Q.map(([q,opts,ans],i)=>`<div class="lq"><span class="n">${i+1}</span><span class="qt">${esc(q)}</span><div class="co">${opts.map(o=>`<button class="opt" data-dq="${i}" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div></div>`).join('');
  document.querySelectorAll('[data-dq]').forEach(b=>b.onclick=()=>{ const i=+b.dataset.dq, box=b.parentElement; if(box.dataset.done) return; box.dataset.done=1; const ans=DATA.DLG_Q[i][2]; box.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.o===ans) x.classList.add('ok'); }); if(b.dataset.o!==ans) b.classList.add('no'); });
}
function playDialogue(btn){ playQueue(DATA.DIALOGUE.map((_,i)=>'DLG_'+i),i=>{ hl(i); if(i>=0){ const el=document.querySelector('#script .ln[data-ln="'+i+'"]'); el&&el.scrollIntoView({block:'nearest'}); } },450,btn); }
function setupCard(){
  const nm=v=>String(v).toLowerCase().replace(/[\s\-.,'’]+/g,'').replace(/^the/,'');
  const check=show=>DATA.CARD.forEach(([l,a,ok],i)=>{ const el=document.getElementById('cf'+i), good=ok.map(nm).includes(nm(el.value))||nm(el.value)===nm(a);
    el.classList.toggle('ok',good); el.classList.toggle('no',!good&&el.value!==''); document.getElementById('cfa'+i).textContent=show?a:''; });
  document.getElementById('cfCheck').onclick=()=>check(false); document.getElementById('cfShow').onclick=()=>check(true);
}

/* ---------- intonation: checking ↗ or confirming ↘ */
function intoInit(){
  const $=id=>document.getElementById(id); let cur=null, right=0, total=0, answered=true;
  $('itPlay').onclick=e=>{ if(answered||cur===null){ cur=Math.floor(Math.random()*DATA.INTO.length); answered=false; $('itFb').innerHTML='<span class="muted">↗ or ↘?</span>'; document.querySelectorAll('.ito').forEach(b=>b.classList.remove('ok','no')); }
    playQueue([`IT_${cur}`],null,0,e.currentTarget); };
  document.querySelectorAll('.ito').forEach(b=>b.onclick=()=>{ if(cur===null||answered) return; answered=true; total++; const [t,k]=DATA.INTO[cur], ok=b.dataset.h===k; if(ok) right++;
    document.querySelector(`.ito[data-h="${k}"]`).classList.add('ok'); if(!ok) b.classList.add('no');
    $('itFb').innerHTML=`${ok?'✅':'❌'} <b>${esc(t)}</b><small>${k==='q'?'↗ checking — not sure':'↘ confirming — sure'}</small>`; $('itS').textContent=`${right} / ${total}`; });
}

/* ---------- six mini-simulations: rotation */
let rtRun=null, rtK=0, rtSwap=false;
function stationShow(k){
  rtK=k; const s=DATA.STATIONS[k], [ra,ta]=rtSwap?s.b:s.a, [rb,tb]=rtSwap?s.a:s.b;
  document.querySelectorAll('.stn').forEach((b,i)=>b.classList.toggle('on',i===k));
  document.getElementById('stBox').innerHTML=`<div class="sth"><span>${s.ic}</span><div><small>Station ${k+1} · ${esc(s.place)}</small><b>${esc(s.t)}</b></div></div>
    <div class="strole"><span class="stl">🅰 Student A · ${esc(ra)}</span><p>${esc(ta)}</p></div>
    <div class="strole b"><span class="stl">🅱 Student B · ${esc(rb)}</span><p>${esc(tb)}</p></div>
    <div class="stuse"><b>🧰 Use:</b>${s.use.map(u=>`<span>${esc(u)}</span>`).join('')}</div>
    <div class="stsay"><b>🗣 You can say:</b>${s.say.map(x=>`<i>“${esc(x)}”</i>`).join('')}</div>`;
}
function stationsInit(){
  const $=id=>document.getElementById(id);
  document.querySelectorAll('.stn').forEach(b=>b.onclick=()=>stationShow(+b.dataset.k));
  $('rtSwap').onclick=()=>{ rtSwap=!rtSwap; stationShow(rtK); };
  $('rtNext').onclick=()=>{ rtSwap=false; stationShow((rtK+1)%DATA.STATIONS.length); };
  $('rtStart').onclick=()=>{ clearInterval(rtRun); let t=120; const el=$('rtTime'); const draw=()=>el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); draw();
    rtRun=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(rtRun); el.textContent='Swap!'; beep(); } },1000); };
  stationShow(0);
}

/* ---------- surprise role-play: scenario + twist + 4-minute timer + ticks */
let tkRun=null;
function talkTimer(){
  const el=document.getElementById('tkTime'), bar=document.getElementById('tkBar'); const T0=window.TK_SECS||90; let t=T0; clearInterval(tkRun);
  const draw=()=>{ el.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0'); bar.style.width=(t/T0*100)+'%'; }; draw();
  tkRun=setInterval(()=>{ t--; draw(); if(t<=0){ clearInterval(tkRun); el.textContent="Time's up!"; beep(); } },1000);
}
function extInit(){
  const $=id=>document.getElementById(id);
  deck('ex',DATA.EXT,([em,pl,pr,who])=>`<span class="pre">${em}</span><b>${esc(pl)}</b><span class="exp">🅰 ${esc(pr)}</span><span class="exw">🅱 You are <b>${esc(who)}</b>.</span>`,null,'');
  let tw=shuffle([...DATA.TWISTS.keys()]), j=-1;
  $('exTwist').onclick=()=>{ j=(j+1)%tw.length; if(j===0) tw=shuffle(tw); const [em,t]=DATA.TWISTS[tw[j]]; const x=$('exTw'); x.innerHTML=`<b>${em} ${esc(t)}</b>`; x.classList.remove('deal'); void x.offsetWidth; x.classList.add('deal'); };
  const cbs=[...document.querySelectorAll('.exbox .tcl input')];
  const upd=()=>{ const n=cbs.filter(c=>c.checked).length; $('tcN').textContent=`${n} / ${cbs.length}`; };
  cbs.forEach(c=>c.addEventListener('change',upd)); $('tcReset').onclick=()=>{ cbs.forEach(c=>c.checked=false); upd(); };
  $('tkStart').onclick=talkTimer;
}
function missionInit(){ document.querySelectorAll('.msn input').forEach(c=>c.onchange=()=>c.closest('.msn').classList.toggle('done',c.checked)); }

/* ---------- game: repair race */
function repairInit(){
  const $=id=>document.getElementById(id); let sc={A:0,B:0};
  const d=deck('rc',DATA.REPAIR,([em,q])=>`<span class="pre">${em}</span><span class="lrl sgq">${esc(q)}</span>`,{btn:'rcShow',out:'rcAns',fmt:x=>'💬 e.g. “'+esc(x[2])+'”'},
    '<span class="muted">Click “Next card”. The first team to say a good sentence wins the point.</span>');
  document.querySelectorAll('[data-rc]').forEach(b=>b.onclick=()=>{ sc[b.dataset.rc]++; $('rc'+b.dataset.rc).textContent=sc[b.dataset.rc]; });
  $('rcReset').onclick=()=>{ sc={A:0,B:0}; $('rcA').textContent=0; $('rcB').textContent=0; d.reset(); };
}

/* =========================================================
   INIT
   ========================================================= */
window.TK_SECS=240;
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['🧭','scenario'],['🤝','negotiate'],['❓','clarify'],['✅','confirm'],['🙏','apologise'],['💡','suggest'],['💬','respond'],['🔧','resolve']]);
  buildCloud('cloud2',[['🗣','fluency'],['🎤','final performance'],['🎯','accuracy'],['🤝','interaction'],['🧰','strategy'],['👂','pronunciation'],['📈','progress'],['🏁','target']]);
  describeInit(); strategyInit(); buildDialogue(); setupCard(); intoInit(); stationsInit(); extInit(); missionInit(); repairInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.lkbox,.stc')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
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
