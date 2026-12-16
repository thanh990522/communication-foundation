# Slides for S12 — executed inside build.py (uses slide, head, pb, e, P, C, qr_svg, HW_URL, frame)
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 04 · Session 12 · Checkpoint 1</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Everyday Life<br><span>Simulation</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🔁 Review S01–S11</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('wrap', '🧭', 'Checkpoint format', 'online test A + B · speaking 3 parts'),
      ('warm', '⚡', 'Warm-up · Speaking Part 1', '11 questions about you'),
      ('input', '🗂', 'Language bank', 'S01–S11 · what do you say?'),
      ('input', '📘', 'Grammar at a glance', '11 points · 11 traps'),
      ('prac', '🩺', 'Grammar clinic', 'find & fix the mistake'),
      ('input', '🃏', 'Words → collocations', 'clarify the details · give feedback…'),
      ('input', '🛟', 'Repair toolkit + practice', 'Sorry, could you…? · I mean…'),
      ('listen', '🎧', 'Model dialogue', "Mai's Saturday"),
      ('prac', '📝', 'Test practice', 'Part A + Part B · like the online test'),
      ('speak', '🪪', 'Role-play 1 · Part 2', 'New at the language centre'),
      ('speak', '🗺', 'Role-play 2 · Part 2', 'Out & about · 4 stops'),
      ('speak', '☎️', 'Role-play 3 + story', 'Part 2 call + Part 3 story'),
      ('wrap', '🏁', 'Speaking test', 'format + how you are scored')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2 ag12">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('🗂', 'Remember S01–S11', 'the key sentence for each situation'),
       ('📘', 'Fix 11 grammar traps', "✅ didn't go · ❌ didn't went"),
       ('🛟', 'Repair a conversation', 'Sorry, could you say that again? · Sorry, I mean…'),
       ('🎭', 'Do 3 real-life simulations', 'language centre · town · a problem call'),
       ('😎', 'Know the checkpoint', 'online test Part A + B · speaking test 3 parts')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# checkpoint format (same as the test pack + the online test)
QR = {'A': f"1–{WT['A'][0]}", 'B': f"{WT['A'][0] + 1}–{WT['A'][0] + WT['B'][0]}"}   # one test: Part A then Part B, numbered like the paper
WP = ''.join(f'<div class="wp"><span class="wpi">{ic}</span><div class="grow"><b>{e(t)}</b><p>{e(w)}</p></div>'
             f'<div class="wpn"><span>{WT[k][0]}</span><small>questions</small></div><div class="wpn t"><span class="sm">{QR[k]}</span><small>question no.</small></div></div>'
             for k, ic, t, w in C.WRITTEN_PARTS)
SPK = ''.join(f'<div class="wp sp"><span class="wpi">{ic}</span><div class="grow"><b>{e(pt)} <small>{e(tm)}</small></b><p>{e(w)}</p></div></div>' for ic, pt, tm, w in C.TEST_PARTS)
S.append(slide('Checkpoint format', head('Checkpoint 1 · Format', 'c-wrap', 'Your checkpoint — <em>2 tests</em>') + f'''  <div class="fmt">
    <div class="card fmtc"><div class="fmth">📝 Written test · <b>online</b><span>1 test · {sum(v[0] for v in WT.values())} questions · {sum(v[1] for v in WT.values())} min</span></div>{WP}
      <div class="fmtl"><span>⏱ <b>one test</b> · Part A + Part B together · one {sum(v[1] for v in WT.values())}-minute countdown · auto-submit</span><span>✅ 4 options · <b>only 1</b> is correct</span><span>💡 your score + an explanation for every question</span></div></div>
    <div class="card fmtc"><div class="fmth">🎤 Speaking test · <b>with your teacher</b><span>≈ 7 minutes · 20 points</span></div>{SPK}</div>
  </div>
  <div class="tip" style="font-size:16px">🎯 Today we practise <b>every part</b>: Part 1 → warm-up · Part A → language bank &amp; repair · Part B → grammar · Part 2 → role-plays · Part 3 → story</div>
'''))

# warm-up: one question from each lesson
UN = {s: (em, t) for s, em, t in C.UNITS}
WQ = ''.join(f'<div class="wq" data-wq="{i}"><div class="wqh"><span class="sid">{s}</span><span class="wqe">{UN[s][0]}</span><small>{e(UN[s][1])}</small></div>'
             f'<div class="wqt">{pb(f"WQ_{i}")}<span>{e(q)}</span></div></div>' for i, (s, q) in enumerate(C.WARM))
S.append(slide('Warm-up: Speaking Part 1', head('Warm-up · Speaking Part 1', 'c-warm', '11 lessons · <em>11 questions about you</em>') +
               f'  <div class="wqgrid">{WQ}<div class="wq wqgo"><button class="btn y" id="wqPick">🎲 Random question</button><span class="muted">Answer in 2–3 sentences!</span></div></div>\n'
               '  <div class="ftools"><span>Like Speaking Part 1: answer in 2–3 sentences · partner asks one follow-up: Why? / Can you tell me more?</span><button class="btn sm ghost" id="wqReset">↺ Reset</button></div>\n'))

# language bank: situation → what do you say?  (3 slides)
BTOOLS = '  <div class="ftools"><span>↻ Read the situation · say it · then click to check</span><button class="btn sm ghost" data-flipall>🔄 Flip all</button><button class="btn sm ghost" data-flipreset>↺ Reset</button></div>\n'


def bank_card(i, b):
    sid, em, en, vi, say = b
    return (f'<div class="flip bkc" data-flip><div class="in"><div class="fc"><span class="sid">{sid}</span><span class="bke">{em}</span>'
            f'<b>{e(en)}</b><small>{e(vi)}</small><span class="turn">↻</span></div>'
            f'<div class="bk"><span class="sid y">{sid}</span><b>“{e(say)}”</b>{pb(f"BK_{i}", "y")}</div></div></div>')


for k, (rng, name, a, b) in enumerate(C.BANK_PARTS):
    S.append(slide(f'Language bank {k + 1}', head(f'Input · Language bank {k + 1}/3', 'c-input', f'{rng} · <em>{name}</em> — what do you say?') +
                   f'  <div class="bkgrid n{b - a}">' + ''.join(bank_card(i, C.BANK[i]) for i in range(a, b)) + '</div>\n' + BTOOLS))

# grammar at a glance
GG = ''.join(f'<div class="gg"><div class="ggh"><span class="sid">{s}</span><b>{e(p)}</b></div><div class="ggok">✅ {e(ok)}</div><div class="ggno">❌ <s>{e(no)}</s></div></div>'
             for s, p, ok, no in C.GRAM11)
S.append(slide('Grammar at a glance', head('Grammar · Review', 'c-input', 'Grammar at a glance — <em>11 points, 11 traps</em>') +
               f'  <div class="gggrid">{GG}<div class="gg ggtip"><b>💡 Golden rules</b><span>he / she / it → verb<b>-s</b></span><span>did / didn’t → <b>base verb</b></span><span>be → <b>was / were</b>, no did</span><span>adjective + <b>enough</b></span></div></div>\n'))

# grammar clinic: find & fix
FX = ''.join(f'<div class="fx" data-fx="{i}"><span class="n">{i + 1}</span><span class="sid">{s}</span><span class="fxw">❌ {e(w)}</span>'
             f'<span class="fxr">✅ {e(r)} {pb(f"FX_{i}")}</span><span class="fxh">👆 Find the mistake · say it correctly · click</span></div>'
             for i, (w, r, s) in enumerate(C.FIXIT))
S.append(slide('Grammar clinic', head('Practice · Grammar', 'c-prac', 'Grammar clinic 🩺 — <em>find &amp; fix the mistake</em>') +
               f'  <div class="fxgrid">{FX}</div>\n  <div class="ftools"><span>Each sentence has ONE mistake · say the correct sentence before you click</span><button class="btn sm ghost" id="fxAll">👁 All</button><button class="btn sm ghost" id="fxReset">↺ Reset</button></div>\n'))

# words → collocations (S12 syllabus words)
WTOOLS = '  <div class="ftools"><span>↻ Click a card to flip</span><button class="btn sm ghost" data-flipall>🔄 Flip all</button><button class="btn sm ghost" data-flipreset>↺ Reset</button></div>\n'


def word_card(i, v):
    return (f'<div class="flip wc" data-flip><div class="in"><div class="fc"><div class="art eart">{v["em"]}</div>'
            f'<div class="fwd"><b>{e(v["w"])}<span class="fipa">{e(v["ipa"])}</span></b>{pb("VW_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><span class="pos">{e(v["pos"])}</span><b>{e(v["w"])}</b><span class="ipa">{e(v["ipa"])}</span><span class="vi">{e(v["vi"])}</span>{pb("VW_" + str(i), "y")}</div></div></div>')


def phrase_card(i, v):
    col = e(v['col']).replace(e(v['kw']), f'<em>{e(v["kw"])}</em>', 1)
    return (f'<div class="flip pc" data-flip><div class="in"><div class="fc"><div class="art eart sm">{v["em"]}</div>'
            f'<div class="fwd"><b>{col}</b>{pb("VC_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><b>{e(v["col"])}</b><span class="vi">{e(v["col_vi"])}</span><span class="ex">“{e(v["ex"])}”</span>{pb("VC_" + str(i), "y")}</div></div></div>')


for part, idx in ((1, range(0, 4)), (2, range(4, 8))):
    S.append(slide(f'Words → collocations {part}', head(f'Input · Words &amp; collocations {part}/2', 'c-input', 'Checkpoint words → <em>collocation</em>') +
                   '  <div class="fgrid wcgrid">' + ''.join(word_card(i, C.VOCAB[i]) for i in idx) + ''.join(phrase_card(i, C.VOCAB[i]) for i in idx) + '</div>\n' + WTOOLS))

# repair toolkit
groups = []
for g, ph, vi in C.REPAIR:
    if not groups or groups[-1][0] != g: groups.append((g, []))
    groups[-1][1].append((ph, vi))
RB, k = '', 0
for gi, (g, items) in enumerate(groups):
    ids = ','.join(f'RP_{k + j}' for j in range(len(items)))
    rows = ''.join(f'<button class="lline rpl" data-a="RP_{k + j}">{P}<span><b>{e(ph)}</b><small>{e(vi)}</small></span></button>' for j, (ph, vi) in enumerate(items))
    RB += f'<div class="card lkbox rpbox r{gi}"><div class="rh">{"🤔" if gi == 0 else "🛠"} {e(g)} <button class="btn sm y rep" data-rep="{ids}">🔁 Listen &amp; repeat</button></div>{rows}</div>'
    k += len(items)
S.append(slide('Repair toolkit', head('New today · Repair', 'c-input', 'Repair toolkit 🛟 — <em>when the conversation breaks</em>') +
               f'  <div class="row" style="gap:16px;flex:1;min-height:0">{RB}</div>\n'
               '  <div class="tip rptip">💡 Don\'t stop and don\'t switch to Vietnamese. <b>Repair</b> the conversation in English — then keep going!</div>\n'))

# repair practice
RQ = ''.join(f'<div class="lq rq" id="rqq{i}"><span class="n">{i + 1}</span><span class="qt">{e(q)}</span><div class="co">' +
             ''.join(f'<button class="opt" data-rq="{i}" data-o="{e(o)}">{e(o)}</button>' for o in opts) + '</div></div>'
             for i, (q, opts, a) in enumerate(C.REPAIR_Q))
S.append(slide('Repair practice', head('Practice · Repair', 'c-prac', 'Repair practice — <em>choose the best reply</em>') +
               f'  <div class="rqgrid">{RQ}</div>\n  <div class="ftools"><span>Choose · then say the reply with a friendly voice ↗</span><span class="score" id="rqScore">✓ 0 / {len(C.REPAIR_Q)}</span><button class="btn sm ghost" id="rqReset">↺ Reset</button></div>\n'))

# model dialogue
CF = ''.join(f'<div class="cfld"><label>{e(lb)}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide("Model dialogue: Mai's Saturday", head('Model dialogue', 'c-listen', "Mai's Saturday — <em>a review of S07–S11</em>") + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Saturday notes <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="tip" style="font-size:14.5px">🛟 Find <b>2 repairs</b> in the dialogue: one question, one self-correction.</div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play dialogue</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
        <span id="dlgDl"></span>
      </div>
      <div style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600">B = Ben · M = Mai</div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# test practice: one question per screen + a question palette, like the online test
PNAME = {'A': 'Part A · Communication situations', 'B': 'Part B · Grammar'}
def tp_item(i, it):
    part, sid, q, opts, a, why = it
    qh = e(q).replace('___', '<span class="gap"></span>')
    return (f'<div class="tpq{" on" if i == 0 else ""}" data-tpq="{i}"><div class="tph"><span class="tpp">{PNAME[part]}</span><span class="sid">{sid}</span>'
            f'<span class="tpc">Question {i + 1} / {len(C.TEST_PRACTICE)}</span></div><div class="tqt">{qh}</div>'
            f'<div class="tpo">' + ''.join(f'<button class="opt" data-tp="{i}" data-o="{k}"><i>{"ABCD"[k]}</i><span>{e(o)}</span></button>' for k, o in enumerate(opts)) +
            f'</div><div class="tpw">💡 <span>{e(why)}</span></div></div>')
TPQ = ''.join(tp_item(i, it) for i, it in enumerate(C.TEST_PRACTICE))
def tp_dots(part):
    return ''.join(f'<button class="tpd{" cur" if i == 0 else ""}" data-tpgo="{i}">{i + 1}</button>' for i, it in enumerate(C.TEST_PRACTICE) if it[0] == part)
S.append(slide('Test practice: Part A & B', head('Test practice', 'c-prac', 'Like the online test — <em>Part A + Part B</em>') + f'''  <div class="tpwrap">
    <div class="card tpnav">
      <div class="rh2">💬 Part A · situations</div><div class="tpdots">{tp_dots('A')}</div>
      <div class="rh2">📘 Part B · grammar</div><div class="tpdots">{tp_dots('B')}</div>
      <div class="tpnote">✅ 4 options · <b>only 1</b> is correct<br>💡 read the explanation after you choose</div>
      <span class="score" id="tpScore">✓ 0 / {len(C.TEST_PRACTICE)}</span>
      <button class="btn sm ghost" id="tpReset">↺ Reset</button>
    </div>
    <div class="card tpmain">{TPQ}
      <div class="tpbar"><button class="btn sm ghost" id="tpPrev">← Back</button><button class="btn sm" id="tpNext">Next →</button></div>
    </div>
  </div>
'''))

# simulation helpers
TIMER = lambda secs, lab: (f'<div class="card tkc"><div id="tkTime{lab}" class="tkt">{secs // 60}:{secs % 60:02d}</div><div class="tbar"><i id="tkBar{lab}"></i></div></div>'
                           f'<button class="btn ghost" data-tk="{lab}" data-secs="{secs}">⏱ Start {secs // 60 if secs % 60 == 0 else secs / 60:g} min</button>')
REPAIR_CARD = ('<div class="card irc"><div class="rh">🛟 Interruption · like the test</div><p>Listener: interrupt <b>once</b> — <i>“Sorry, could you say that again?”</i> '
               'Speaker: repair and continue.</p></div>')

# simulation 1
S.append(slide('Role-play 1: Language centre', head('Speaking Part 2 · Role-play 1 · S01–S04', 'c-speak', 'New at the <em>language centre</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="col" style="width:330px;flex:none;gap:10px">
      <div class="card simc" id="s1Card"><div class="rh">🪪 Student card</div><p class="muted">Click “New student”.</p></div>
      <div class="card simroles"><p><b class="rb a">A</b> Receptionist — ask every question in the template.</p><p><b class="rb b">B</b> New student — use the card (or your real information).</p></div>
      {REPAIR_CARD}
    </div>
    {frame(C.SIM1_FRAME, '🗣 Template — change only the blue words', C.ROLES, 'A = receptionist · B = student', cls='simfr s1fr')}
    <div class="col" style="width:200px;flex:none;gap:10px">
      <button class="btn y" id="s1New">🎲 New student</button>
      {TIMER(180, '1')}
      <div class="tip" style="font-size:14px">⏳ 30 s to prepare (like the test) · then swap roles.</div>
    </div>
  </div>
'''))

# simulation 2: four stops
TABS = ''.join(f'<button class="stop{" on" if i == 0 else ""}" data-stop="{i}"><span>{s["em"]}</span><b>{e(s["name"])}</b><small>{s["sid"]}</small></button>' for i, s in enumerate(C.STOPS))
PANES = ''.join(f'<div class="stpane{" on" if i == 0 else ""}" data-pane="{i}">{frame(s["frame"], "🗣 Template — change only the blue words", C.ROLES, "A = local / staff · B = you", cls="simfr s2fr")}</div>' for i, s in enumerate(C.STOPS))
S.append(slide('Role-play 2: Out & about', head('Speaking Part 2 · Role-play 2 · S05–S08', 'c-speak', 'Out &amp; about — <em>4 stops in town</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="col" style="width:250px;flex:none;gap:8px">{TABS}</div>
    <div class="col grow" style="gap:10px;min-width:0">
      <div class="card simc wide" id="s2Card"><div class="rh">🎴 Situation card</div><p class="muted">Choose a stop · click “New card”.</p></div>
      {PANES}
    </div>
    <div class="col" style="width:200px;flex:none;gap:10px">
      <button class="btn y" id="s2New">🎲 New card</button>
      {TIMER(120, '2')}
      <div class="tip" style="font-size:14px">🛟 Use one repair phrase at every stop.</div>
    </div>
  </div>
'''))

# simulation 3: a problem call + a story
FQ = ''.join(f'<label class="stg"><input type="checkbox"><span>❓</span>{e(t)}</label>' for t in C.FOLLOW)
S.append(slide('Role-play 3: Call & story', head('Speaking Part 2 + 3 · S09–S11', 'c-speak', 'A problem call <em>+ a story</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="col grow" style="gap:8px;min-width:0">
      <div class="simtop"><div class="card simc mini" id="s3Call"><b>☎️ Call card</b><span class="muted">Click “New cards”.</span></div><div class="card simc mini" id="s3Story"><b>📖 Story card</b><span class="muted">Click “New cards”.</span></div></div>
      <div class="row" style="gap:10px;flex:1;min-height:0">
        {frame(C.CALL_FRAME, '☎️ Part 2 · role-play: the call', {'C': 'C', 'A': 'A'}, 'C = caller · A = agent', cls='simfr s3fr')}
        {frame(C.STORY_FRAME, '📖 Part 3 · tell a story', None, 'past simple!', cls='simfr s3fr')}
      </div>
    </div>
    <div class="col" style="width:220px;flex:none;gap:8px">
      <button class="btn y" id="s3New">🎲 New cards</button>
      {TIMER(150, '3')}
      <div class="card stgs"><div class="rh">✋ Listener: ask 2 questions</div>{FQ}</div>
    </div>
  </div>
'''))

# speaking checkpoint: format + rubric
TP = ''.join(f'<div class="tp"><span class="tpi">{ic}</span><div><b>{e(p)}</b><small>⏱ {e(t)}</small><p>{e(w)}</p></div></div>' for ic, p, t, w in C.TEST_PARTS)
RU = ''.join(f'<div class="ru"><b>{e(c)}</b><small>{e(vi)}</small><p>{e(w)}</p><div class="rus">1 · 2 · 3 · 4 · 5</div></div>' for c, vi, w in C.RUBRIC)
S.append(slide('Speaking test', head('Checkpoint · Speaking test', 'c-wrap', 'Your speaking test — <em>what to expect</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="width:470px;flex:none;gap:10px"><div class="rh2">📋 3 parts · about 7 minutes</div>{TP}</div>
    <div class="col grow" style="gap:10px;min-width:0"><div class="rh2">⭐ 4 criteria · 5 points each = 20</div><div class="rugrid">{RU}</div>
      <div class="tip" style="font-size:15px">💡 Mistakes are OK — <b>repair them</b>. Long silence is not OK — say <i>“Let me think…”</i></div></div>
  </div>
'''))

# wrap-up: self-check
CD = ''.join(f'<label class="cd"><span class="sid">{s}</span><span class="grow">I can {e(t)}</span><input type="checkbox"></label>' for s, t in C.CANDO)
KEY = [ph for g, ph, vi in C.REPAIR] + [v['col'] for v in C.VOCAB]
S.append(slide('Wrap-up', head('Wrap-up', 'c-wrap', 'Self-check — <em>what can you do now?</em>') + '  <div class="row" style="gap:18px;flex:1;min-height:0">\n    <div class="cdgrid">' + CD +
               '</div>\n    <div class="card keys kk12"><div class="rh">🔑 Key language today</div><div class="kchips">' + ''.join(f'<span>{e(k)}</span>' for k in KEY) + '</div></div>\n  </div>\n'
               '  <div class="ftools"><span>Tick ✓ what you can do · not sure? Review that lesson before the checkpoint</span><span class="score" id="cdScore">0 / 11</span></div>\n'))

S.append(slide('Checkpoint test (online)', head('After class', 'c-listen', 'Your <em>Checkpoint test</em> — online') + f'''  <div class="hw hw2">
    <div class="card"><h3>🧪 One test · {sum(v[0] for v in WT.values())} questions · {sum(v[1] for v in WT.values())} minutes</h3>
      <div class="steps">
        <div class="step"><span class="n">A</span><div><b>Part A · Communication situations</b> — <span class="nw">questions {QR['A']}</span></div></div>
        <div class="step"><span class="n">B</span><div><b>Part B · Grammar</b> — <span class="nw">questions {QR['B']}</span></div></div>
        <div class="step"><span class="n">⏱</span><div>One countdown for A + B: it starts when you press <b>Start</b> · auto-submit when time is up</div></div>
        <div class="step"><span class="n">💡</span><div>See your score + an explanation for every question · your answers go to the teacher</div></div>
        <div class="step"><span class="n">📝</span><div>Before the test (optional): <b>review homework</b> — vocabulary, grammar, reading, listening, translation</div></div>
      </div>
    </div>
    <div class="card qrcard"><h3>🧪 Open the test</h3>{qr_svg(TEST_URL)}
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S12 → 🧪 Làm bài test</p><span class="pass">{sum(v[0] for v in WT.values())} questions · {sum(v[1] for v in WT.values())} minutes</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">Well done — checkpoint 1!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 13</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Plans, Goals &amp; Intentions</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
