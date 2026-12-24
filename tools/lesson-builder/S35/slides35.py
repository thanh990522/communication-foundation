from frames import frame, slots
# Slides for S35 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 12 · Session 35</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Integrated<br><span>Real-life Rotation</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🤔', 'Warm-up · What’s the word?', 'describe it when you don’t know it'),
      ('input', '🃏', 'Words → collocations', 'clarify the meaning · confirm the details…'),
      ('input', '🧰', 'Which strategy?', '7 real sentences'),
      ('input', '📘', 'Grammar', 'checking questions · suggestions · if'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '📱', 'Model dialogue', 'at the phone shop'),
      ('listen', '👂', 'Pronunciation', 'checking ↗ · confirming ↘'),
      ('listen', '🎧', 'Listening', 'Paying the bill'),
      ('speak', '🔁', 'Six mini-simulations', 'rotation · 2 minutes each'),
      ('speak', '🎲', 'Surprise role-play', 'unprepared · 4 minutes'),
      ('speak', '🌍', 'Real-life task', 'two repair strategies'),
      ('prac', '🏁', 'Game: Repair race', 'teams')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('🔁', 'Switch between 6 real-life scenarios', 'restaurant · hotel · station · shop · pharmacy · phone'),
       ('❓', 'Clarify & confirm', 'Let me make sure I understand.'),
       ('🧩', 'Keep going without a word', "What I'm trying to say is…"),
       ('🤝', 'Suggest & negotiate', 'Would this solution work for you?'),
       ('🙏', 'Apologise & resolve', 'Thanks for your patience.')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: what's the word? (circumlocution)
SC = ''.join(f'<span>{em} {e(w)}</span>' for em, w in C.SECRET)
S.append(slide('Warm-up: What’s the word?', head('Warm-up', 'c-warm', 'What’s the word? 🤔 — <em>describe it!</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="dsDeal"><span>🤔</span><b>Next card</b><small id="dsLeft">{len(C.DESCRIBE)} cards</small></button>
        <div class="pbcard dscard" id="dsCard"><span class="muted">Listen to the description. What’s the word?</span></div></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm" id="dsPlay">▶ Listen</button><button class="btn sm y" id="dsShow">👁 Show the word</button></div>
    </div>
    <div class="col" style="width:400px;flex:none;gap:10px">
      {frame(C.DESC_FRAME, '🧩 No word? Describe it!', cls='frbig')}
      <div class="card secbox"><div class="rh">🙈 Your turn · pick a word secretly and describe it</div><div class="kchips">{SC}</div>
        <small>Your partner guesses the word.</small></div>
    </div>
  </div>
'''))

# 5-6 words → collocations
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

# 7 which strategy is it?
ST = ''.join(f'''<div class="stc" data-s="{i}"><div class="stq"><span class="ste">{em}</span><b>“{e(t)}”</b>{pb(f"ST_{i}")}</div>
  <div class="stb">{''.join(f'<button class="opt" data-o="{e(o)}">{e(o)}</button>' for o in opts)}</div></div>''' for i, (t, opts, ans, em) in enumerate(C.STRATS))
S.append(slide('Which strategy?', head('Practice · Collocations in use', 'c-input', 'Which strategy is it? 🧰') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="row" style="align-items:center;gap:12px"><div class="tip" style="font-size:15.5px;margin:0;flex:1">🎧 Listen to each sentence. What is the speaker doing? Then say it with your own words.</div><span class="score" id="stN">0 / {len(C.STRATS)}</span></div>
    <div class="stgrid">{ST}</div>
  </div>
'''))

for _i, _st in enumerate(C.STRUCTS):
    S.append(struct_slide(slide, head, P, _i, len(C.STRUCTS), _st))

# model dialogue: at the phone shop
CF = ''.join(f'<div class="cfld"><label>{e(lb)}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide('Model dialogue: At the phone shop', head('Model dialogue', 'c-listen', 'At the phone shop 📱 — <em>keep it going</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Repair note <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play dialogue</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
      </div>
      <div class="row" style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600;align-items:center;gap:10px">S = Assistant · C = Lan (customer) · find the 4 structures &amp; 5 linkers <span id="dlgDl"></span></div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: checking ↗ or confirming ↘
EC = ''.join(f'<button class="lline" data-a="EC_{i}">{P}<span><b>{e(q)}</b> <span class="up">↗</span> <span class="ecr">— {e(s)}</span> <span class="dn">↘</span></span></button>'
             for i, (q, s) in enumerate(C.ECHO))
I1 = ','.join(f'EC_{i}' for i in range(len(C.ECHO)))
S.append(slide('Pronunciation: checking or confirming?', head('Pronunciation', 'c-listen', 'Checking <span class="up">↗</span> or confirming <span class="dn">↘</span>? 👂') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame itgame"><div class="rh">👂 Listen: is the speaker sure? <span class="score" id="itS">0 / 0</span></div>
      <button class="btn y hlplay" id="itPlay">▶ Play</button>
      <div class="row hlch"><button class="opt ito" data-h="q"><b>↗</b><small>checking<br>(not sure)</small></button><button class="opt ito" data-h="s"><b>↘</b><small>confirming<br>(sure)</small></button></div>
      <div class="hlfb" id="itFb"><span class="muted">Play → choose → check.</span></div>
      <div class="tip" style="font-size:14px;margin:0">💡 One word can be a question: <b>Friday?</b> <span class="up">↗</span> = “Did you say Friday?”</div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🗣 Listen &amp; repeat: check <span class="up">↗</span> → confirm <span class="dn">↘</span> <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{EC}
      <div class="tip" style="font-size:14.5px">⏱ Under time pressure: <b>slow down on the key word</b> · say numbers clearly: fif<b>TEEN</b> / <b>FIF</b>ty · check, then confirm.</div></div>
  </div>
'''))

# listening (real recording)
S.extend(listen_slides(slide, head, C.LISTEN, I.BILL_ART, SID))

# speaking: six mini-simulations (rotation)
SL = ''.join(f'<button class="stn" data-k="{k}"><span class="stni">{s["ic"]}</span><span><b>{k + 1}. {e(s["place"])}</b><small>{e(s["t"])}</small></span></button>'
             for k, s in enumerate(C.STATIONS))
S.append(slide('Six mini-simulations', head('Speaking · Rotation', 'c-speak', 'Six mini-simulations 🔁 — <em>2 minutes each</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col stlist">{SL}</div>
    <div class="card stbox" id="stBox"></div>
    <div class="col" style="width:210px;flex:none;gap:10px">
      <div class="card tkc"><div id="rtTime" class="tkt">2:00</div><small class="muted" style="font-weight:800">per station</small></div>
      <button class="btn y" id="rtStart">⏱ Start 2 minutes</button>
      <button class="btn sm" id="rtSwap">🔄 Swap roles</button>
      <button class="btn sm ghost" id="rtNext">➡ Next station</button>
      <div class="tip" style="font-size:14px;margin:0">👥 Pairs. Read your role, then speak — <b>no writing!</b> After each station, swap roles.</div>
    </div>
  </div>
'''))

# output: unprepared extended role-play
EC8 = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.EXT_CHECK)
S.append(slide('Surprise role-play', head('Speaking · Output', 'c-speak', 'Surprise role-play 🎲 — <em>no preparation!</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="exDeal"><span>🎲</span><b>Scenario</b><small id="exLeft">{len(C.EXT)} cards</small></button>
        <div class="pbcard excard" id="exCard"><span class="muted">Deal a scenario. Student A has the problem. Student B is the other person.</span></div></div>
      <div class="row" style="gap:10px;align-items:center"><button class="btn sm y" id="exTwist">🌀 Add a twist</button><div class="extw" id="exTw"><span class="muted">a surprise problem…</span></div></div>
      <div class="row" style="gap:10px;align-items:center"><button class="btn sm" id="tkStart">⏱ Start 4 minutes</button><div class="tbar" style="flex:1"><i id="tkBar"></i></div><span id="tkTime" class="tkt exT">4:00</span></div>
    </div>
    <div class="card tcbox exbox"><div class="rh">✋ The class ticks the strategies <span class="score" id="tcN">0 / {len(C.EXT_CHECK)}</span></div><div class="tcg">{EC8}</div>
      <button class="btn sm ghost" id="tcReset">↺ Reset ticks</button></div>
  </div>
'''))

# real-life task: two repair strategies outside class
MS = ''.join(f'<div class="msn"><span class="msi">{ic}</span><div><b>{e(t)}</b><small>{e(x)}</small></div><input type="checkbox"></div>' for ic, t, x in C.MISSION)
LOG = [('', 'Where: {at a café / on the phone / …}'), ('', 'Who: {a waiter / a receptionist / …}'), ('', 'Strategy 1: {confirm the details}'),
       ('', 'Strategy 2: {clarify the meaning}'), ('', 'What happened: {It worked! / …}')]
S.append(slide('Real-life task: two repair strategies', head('Real-life task', 'c-speak', 'Mission: use <em>two repair strategies</em> 🌍') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card msbox"><div class="rh">✅ This week</div>{MS}</div>
    <div class="col" style="width:380px;flex:none;gap:10px">
      {frame(LOG, '📝 My repair log', cls='frbig')}
      <div class="tip" style="font-size:15px">📲 Next class is the <b>final assessment</b>: your repair strategies will help you in the interview and the role-play!</div>
    </div>
  </div>
'''))

# game: repair race
S.append(slide('Game: Repair race', head('Game', 'c-prac', 'Repair race 🏁 — <em>say it first!</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="rcDeal"><span>🏁</span><b>Next card</b><small id="rcLeft">{len(C.REPAIR)} cards</small></button>
        <div class="pbcard rccard" id="rcCard"><span class="muted">Click “Next card”. The first team to say a good sentence wins the point.</span></div></div>
      <div class="rex" id="rcAns"></div>
    </div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="rcteams"><div class="card rct"><b>🔵 Team A</b><span id="rcA">0</span><button class="btn sm" data-rc="A">+1</button></div>
        <div class="card rct"><b>🟡 Team B</b><span id="rcB">0</span><button class="btn sm y" data-rc="B">+1</button></div></div>
      <button class="btn sm ghost" id="rcShow">👁 Show a model answer</button>
      <div class="tip" style="font-size:15px">✅ Any correct, polite sentence wins. 🧰 clarify · confirm · apologise · suggest · negotiate · respond · resolve</div>
      <button class="btn sm ghost" id="rcReset">↺ New game</button>
    </div>
  </div>
'''))

WRAP = [('🔁', 'I can switch between real-life scenarios.'),
        ('❓', 'I can clarify and confirm: Let me make sure I understand.'),
        ('🧩', "I can keep going without a word: What I'm trying to say is…"),
        ('🤝', 'I can suggest and negotiate: Would this solution work for you?'),
        ('🙏', 'I can apologise and resolve a problem: Thanks for your patience.')]
KEY = [v['col'] for v in C.VOCAB] + ['Let me make sure I understand.', "What I'm trying to say is…", 'Would this solution work for you?', 'Thanks for your patience.',
                                     'first → in other words → however → if → finally']
S.append(slide('Wrap-up', head('Wrap-up', 'c-wrap', 'What can you <em>do now</em>?') + '  <div class="row" style="gap:18px;flex:1;min-height:0">\n    <div class="col grow wrap2">' +
               ''.join(f'<label class="chk"><span class="wi">{ic}</span><span class="grow">{e(t)}</span><input type="checkbox"></label>' for ic, t in WRAP) +
               '</div>\n    <div class="card keys"><div class="rh">🔑 Key language</div><div class="kchips">' + ''.join(f'<span>{e(k)}</span>' for k in KEY) + '</div></div>\n  </div>\n'))

S.append(slide('Homework', head('Homework', 'c-listen', 'After class') + f'''  <div class="hw hw2">
    <div class="card"><h3>📝 Homework · 5 parts</h3>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><b>Vocabulary test</b> — today's words &amp; collocations</div></div>
        <div class="step"><span class="n">2</span><div><b>Reading</b> — a real-life problem, solved</div></div>
        <div class="step"><span class="n">3</span><div><b>Listening</b> — audio, script after you finish</div></div>
        <div class="step"><span class="n">4</span><div><b>Shadowing</b> — read aloud &amp; record → score <b>/10</b> (<span style="color:#16A34A">green</span> = correct, <span style="color:#DC2626">red</span> = fix it)</div></div>
        <div class="step"><span class="n">5</span><div><b>Translation</b> — Vietnamese → English with today's structures</div></div>
      </div>
    </div>
    <div class="card qrcard"><h3>📝 Open the homework</h3>{qr_svg(HW_URL)}
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S35 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 36</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Final A2 Performance Assessment</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
