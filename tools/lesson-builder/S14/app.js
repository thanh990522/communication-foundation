/* =========================================================
   S14 · Invitations & Social Arrangements — lesson activities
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

/* ---------- warm-up posters */
function posterInit(){
  document.querySelectorAll('.pst').forEach(p=>p.onclick=()=>p.classList.toggle('on'));
  document.getElementById('pstReset').onclick=()=>document.querySelectorAll('.pst').forEach(p=>p.classList.remove('on'));
}
/* ---------- chat thread reveal */
function chatInit(){
  const $=id=>document.getElementById(id), N=DATA.CHAT.length; let k=0;
  const draw=()=>{ for(let i=0;i<N;i++) $('ch'+i).classList.toggle('on',i<k); $('chNext').disabled=k>=N; const box=$('chatBox'); setTimeout(()=>{ box.scrollTop=k?box.scrollHeight:0; },300); };
  $('chNext').onclick=()=>{ if(k<N){ k++; draw(); } };
  $('chAll').onclick=()=>{ k=N; draw(); };
  $('chReset').onclick=()=>{ k=0; draw(); };
  $('chVi').onclick=e=>{ $('chatBox').classList.toggle('vi'); e.currentTarget.classList.toggle('on'); };
  draw();
}
/* ---------- diary clash */
function diaryInit(){
  const $=id=>document.getElementById(id), D=DATA.DAYS, FULL=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']; let A=[],B=[],free=-1;
  const make=()=>{ free=Math.floor(Math.random()*7); const ev=shuffle([...DATA.DIARY_EVENTS]); let k=0; A=[];B=[];
    const pickFreeA=new Set(), pickFreeB=new Set();
    // one extra free day each, different, never shared
    const others=shuffle([...Array(7).keys()].filter(i=>i!==free)); pickFreeA.add(others[0]); pickFreeB.add(others[1]);
    for(let i=0;i<7;i++){ A.push(i===free||pickFreeA.has(i)?'':ev[k++%ev.length]); B.push(i===free||pickFreeB.has(i)?'':ev[k++%ev.length]); }
    const row=(arr)=>arr.map((x,i)=>`<div class="dyr ${x?'':'free'}"><b>${D[i]}</b><span>${x?esc(x):'🟢 free'}</span></div>`).join('');
    $('dyAl').innerHTML=row(A); $('dyBl').innerHTML=row(B);
    $('dyDays').innerHTML=D.map((d,i)=>`<button class="opt dyd" data-d="${i}">${d}</button>`).join('');
    $('dyMsg').className='muted'; $('dyMsg').textContent='Talk first — then click the day.';
    document.querySelectorAll('.diary').forEach(x=>x.classList.remove('cov'));
    $('dyDays').querySelectorAll('.dyd').forEach(b=>b.onclick=()=>{ const ok=+b.dataset.d===free; b.classList.add(ok?'ok':'no');
      $('dyMsg').className=ok?'okt':'not'; $('dyMsg').textContent=ok?`✅ Yes! You are both free on ${FULL[free]}. That sounds like a plan!`:`❌ Someone is busy on ${FULL[+b.dataset.d]}. Try again!`; }); };
  document.querySelectorAll('[data-cover]').forEach(b=>b.onclick=()=>$(b.dataset.cover).classList.toggle('cov'));
  $('dyNew').onclick=make; make();
}
/* ---------- invitation message composer */
function composeInit(){
  const $=id=>document.getElementById(id); const st={events:'',days:'',places:'',times:''};
  const name=()=>$('cmName').value.trim()||'Lan';
  const draw=(reply)=>{ $('cmTo').textContent=name();
    document.querySelectorAll('.cmo').forEach(b=>b.classList.toggle('sel',st[b.dataset.cm]===b.dataset.v));
    if(!st.events||!st.days){ $('cmBox').innerHTML='<div class="muted" style="padding:10px">Choose what, when, where and a time.</div>'; return; }
    let h=`<div class="msg them on"><div class="mtx"><i>Me</i>Hi ${esc(name())}! Would you like to ${esc(st.events)} ${esc(st.days)}?${st.places||st.times?` We're meeting ${esc([st.places,st.times].filter(Boolean).join(' '))}.`:''} Let me know if you're available! 😊</div></div>`;
    if(reply==='yes') h+=`<div class="msg me on"><div class="mtx"><i>${esc(name())}</i>I'd love to! That sounds like a plan. See you then! 🎉</div></div>`;
    if(reply==='no'){ const alt=DATA.COMPOSE.days.find(d=>d!==st.days); h+=`<div class="msg me on"><div class="mtx"><i>${esc(name())}</i>I'd love to, but unfortunately I'm busy ${esc(st.days)}. How about ${esc(alt.replace(/^on /,''))} instead?</div></div>`; }
    $('cmBox').innerHTML=h; };
  document.querySelectorAll('.cmo').forEach(b=>b.onclick=()=>{ const k=b.dataset.cm; st[k]=st[k]===b.dataset.v?'':b.dataset.v; draw(); });
  $('cmName').addEventListener('input',()=>draw());
  document.querySelectorAll('[data-rep2]').forEach(b=>b.onclick=()=>draw(b.dataset.rep2));
  draw();
}
/* ---------- reply roulette */
function rouletteInit(){
  const $=id=>document.getElementById(id), R=DATA.ROULETTE; let run=null, cur=-1, lastInv=-1;
  $('rSpin').onclick=()=>{ clearInterval(run); $('rExTx').innerHTML=''; let n=0; const tys=[...document.querySelectorAll('.rty')];
    const spin=setInterval(()=>{ tys.forEach(t=>t.classList.remove('on')); tys[n%tys.length].classList.add('on'); n++; },90);
    setTimeout(()=>{ clearInterval(spin); cur=Math.floor(Math.random()*R.types.length); tys.forEach((t,i)=>t.classList.toggle('on',i===cur));
      let iv; do{ iv=Math.floor(Math.random()*R.invites.length); }while(iv===lastInv); lastInv=iv;
      $('rInv').textContent='“'+R.invites[iv]+'”'; let t=10; $('rTime').textContent=t; $('rTime').classList.remove('end');
      run=setInterval(()=>{ t--; $('rTime').textContent=t; if(t<=0){ clearInterval(run); $('rTime').textContent='⏰'; $('rTime').classList.add('end'); beep(); } },1000); }, 1100); };
  $('rEx').onclick=()=>{ if(cur<0) return; const [em,t,ex]=R.types[cur]; $('rExTx').innerHTML=`${em} <b>${esc(t)}:</b> “${esc(ex)}”`; };
}

/* =========================================================
   INIT
   ========================================================= */
window.addEventListener('DOMContentLoaded',()=>{
  toBlobUrls();
  buildCloud('cloud',[['💌','invitation'],['🟢','available'],['📅','arrange'],['❌','cancel'],['✅','accept'],['🙏','decline'],['👥','join'],['⏰','convenient']]);
  buildCloud('cloud2',[['🔮','probably'],['🤔','perhaps'],['✔️','decision'],['🔀','option'],['🤝','promise'],['👀','expect'],['😟','worry'],['💡','solution']]);
  posterInit(); chatInit(); buildDialogue(); setupCard(); diaryInit(); composeInit(); rouletteInit();
  document.querySelectorAll('button[data-a]').forEach(b=>{ const id=b.dataset.a; if(!AUDIO[id]||id==='EL'||id==='EL2') return; if(b.closest('.fgrid,.phone,.lkbox')) return; if(b.nextElementSibling&&b.nextElementSibling.classList.contains('dl')) return; b.insertAdjacentHTML('afterend',dl(id)); });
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
