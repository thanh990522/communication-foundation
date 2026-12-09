/* ---------- listening (shared, from S08): select → Check marks all; script slide: show answers */
(function(){
  const norm=s=>String(s).toLowerCase().replace(/[’‘]/g,"'").replace(/[^a-z0-9£']/g,'');
  document.querySelectorAll('.ls').forEach(box=>{
    const qs=[...box.querySelectorAll('.ls-q')], sc=box.querySelector('[data-lsscore]');
    box.querySelectorAll('.ls-opt').forEach(b=>b.addEventListener('click',()=>{
      const q=b.closest('.ls-q'); if(q.classList.contains('done')) return;
      q.querySelectorAll('.ls-opt').forEach(x=>x.classList.toggle('sel',x===b&&!b.classList.contains('sel')));
    }));
    box.querySelector('[data-lscheck]').addEventListener('click',()=>{
      let n=0;
      qs.forEach(q=>{
        q.classList.add('done');
        if(q.dataset.t==='mc'){
          const s=q.querySelector('.ls-opt.sel');
          q.querySelectorAll('.ls-opt').forEach(x=>{ if(x.dataset.ok) x.classList.add('ok'); });
          if(s&&s.dataset.ok) n++; else if(s) s.classList.add('no');
        }else{
          const i=q.querySelector('.ls-in'), ans=JSON.parse(q.dataset.ans), ok=ans.map(norm).includes(norm(i.value));
          i.classList.toggle('ok',ok); i.classList.toggle('no',!ok); i.disabled=true;
          q.querySelector('.ls-key').textContent=ok?'':'✓ '+ans[0]; if(ok) n++;
        }
      });
      sc.textContent=`✓ ${n} / ${qs.length}`;
    });
    box.querySelector('[data-lsreset]').addEventListener('click',()=>{
      qs.forEach(q=>{ q.classList.remove('done'); q.querySelectorAll('.ls-opt').forEach(x=>x.classList.remove('sel','ok','no'));
        const i=q.querySelector('.ls-in'); if(i){ i.value=''; i.disabled=false; i.classList.remove('ok','no'); q.querySelector('.ls-key').textContent=''; } });
      sc.textContent=`– / ${qs.length}`;
    });
  });
  /* fit: largest font size at which the questions / the script fit their box (measured with the slide shown) */
  const fits=el=>el.scrollWidth<=el.clientWidth+1&&el.scrollHeight<=el.clientHeight+1;
  function fitBox(el,max,min,ok){
    const sl=el.closest('.slide'), hid=getComputedStyle(sl).display==='none';
    if(hid){ sl.style.visibility='hidden'; sl.style.display='flex'; }
    let f=max; el.style.fontSize=f+'px';
    while(f>min&&!ok(el)){ f-=.5; el.style.fontSize=f+'px'; }
    if(hid){ sl.style.display=''; sl.style.visibility=''; }
  }
  const lsFit=()=>{
    document.querySelectorAll('.ls-qs').forEach(g=>fitBox(g,16.5,12,g=>[...g.children].every(fits)));
    document.querySelectorAll('.ls-scr').forEach(s=>fitBox(s,s.classList.contains('xl')?24:21,11,fits));
  };
  lsFit(); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(lsFit);
  document.querySelectorAll('[data-lsshow]').forEach(b=>b.addEventListener('click',()=>{
    const s=b.closest('.slide').querySelector('.ls-scr'); s.classList.toggle('show');
    b.textContent=s.classList.contains('show')?'🙈 Hide answers':'💡 Show answers';
  }));
})();
