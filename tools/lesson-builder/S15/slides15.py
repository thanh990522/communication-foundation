from frames import frame, slots
# Slides for S15 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 05 · Session 15</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Predictions, Decisions<br><span>&amp; Offers</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🔮', 'Warm-up · Crystal ball', "I think it'll…"),
      ('input', '🗂', '4 uses of will', 'predict · decide · offer · promise'),
      ('input', '🃏', 'Words → collocations', 'make a decision · keep a promise…'),
      ('input', '📘', 'Grammar', "will / won't / Shall I…?"),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '💬', 'Model dialogue', 'Khang is moving'),
      ('listen', '👂', "Pronunciation: hear the 'll", "I'll · it'll · we'll"),
      ('listen', '🎧', 'Listening', 'A guest at home'),
      ('speak', '🆘', 'Problem cards', 'offer help'),
      ('speak', '4️⃣', 'Four situations', 'output'),
      ('speak', '🤝', 'Real-life task', 'one offer this week'),
      ('prac', '❌⭕', 'Game: Will tic-tac-toe', 'teams')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('🔮', 'Make predictions', "I think it'll rain. It'll probably be late."),
       ('⚡', 'Make quick decisions', "The phone's ringing. I'll get it!"),
       ('🤝', 'Offer help', 'Shall I carry your bag?'),
       ('🤞', 'Make promises', "I won't forget. I promise!"),
       ('😊', 'Reassure a friend', "Don't worry. I'll help you.")]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: crystal ball
S.append(slide('Warm-up: Crystal ball', head('Warm-up', 'c-warm', 'The crystal ball 🔮 — <em>what will happen?</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="card cbcard"><button class="cbball" id="cbBall">{I.CRYSTAL_ART}</button><div class="cbt" id="cbT"><span class="muted">Click the crystal ball!</span></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm ghost" id="cbEx">💡 Example</button></div><div class="cbex" id="cbExT"></div></div>
    <div class="col" style="width:380px;flex:none;gap:10px">
      {frame([('', "I think {it'll be sunny}."), ('', "{It'll} probably {go up}."), ('', "Perhaps {I'll go to Phu Quoc}."), ('', "I don't think {it'll rain}.")], '🗣 Predict')}
      <div class="tip" style="font-size:15px">🔮 <b>probably</b> = khá chắc · <b>perhaps</b> = có thể<br>Partner: <i>Really? Why?</i> → <i>Because…</i></div>
    </div>
  </div>
'''))

# 5 input: 4 uses of will (sort)
SB = ''.join(f'<div class="sbin" data-u="{i}"><div class="sbh"><span>{em}</span><b>{e(t)}</b><small>{e(s)}</small></div><div class="sbl" id="sbl{i}"></div></div>' for i, (em, t, s) in enumerate(C.USES))
SC = ''.join(f'<div class="sbc" data-s="{i}">{pb(f"SO_{i}")}<span>{e(t)}</span></div>' for i, (t, u) in enumerate(C.SORT))
S.append(slide('4 uses of will', head('Input · will', 'c-input', 'One word, <em>four jobs</em> — sort the sentences') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="col sbcards" id="sbCards">{SC}</div>
    <div class="sbins">{SB}</div>
  </div>
  <div class="ftools"><span>1️⃣ Click a sentence · 2️⃣ click a box</span><span class="score" id="sbN">0 / {len(C.SORT)}</span><button class="btn sm ghost" id="sbReset">↺ Reset</button></div>
'''))

# 6-7 words → collocations
WTOOLS = '  <div class="ftools"><span>↻ Click a card to flip</span><button class="btn sm ghost" data-flipall>🔄 Flip all</button><button class="btn sm ghost" data-flipreset>↺ Reset</button></div>\n'


def word_card(i, v):
    return (f'<div class="flip wc" data-flip><div class="in"><div class="fc"><div class="art">{I.WORD[v["k"]]}</div>'
            f'<div class="fwd"><b>{e(v["w"])}<span class="fipa">{e(v["ipa"])}</span></b>{pb("VW_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><span class="pos">{e(v["pos"])}</span><b>{e(v["w"])}</b><span class="ipa">{e(v["ipa"])}</span><span class="vi">{e(v["vi"])}</span>{pb("VW_" + str(i), "y")}</div></div></div>')


def phrase_card(i, v):
    col = e(v['col']).replace(e(v['kw']), f'<em>{e(v["kw"])}</em>', 1)
    return (f'<div class="flip pc" data-flip><div class="in"><div class="fc"><div class="art">{I.PHRASE[v["k"]]}</div>'
            f'<div class="fwd"><b>{col}</b>{pb("VC_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><b>{e(v["col"])}</b><span class="vi">{e(v["col_vi"])}</span><span class="ex">“{e(v["ex"])}”</span>{pb("VC_" + str(i), "y")}</div></div></div>')


for part, idx in ((1, range(0, 4)), (2, range(4, 8))):
    S.append(slide(f'Words → collocations {part}', head(f'Input · Words &amp; collocations {part}/2', 'c-input', 'Word → <em>collocation</em>') +
                   '  <div class="fgrid wcgrid">' + ''.join(word_card(i, C.VOCAB[i]) for i in idx) + ''.join(phrase_card(i, C.VOCAB[i]) for i in idx) + '</div>\n' + WTOOLS))

for _i, _st in enumerate(C.STRUCTS):
    S.append(struct_slide(slide, head, P, _i, len(C.STRUCTS), _st))

# model dialogue
CF = ''.join(f'<div class="cfld"><label>{e(lb)}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide('Model dialogue: Khang is moving', head('Model dialogue', 'c-listen', "Khang's problem — <em>offers &amp; promises</em>") + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Notes <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play dialogue</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
        <span id="dlgDl"></span>
      </div>
      <div style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600">N = Nga · K = Khang</div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: hear the 'll + contractions & reassurance stress
CO = ''.join(f'<button class="lline" data-a="CO_{i}">{P}<span><b>{e(t)}</b> <span class="fipa">{e(ip)}</span></span></button>' for i, (t, ip) in enumerate(C.CONTR))
_RS = _re.compile("(?<![A-Za-z])([A-Z][A-Z\u2019']+)(?![a-z])")
def _stress(t): return _RS.sub(lambda m: '<b class="cst">' + m.group(1).lower() + '</b>', t)
RS = ''.join(f'<button class="lline" data-a="RS_{i}">{P}<span>{e(_stress(t)) if False else _stress(e(t))}</span></button>' for i, t in enumerate(C.REASSURE))
I1 = ','.join(f'CO_{i}' for i in range(len(C.CONTR))) + ',' + ','.join(f'RS_{i}' for i in range(len(C.REASSURE)))
S.append(slide("Pronunciation: hear the 'll", head('Pronunciation', 'c-listen', "Hear the <em>'ll</em> 👂 — I'll go or I go?") + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame"><div class="rh">👂 Listen: future or not? <span class="score" id="hlS">0 / 0</span></div>
      <button class="btn y hlplay" id="hlPlay">▶ Play a sentence</button>
      <div class="row hlch"><button class="opt hlo" data-h="a">🔮 <b>I'll / We'll…</b><small>future (will)</small></button><button class="opt hlo" data-h="b">🔁 <b>I / We…</b><small>every day (present)</small></button></div>
      <div class="hlfb" id="hlFb"><span class="muted">Play → choose → check.</span></div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">✂️ Short forms &amp; reassuring stress <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{CO}{RS}
      <div class="tip" style="font-size:14.5px">'ll = a small <b>/l/</b> sound — don't drop it! · <b class="cst">red words</b> = strong &amp; warm.</div></div>
  </div>
'''))

# listening (real recording, played from the source)
S.extend(listen_slides(slide, head, C.LISTEN, I.HOST_ART, SID))

# speaking: problem cards → offer help
S.append(slide('Problem cards: offer help', head('Speaking · Offers', 'c-speak', 'Problem cards 🆘 — <em>offer help fast!</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="prDeal"><span>🆘</span><b>Deal a card</b><small id="prLeft">{len(C.PROBLEMS)} cards</small></button>
        <div class="pbcard" id="prCard"><span class="muted">Student A deals a card and reads the problem.</span></div></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm ghost" id="prEx">💡 Example offer</button><button class="btn sm ghost" id="prReset">↺ Shuffle</button></div>
      <div class="rex" id="prExT"></div>
    </div>
    <div class="col" style="width:360px;flex:none;gap:10px">
      {frame([('A', '{My phone is dead.}'), ('B', 'Shall I {lend you my charger}?'), ('B', "Don't worry. I'll {help you}."), ('A', "Yes, please! / No, thanks. I'm OK.")], '🗣 Problem → offer', roles={'A': 'A', 'B': 'B'})}
      <div class="tip" style="font-size:15px">⏱ B has <b>5 seconds</b> to offer help. Then swap roles!</div>
    </div>
  </div>
'''))

# output: four situations
SI = ''.join(f'''<div class="sit" data-si="{i}"><div class="sih"><span>{em}</span><b>{e(t)}</b><label class="sichk"><input type="checkbox"> done</label></div><p>{e(s)}</p>
  <button class="btn sm ghost sib">💡 Model</button><div class="sim">“{e(m)}”</div></div>''' for i, (em, t, s, m) in enumerate(C.SITU))
S.append(slide('Four situations', head('Speaking · Output', 'c-speak', 'Four situations — <em>respond with will</em>') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="sitgrid">{SI}</div>
    <div class="row" style="gap:10px;align-items:center;justify-content:center"><span class="tip" style="font-size:15px;margin:0">🔗 Use: <b>probably · perhaps · because · so · in that case</b></span><button class="btn sm y" id="siT">⏱ 30 s each</button><span class="tkt" id="siTime" style="font-size:28px">0:30</span></div>
  </div>
'''))

# real-life task: one spontaneous offer
GC = ''.join(f'<div class="gcl"><span>{em}</span><label>{e(l)}</label><input id="oc{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.OFFER_CARD))
S.append(slide('Real-life task: one offer', head('Real-life task', 'c-speak', 'This week: make <em>one real offer</em> in English 🤝') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard"><div class="rh">📝 My offer plan</div>{GC}<button class="btn sm" id="ocMake">✨ Make my plan</button></div>
    <div class="card ycout"><div class="rh">🗣 What I'll say</div><div id="ocTx" class="sttx"><span class="muted">Fill in the card, then click “Make my plan”.</span></div>
      <div class="tip" style="font-size:15px">📲 Next lesson: tell the class <b>who you helped</b> and <b>what you said</b>.</div></div>
  </div>
'''))

# game: will tic-tac-toe
TT = ''.join(f'<button class="ttc" data-t="{i}"><span>{em}</span><b>{e(t)}</b><small>{e(k)}</small><i class="ttm"></i></button>' for i, (em, t, k) in enumerate(C.TTT))
S.append(slide('Game: Will tic-tac-toe', head('Game', 'c-prac', 'Will tic-tac-toe ❌⭕ — <em>win the square!</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="ttgrid">{TT}</div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="card ttturn"><span>Turn:</span><b id="ttWho">❌ Team X</b></div>
      <div class="tip" style="font-size:15.5px">1️⃣ Team chooses a square<br>2️⃣ Say a <b>will</b> sentence for that job (prediction / decision / offer / promise)<br>3️⃣ Teacher: correct → click the square ✅<br>❌ Wrong → the other team's turn</div>
      <div class="row" style="gap:8px"><button class="btn sm ghost" id="ttSkip">↷ Wrong · next team</button><button class="btn sm ghost" id="ttReset">↺ New game</button></div>
      <div class="ttwin" id="ttWin"></div>
    </div>
  </div>
'''))

WRAP = [('🔮', "I can predict: I think it'll… / It'll probably…"),
        ('⚡', "I can decide now: I'll have the…"),
        ('🤝', 'I can offer help: Shall I…? / I\'ll…'),
        ('🤞', "I can promise: I'll… / I won't… I promise!"),
        ('😊', "I can reassure: Don't worry. I'll…")]
KEY = [v['col'] for v in C.VOCAB] + ["I think it'll…", "I'll…", 'Shall I…?', "Don't worry. I'll…", 'probably · perhaps · because · so · in that case']
S.append(slide('Wrap-up', head('Wrap-up', 'c-wrap', 'What can you <em>do now</em>?') + '  <div class="row" style="gap:18px;flex:1;min-height:0">\n    <div class="col grow wrap2">' +
               ''.join(f'<label class="chk"><span class="wi">{ic}</span><span class="grow">{e(t)}</span><input type="checkbox"></label>' for ic, t in WRAP) +
               '</div>\n    <div class="card keys"><div class="rh">🔑 Key language</div><div class="kchips">' + ''.join(f'<span>{e(k)}</span>' for k in KEY) + '</div></div>\n  </div>\n'))

S.append(slide('Homework', head('Homework', 'c-listen', 'After class') + f'''  <div class="hw hw2">
    <div class="card"><h3>📝 Homework · 5 parts</h3>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><b>Vocabulary test</b> — today's words &amp; collocations</div></div>
        <div class="step"><span class="n">2</span><div><b>Reading</b> — a text with today's words</div></div>
        <div class="step"><span class="n">3</span><div><b>Listening</b> — audio, script after you finish</div></div>
        <div class="step"><span class="n">4</span><div><b>Shadowing</b> — read aloud &amp; record → score <b>/10</b> (<span style="color:#16A34A">green</span> = correct, <span style="color:#DC2626">red</span> = fix it)</div></div>
        <div class="step"><span class="n">5</span><div><b>Translation</b> — Vietnamese → English with today's structures</div></div>
      </div>
    </div>
    <div class="card qrcard"><h3>📝 Open the homework</h3>{qr_svg(HW_URL)}
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S15 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 16</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Symptoms &amp; Describing Health Problems</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
