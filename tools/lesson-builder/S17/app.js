/* =========================================================
   S17 · Advice, Rules & Obligation — lesson activities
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

/* ---------- warm-up: good or bad advice? */
function adviceVoteInit(){
  let right=0, n=0; const sc=document.getElementById('avN');
  document.querySelectorAll('.avc').forEach(c=>c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ if(c.dataset.done) return; c.dataset.done=1; n++;
    const ans=String(DATA.ADVICE[+c.dataset.v][2]); c.querySelectorAll('.opt').forEach(x=>{ if(x.dataset.g===ans) x.classList.add('ok'); });
    if(b.dataset.g!==ans) b.classList.add('no'); else right++; c.classList.add(ans==='1'?'good':'bad'); sc.textContent=`${right} / ${DATA.ADVICE.length}`; }));
}
/* ---------- sort: four meanings */
function sortInit(){
  const $=id=>document.getElementById(id); let sel=null, done=0;
  const cards=[...document.querySelectorAll('.sbc')];
  cards.forEach(c=>c.addEventListener('click',ev=>{ if(ev.target.closest('[data-a]')) return; if(c.classList.contains('placed')) return; cards.forEach(x=>x.classList.remove('sel')); sel=c; c.classList.add('sel'); }));
  document.querySelectorAll('.sbin').forEach(b=>b.onclick=()=>{ if(!sel) return; const s=+sel.dataset.s, ok=DATA.SORT[s][1]===+b.dataset.u;
    if(ok){ sel.classList.remove('sel','no'); sel.classList.add('placed'); $('sbl'+b.dataset.u).insertAdjacentHTML('beforeend',`<div class="sbp">${esc(DATA.SORT[s][0])}</div>`); done++; $('sbN').textContent=`${done} / ${DATA.SORT.length}`; b.classList.add('flash'); setTimeout(()=>b.classList.remove('flash'),400); sel=null; }
    else { sel.classList.add('no'); setTimeout(()=>sel&&sel.classList.remove('no'),500); } });
  $('sbReset').onclick=()=>{ done=0; sel=null; cards.forEach(c=>c.classList.remove('placed','sel','no')); document.querySelectorAll('.sbl').forEach(l=>l.innerHTML=''); $('sbN').textContent=`0 / ${DATA.SORT.length}`; };
}
/* ---------- which one? */
function hearInit(){
  const $=id=>document.getElementById(id); let cur=null, right=0, total=0, answered=true;
  $('hlPlay').onclick=e=>{ if(answered||!cur){ const i=Math.floor(Math.random()*DATA.HEAR.length), v=Math.random()<.5?'a':'b'; cur={i,v}; answered=false; $('hlFb').innerHTML='<span class="muted">which one?</span>'; document.querySelectorAll('.hlo').forEach(b=>b.classList.remove('ok','no')); }
    playQueue([`HR_${cur.i}_${cur.v}`],null,0,e.currentTarget); };
  document.querySelectorAll('.hlo').forEach(b=>b.onclick=()=>{ if(!cur||answered) return; answered=true; total++; const ok=b.dataset.h===cur.v; if(ok) right++;
    document.querySelector(`.hlo[data-h="${cur.v}"]`).classList.add('ok'); if(!ok) b.classList.add('no');
    const pair=DATA.HEAR[cur.i]; $('hlFb').innerHTML=`${ok?'✅':'❌'} <b>${esc(cur.v==='a'?pair[0]:pair[1])}</b><small>${esc(pair[0])} · ${esc(pair[1])}</small>`; $('hlS').textContent=`${right} / ${total}`; });
}
/* ---------- deck helper (advice cards / sign race) */
function deck(prefix,list,render,ex,empty){
  const $=id=>document.getElementById(id); let order=shuffle([...list.keys()]), k=-1;
  const left=()=>$(prefix+'Left').textContent=`${order.length-k-1} ${prefix==='rc'?'signs':'cards'}`;
  $(prefix+'Deal').onclick=()=>{ if(k>=order.length-1){ order=shuffle(order); k=-1; } k++; const c=$(prefix+'Card'); c.innerHTML=render(list[order[k]]);
    c.classList.remove('deal'); void c.offsetWidth; c.classList.add('deal'); $(ex.out).innerHTML=''; left(); };
  $(ex.btn).onclick=()=>{ if(k<0) return; $(ex.out).innerHTML=ex.fmt(list[order[k]]); };
  return ()=>{ order=shuffle(order); k=-1; $(prefix+'Card').innerHTML=empty; $(ex.out).innerHTML=''; left(); };
}
function adviceInit(){
  const reset=deck('ad',DATA.PROBLEMS,([em,p])=>`<span class="pre">${em}</span><b>“${esc(p)}”</b>`,{btn:'adEx',out:'adExT',fmt:x=>'🗣 “'+esc(x[2])+'”'},
    '<span class="muted">A reads the problem. B gives two pieces of advice.</span>');
  document.getElementById('adReset').onclick=reset;
}
function signInit(){
  const $=id=>document.getElementById(id); let sc={A:0,B:0};
  const reset=deck('rc',DATA.SIGNS,([em,t])=>`<span class="pre">${em}</span><span class="sgn">${esc(t)}</span>`,{btn:'rcShow',out:'rcAns',fmt:x=>'✅ “'+esc(x[2])+'”'},
    '<span class="muted">Click “Next sign”. The first team to say the rule correctly wins the point.</span>');
  document.querySelectorAll('[data-rc]').forEach(b=>b.onclick=()=>{ sc[b.dataset.rc]++; $('rc'+b.dataset.rc).textContent=sc[b.dataset.rc]; });
  $('rcReset').onclick=()=>{ sc={A:0,B:0}; $('rcA').textContent=0; $('rcB').textContent=0; reset(); };
}
/* ---------- four situations */
function situInit(){
  document.querySelectorAll('.sit').forEach(s=>{ s.querySelector('.sib').onclick=()=>s.classList.toggle('show'); s.querySelector('input').onchange=e=>s.classList.toggle('done',e.target.checked); });
  const el=document.getElementById('siTime'); let run=null;
  document.getElementById('siT').onclick=()=>{ clearInterval(run); let t=30; el.classList.remove('end'); el.textContent='0:30'; run=setInterval(()=>{ t--; el.textContent='0:'+String(t).padStart(2,'0'); if(t<=0){ clearInterval(run); el.textContent="Time's up!"; beep(); } },1000); };
}
/* ---------- advice conversation: problem + listener ticks */
function talkCheckInit(){
  const $=id=>document.getElementById(id), cbs=[...document.querySelectorAll('.tcl input')];
  const upd=()=>{ const n=cbs.filter(c=>c.checked).length; $('tcN').textContent=`${n} / ${cbs.length}`; $('tcN').classList.toggle('done',n===cbs.length); };
  cbs.forEach(c=>c.addEventListener('change',upd)); $('tcReset').onclick=()=>{ cbs.forEach(c=>c.checked=false); upd(); }; upd();
  document.querySelectorAll('.tpb').forEach(b=>b.onclick=()=>document.querySelectorAll('.tpb').forEach(x=>x.classList.toggle('on',x===b)));
  $('tkStart').onclick=talkTimer;
}
/* ---------- suggestion message */
function suggestInit(){
  const $=id=>document.getElementById(id);
  $('sgMake').onclick=()=>{ const v=DATA.SUG_CARD.map((_,i)=>$('sg'+i).value.trim());
    if(!v[0]||!v[1]||!v[2]){ $('sgTx').innerHTML='<span class="muted">Write the name, the problem and your idea.</span>'; return; }
    const strip=(x,re)=>x.replace(re,'').replace(/([^.]{2})[.!]+$/,'$1'), end=x=>/[.!?]$/.test(x)?x:x+'.';
    const idea=strip(v[2],/^(if i were you,?\s*)?(i('|’)d|i would)\s+/i), why=strip(v[3],/^because\s+/i), more=strip(v[4],/^(in addition,?\s*)?(you should\s+)?/i);
    $('sgTx').innerHTML=[`Hi ${esc(v[0])}!`, end(`You said you ${esc(strip(v[1],/^(you|i)\s+/i))}`), end(`If I were you, I'd ${esc(idea)}${why?` because ${esc(why)}`:''}`), more?end(`In addition, you should ${esc(more)}`):'', 'I hope it helps! 😊']
      .filter(Boolean).map(l=>`<p>${l}</p>`).join(''); };
}

/* =========================================================
   INIT
   ========================================================= */
window.TK_SECS=120;
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['😴','rest'],['🚫','avoid'],['💉','treatment'],['📄','prescription'],['✅','necessary'],['🥗','habit'],['📅','appointment'],['💪','recover']]);
  buildCloud('cloud2',[['💊','dose'],['⚪','tablet'],['2️⃣','twice a day'],['⚠️','side effect'],['📄','prescription'],['👩‍⚕️','pharmacist'],['📅','appointment'],['🚑','emergency']]);
  adviceVoteInit(); sortInit(); buildDialogue(); setupCard(); hearInit(); adviceInit(); situInit(); talkCheckInit(); suggestInit(); signInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.lkbox,.sbcards')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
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
