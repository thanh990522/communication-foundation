from frames import frame, slots
# Slides for S34 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 12 · Session 34</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Personal Story<br><span>&amp; Short Presentation</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '👍', 'Warm-up · Good or bad habit?', 'what makes a talk easy to follow'),
      ('input', '🧩', 'Put the talk in order', 'the shape of a story'),
      ('input', '🃏', 'Words → collocations', 'a turning point · learn a lesson…'),
      ('input', '📘', 'Grammar', 'past simple · past continuous · signposts'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '🎤', 'Model talk', 'Linh’s proud achievement'),
      ('listen', '👂', 'Pronunciation', 'pauses · key words · -ed endings'),
      ('listen', '🎧', 'Listening', 'Huy’s short talk'),
      ('speak', '🃏', 'Story cards', '1-minute stories'),
      ('speak', '📝', 'Plan your talk', '7 steps'),
      ('speak', '🎙', 'Presentation time', '2–3 minutes + feedback'),
      ('prac', '🏁', 'Game: Signpost race', 'teams')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('🎤', 'Give an introduction', "I'd like to tell you about…"),
       ('🔢', 'Tell events in order', 'At first… Then…'),
       ('⭐', 'Highlight the turning point', 'The turning point came when…'),
       ('💡', 'Share a lesson or message', 'What I learned was…'),
       ('✅', 'Give a conclusion', 'To sum up, …')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: good or bad speaking habit?
HB = ''.join(f'''<div class="hbc" data-h="{i}"><div class="hbq"><span class="hbe">{em}</span><b>{e(t)}</b>{pb(f"HB_{i}")}</div>
  <div class="hbb"><button class="opt" data-v="1">👍 Good</button><button class="opt" data-v="0">👎 Bad</button></div><div class="hbr">{e(why)}</div></div>'''
             for i, (em, t, good, why) in enumerate(C.HABITS))
S.append(slide('Warm-up: Good or bad habit?', head('Warm-up', 'c-warm', 'Good or bad speaking habit? 👍👎') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="row" style="align-items:center;gap:12px"><div class="tip" style="font-size:15.5px;margin:0;flex:1">🗣 Say why: “It’s a <b>good</b> habit because…” · “It’s a <b>bad</b> habit. It’s better to…”</div><span class="score" id="hbN">0 / {len(C.HABITS)}</span></div>
    <div class="hbgrid">{HB}</div>
  </div>
'''))

# 5 input: put the talk in order
PT = ''.join(f'<div class="ptl"><span class="ptn">{i + 1}</span><span class="pti">{ic}</span><b>{e(t)}</b></div>' for i, (ic, t) in enumerate(C.PARTS))
OR = ''.join(f'<button class="orc" data-k="{k}"><span class="orn"></span><span class="ort">{e(C.ORDER[k])}</span></button>' for k in C.JUMBLE)
S.append(slide('Put the talk in order', head('Input · The shape of a story', 'c-input', 'Put the talk <em>in order</em> 🧩') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ptbox"><div class="rh">🗺 A good short talk</div>{PT}<div class="tip" style="font-size:14px;margin:6px 0 0">🎯 Topic: <b>learning to swim at thirty</b></div></div>
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="orgrid">{OR}</div>
      <div class="row" style="gap:8px;align-items:center"><span class="muted" style="font-size:15px;font-weight:700">Click the parts in order: 1 → 6.</span><span style="flex:1"></span>
        <button class="btn sm" id="orCheck">✓ Check</button><button class="btn sm y" id="orShow">👁 Show order</button><button class="btn sm ghost" id="orReset">↺</button>
        <button class="btn sm ghost" id="orPlay">▶ Listen to the talk</button><span class="score" id="orN">– / 6</span></div>
    </div>
  </div>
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

# model talk: Linh — a proud achievement
CF = ''.join(f'<div class="cfld"><label>{e(lb)}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide('Model talk: A proud achievement', head('Model talk', 'c-listen', 'Linh’s talk 🎤 — <em>a proud achievement</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Story notes <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play the talk</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
      </div>
      <div class="row" style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600;align-items:center;gap:10px">Find the signposts: <b style="color:var(--navy)">at first · then · the turning point · as a result · to sum up</b> <span id="dlgDl"></span></div>
      <div class="script talkscr blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: pauses + key-word stress · -ed endings
_RS = _re.compile("([A-Z]{2,})")
def _stress(t): return _RS.sub(lambda m: '<b class="cst">' + m.group(1).lower() + '</b>', e(t)).replace(' | ', ' <span class="pz">|</span> ')
PZ = ''.join(f'<button class="lline" data-a="PZ_{i}">{P}<span>{_stress(t)}</span></button>' for i, t in enumerate(C.PAUSE))
I1 = ','.join(f'PZ_{i}' for i in range(len(C.PAUSE)))
S.append(slide('Pronunciation: pauses & -ed endings', head('Pronunciation', 'c-listen', 'Pause <span class="pz">|</span> · stress the <em>key words</em> · say the <em>-ed</em> 👂') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame edgame"><div class="rh">👂 Listen: which -ed sound? <span class="score" id="edS">0 / 0</span></div>
      <button class="btn y hlplay" id="edPlay">▶ Play a verb</button>
      <div class="row hlch"><button class="opt edo" data-h="t"><b>/t/</b><small>worked</small></button><button class="opt edo" data-h="d"><b>/d/</b><small>moved</small></button><button class="opt edo" data-h="id"><b>/ɪd/</b><small>wanted</small></button></div>
      <div class="hlfb" id="edFb"><span class="muted">Play → choose → check.</span></div>
      <div class="tip" style="font-size:14px;margin:0">💡 <b>/ɪd/</b> only after <b>t</b> or <b>d</b>: wan<b>t</b>ed, deci<b>d</b>ed. Don’t say “work-ed”!</div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🗣 Listen &amp; repeat: pause at <span class="pz">|</span> · stress the <b class="cst">key words</b> <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{PZ}
      <div class="tip" style="font-size:14.5px">⏸ Pause after a signpost. · 🔑 Stress the important words. · 🐢 Good pace: not too fast — slow down at the turning point.</div></div>
  </div>
'''))

# listening (a talk written for this lesson, recorded with text-to-speech)
S.extend(listen_slides(slide, head, C.LISTEN, I.STORY_ART, SID))

# speaking: story cards
S.append(slide('Story cards', head('Speaking · Mini-stories', 'c-speak', 'Story cards 🃏 — <em>tell it in 1 minute</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="tpDeal"><span>🃏</span><b>New topic</b><small id="tpLeft">{len(C.TOPICS)} cards</small></button>
        <div class="pbcard tpcard" id="tpCard"><span class="muted">Take a card. Think for 30 seconds, then tell your story for 1 minute.</span></div></div>
      <div class="row" style="gap:8px;justify-content:center;align-items:center"><button class="btn sm y" id="tpT">⏱ 1 minute</button><span class="tkt" id="tpTime" style="font-size:28px">1:00</span><button class="btn sm ghost" id="tpReset">↺ Shuffle</button></div>
    </div>
    <div class="col" style="width:400px;flex:none;gap:10px">
      {frame(C.STORY_FRAME, '🗣 Tell it in 7 steps', cls='frbig')}
      <div class="tip" style="font-size:15px">👂 Partner: listen, then ask <b>one</b> question: <i>How did you feel? What happened next?</i></div>
    </div>
  </div>
'''))

# speaking: plan your talk
PL = ''.join(f'<div class="gcl plr"><span>{em}</span><label>{e(l)}</label><input id="pl{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.PLAN))
S.append(slide('Plan your talk', head('Speaking · Preparation', 'c-speak', 'Plan your talk 📝 — <em>key words only</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard plcard"><div class="rh">📝 My 2–3 minute talk</div>{PL}<div class="row" style="gap:8px"><button class="btn sm" id="plMake">✨ Make my talk</button><button class="btn sm ghost" id="plHide">🙈 Hide / show</button></div></div>
    <div class="card ycout"><div class="rh">🎤 My talk</div><div id="plTx" class="sttx"><span class="muted">Write a few words in each box, then click “Make my talk”.</span></div>
      <div class="tip" style="font-size:15px">🗣 Read it <b>once</b> to your partner. Then click <b>Hide</b> and tell it again — with no notes.<br>➕ Add details: <i>when, where, who, how you felt</i>.</div></div>
  </div>
'''))

# output: presentation time
TC = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.TALK_CHECK)
S.append(slide('Presentation time', head('Speaking · Output', 'c-speak', 'Presentation time 🎙 — <em>2 to 3 minutes</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card tcbox"><div class="rh">✋ The audience ticks what the speaker does <span class="score" id="tcN">0 / {len(C.TALK_CHECK)}</span></div><div class="tcg">{TC}</div></div>
    <div class="col" style="width:300px;flex:none;gap:10px">
      <div class="card tkc"><div id="tkTime" class="tkt">3:00</div><div class="tbar tbar2"><i id="tkBar"></i></div><small class="tkm">▲ 2 minutes</small></div>
      <button class="btn y" id="tkStart">⏱ Start 3 minutes</button><button class="btn sm ghost" id="tcReset">↺ Reset ticks</button>
      <div class="tip" style="font-size:14.5px">👏 After the talk, the audience gives <b>one ✅ good point</b> and <b>one 💡 tip</b>.<br>❓ Ask: <i>What was the turning point for you?</i></div>
    </div>
  </div>
'''))

# real-life task: tell it without notes
MS = ''.join(f'<div class="msn"><span class="msi">{ic}</span><div><b>{e(t)}</b><small>{e(x)}</small></div><input type="checkbox"></div>' for ic, t, x in C.MISSION)
S.append(slide('Real-life task: tell it without notes', head('Real-life task', 'c-speak', 'Mission: tell your story <em>without notes</em> 🗣') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card msbox"><div class="rh">✅ This week</div>{MS}</div>
    <div class="col" style="width:360px;flex:none;gap:10px">
      {frame([('', "I'd like to tell you about {…}."), ('', 'At first, {…}. Then {…}.'), ('', 'The turning point came when {…}.'), ('', 'As a result, {…}.'), ('', 'What I learned was {…}.'), ('', 'To sum up, {…}.')], '🧭 Remember the 7 steps', cls='frbig')}
      <div class="tip" style="font-size:15px">📲 Next class: tell us <b>who</b> you told and <b>what they said</b>.<br>🎙 Your voice note goes in your A2 portfolio.</div>
    </div>
  </div>
'''))

# game: signpost & tense race
S.append(slide('Game: Signpost race', head('Game', 'c-prac', 'Signpost race 🏁 — <em>say the full sentence</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="rcDeal"><span>🏁</span><b>Next card</b><small id="rcLeft">{len(C.SIGNS)} cards</small></button>
        <div class="pbcard rccard" id="rcCard"><span class="muted">Click “Next card”. The first team to say the full, correct sentence wins the point.</span></div></div>
      <div class="rex" id="rcAns"></div>
    </div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="rcteams"><div class="card rct"><b>🔵 Team A</b><span id="rcA">0</span><button class="btn sm" data-rc="A">+1</button></div>
        <div class="card rct"><b>🟡 Team B</b><span id="rcB">0</span><button class="btn sm y" data-rc="B">+1</button></div></div>
      <button class="btn sm ghost" id="rcShow">👁 Show the answer</button>
      <div class="tip" style="font-size:15px">🧭 <b>At first · Then · The turning point came when · As a result · To sum up</b><br>📖 main event → <b>rang</b> · background → <b>was cooking</b></div>
      <button class="btn sm ghost" id="rcReset">↺ New game</button>
    </div>
  </div>
'''))

WRAP = [('🎤', "I can give an introduction: I'd like to tell you about…"),
        ('🔢', 'I can tell events in order: At first… Then…'),
        ('⭐', 'I can highlight the turning point: The turning point came when…'),
        ('💡', 'I can share a lesson: What I learned was…'),
        ('✅', 'I can give a conclusion: To sum up, …')]
KEY = [v['col'] for v in C.VOCAB] + ["I'd like to tell you about…", 'The turning point came when…', 'What I learned was…', 'To sum up, …', 'at first → then → as a result']
S.append(slide('Wrap-up', head('Wrap-up', 'c-wrap', 'What can you <em>do now</em>?') + '  <div class="row" style="gap:18px;flex:1;min-height:0">\n    <div class="col grow wrap2">' +
               ''.join(f'<label class="chk"><span class="wi">{ic}</span><span class="grow">{e(t)}</span><input type="checkbox"></label>' for ic, t in WRAP) +
               '</div>\n    <div class="card keys"><div class="rh">🔑 Key language</div><div class="kchips">' + ''.join(f'<span>{e(k)}</span>' for k in KEY) + '</div></div>\n  </div>\n'))

S.append(slide('Homework', head('Homework', 'c-listen', 'After class') + f'''  <div class="hw hw2">
    <div class="card"><h3>📝 Homework · 5 parts</h3>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><b>Vocabulary test</b> — today's words &amp; collocations</div></div>
        <div class="step"><span class="n">2</span><div><b>Reading</b> — a short talk with today's words</div></div>
        <div class="step"><span class="n">3</span><div><b>Listening</b> — audio, script after you finish</div></div>
        <div class="step"><span class="n">4</span><div><b>Shadowing</b> — read aloud &amp; record → score <b>/10</b> (<span style="color:#16A34A">green</span> = correct, <span style="color:#DC2626">red</span> = fix it)</div></div>
        <div class="step"><span class="n">5</span><div><b>Translation</b> — Vietnamese → English with today's structures</div></div>
      </div>
    </div>
    <div class="card qrcard"><h3>📝 Open the homework</h3>{qr_svg(HW_URL)}
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S34 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 35</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Integrated Real-life Rotation</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
