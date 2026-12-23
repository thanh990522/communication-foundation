from frames import frame, slots
# Slides for S17 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 06 · Session 17</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Advice, Rules<br><span>&amp; Obligation</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '👍', 'Warm-up · Good or bad advice?', 'You should…'),
      ('input', '🗂', 'Four meanings', 'should · must · mustn’t · don’t have to'),
      ('input', '🃏', 'Words → collocations', 'get enough rest · make an appointment…'),
      ('input', '📘', 'Grammar', 'should · must / have to · mustn’t · don’t have to'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '💬', 'Model dialogue', 'Mai’s ankle'),
      ('listen', '👂', 'Pronunciation', 'mustn’t or don’t have to? · /hæftə/'),
      ('listen', '🎧', 'Listening', 'First aid at home'),
      ('speak', '🃏', 'Advice cards', 'problem → advice'),
      ('speak', '📋', 'The doctor’s orders', '4 meanings'),
      ('speak', '🗣', 'Advice conversation', 'output'),
      ('prac', '🚦', 'Real-life task + game', 'a suggestion · sign race')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('💡', 'Give advice', "You should probably… / If I were you, I'd…"),
       ('✅', 'Say what is necessary', 'You have to… / You must…'),
       ('⛔', 'Say what is not allowed', "You mustn't…"),
       ('🆗', 'Say what is not necessary', "You don't have to…"),
       ('🗣', 'Have an advice conversation', 'with all four meanings')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: good advice or bad advice?
AV = ''.join(f'''<div class="avc" data-v="{i}"><span class="ave">{em}</span><b>{e(t)}</b><div class="avb"><button class="opt" data-g="1">👍 good</button><button class="opt" data-g="0">👎 bad</button></div></div>'''
             for i, (em, t, g) in enumerate(C.ADVICE))
S.append(slide('Warm-up: Good or bad advice?', head('Warm-up', 'c-warm', 'Good advice 👍 or bad advice 👎?') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="avgrid">{AV}</div>
    <div class="col" style="width:340px;flex:none;gap:10px">
      <div class="card" style="padding:12px 14px;text-align:center"><div class="rh" style="justify-content:center">Score</div><div class="score" id="avN" style="font-size:30px">0 / {len(C.ADVICE)}</div></div>
      {frame([('A', 'I think it’s {good} advice.'), ('A', 'You should {drink water} because {…}.'), ('B', 'I agree. / I don’t agree.')], '🗣 Say why', roles={'A': 'A', 'B': 'B'})}
      <div class="tip" style="font-size:15px">💡 <b>should</b> = it’s a good idea<br>💡 <b>shouldn’t</b> = it’s a bad idea</div>
    </div>
  </div>
'''))

# 5 input: four meanings (sort)
SB = ''.join(f'<div class="sbin" data-u="{i}"><div class="sbh"><span>{em}</span><b>{e(t)}</b><small>{e(s)}</small></div><div class="sbl" id="sbl{i}"></div></div>' for i, (em, t, s) in enumerate(C.USES))
SC = ''.join(f'<div class="sbc" data-s="{i}">{pb(f"SO_{i}")}<span>{e(t)}</span></div>' for i, (t, u) in enumerate(C.SORT))
S.append(slide('Four meanings', head('Input · Modal verbs', 'c-input', 'Four meanings — <em>sort the sentences</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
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
S.append(slide('Model dialogue: Mai’s ankle', head('Model dialogue', 'c-listen', 'Mai’s ankle — <em>rules from the doctor + advice</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 The doctor’s rules <span>LISTEN &amp; WRITE</span></div>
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
      <div class="row" style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600;align-items:center;gap:10px">T = Tuan · M = Mai <span id="dlgDl"></span></div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: mustn't or don't have to? + reduced have to
HT = ''.join(f'<button class="lline" data-a="HT_{i}">{P}<span><b>{e(t)}</b> <span class="fipa">{e(ip)}</span></span></button>' for i, (t, ip) in enumerate(C.HAVETO))
_RS = _re.compile("(?<![A-Za-z])([A-Z][A-Z\u2019']+)(?![a-z])")
def _stress(t): return _RS.sub(lambda m: '<b class="cst">' + m.group(1).lower() + '</b>', t)
ST = ''.join(f'<button class="lline" data-a="ST_{i}">{P}<span>{_stress(e(t))}</span></button>' for i, t in enumerate(C.STRESS))
I1 = ','.join(f'HT_{i}' for i in range(len(C.HAVETO))) + ',' + ','.join(f'ST_{i}' for i in range(len(C.STRESS)))
S.append(slide('Pronunciation: mustn’t or don’t have to?', head('Pronunciation', 'c-listen', '<em>mustn’t</em> or <em>don’t have to</em>? 👂 · have to = /hæftə/') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame"><div class="rh">👂 Listen: which one? <span class="score" id="hlS">0 / 0</span></div>
      <button class="btn y hlplay" id="hlPlay">▶ Play a sentence</button>
      <div class="row hlch"><button class="opt hlo" data-h="a">⛔ <b>mustn’t</b><small>not allowed</small></button><button class="opt hlo" data-h="b">🆗 <b>don’t have to</b><small>not necessary</small></button></div>
      <div class="hlfb" id="hlFb"><span class="muted">Play → choose → check.</span></div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🗣 Reduced <i>have to</i> &amp; stress <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{HT}{ST}
      <div class="tip" style="font-size:14.5px">have to → <b>/hæftə/</b> · has to → <b>/hæstə/</b> · mustn’t: the <b>t</b> is silent → /ˈmʌsnt/ · <b class="cst">red words</b> are strong.</div></div>
  </div>
'''))

# listening (real recording, played from the source)
S.extend(listen_slides(slide, head, C.LISTEN, I.ADVICE_ART, SID))

# speaking: advice cards
S.append(slide('Advice cards', head('Speaking · Advice', 'c-speak', 'Advice cards 🃏 — <em>a problem → your advice</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="adDeal"><span>🃏</span><b>Deal a card</b><small id="adLeft">{len(C.PROBLEMS)} cards</small></button>
        <div class="pbcard" id="adCard"><span class="muted">A reads the problem. B gives two pieces of advice.</span></div></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm ghost" id="adEx">💡 Example</button><button class="btn sm ghost" id="adReset">↺ Shuffle</button></div>
      <div class="rex" id="adExT"></div>
    </div>
    <div class="col" style="width:390px;flex:none;gap:10px">
      {frame(C.AD_FRAME, '🗣 Problem → advice', roles={'A': 'A', 'B': 'B'})}
      <div class="tip" style="font-size:15px">🔗 Add a reason: <b>because</b> … / <b>so</b> …<br>🔁 After 2 cards, swap roles.</div>
    </div>
  </div>
'''))

# speaking: the doctor's orders
TAG = {0: 'ok', 1: 'no', 2: 'nn', 3: 'gi'}
OR = ''.join(f'''<div class="sit ord" data-si="{i}"><div class="sih"><span>{em}</span><b>{e(t)}</b><label class="sichk"><input type="checkbox"> done</label></div>
  <div class="odl">{''.join(f'<div class="odi {TAG[k]}"><span>{C.ORDER_TAGS[k][0]}</span>{e(x)}</div>' for k, x in enumerate(items))}</div>
  <button class="btn sm ghost sib">💡 Model</button><div class="sim">“{e(m)}”</div></div>''' for i, (em, t, items, m) in enumerate(C.ORDERS))
LEG = ' · '.join(f'{ic} <b>{e(w)}</b>' for ic, w in C.ORDER_TAGS)
S.append(slide('The doctor’s orders', head('Speaking · Rules', 'c-speak', 'The doctor’s orders 📋 — <em>tell your friend the rules</em>') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="sitgrid">{OR}</div>
    <div class="row" style="gap:10px;align-items:center;justify-content:center"><span class="tip" style="font-size:15px;margin:0">🗣 “The doctor says… I {LEG}”</span><button class="btn sm y" id="siT">⏱ 30 s each</button><span class="tkt" id="siTime" style="font-size:28px">0:30</span></div>
  </div>
'''))

# output: advice conversation (all four meanings)
TC = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.TALK_CHECK)
TP = ''.join(f'<button class="tpb" data-tp="{i}"><span>{em}</span>{e(t)}</button>' for i, (em, t) in enumerate(C.TALK_PROBS))
S.append(slide('Advice conversation', head('Speaking · Output', 'c-speak', 'Advice conversation — <em>use all four meanings</em> 🗣') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="card tpbox"><div class="rh">1️⃣ A chooses a problem</div><div class="tpgrid">{TP}</div></div>
      <div class="card tcbox"><div class="rh">2️⃣ A ticks what B says <span class="score" id="tcN">0 / {len(C.TALK_CHECK)}</span></div><div class="tcg">{TC}</div></div>
    </div>
    <div class="col" style="width:300px;flex:none;gap:10px">
      <div class="card tkc"><div id="tkTime" class="tkt">2:00</div><div class="tbar"><i id="tkBar"></i></div></div>
      <button class="btn y" id="tkStart">⏱ Start 2 minutes</button><button class="btn sm ghost" id="tcReset">↺ Reset ticks</button>
      <div class="tip" style="font-size:15px">🔁 Then swap: B chooses a problem, A gives advice.</div>
    </div>
  </div>
'''))

# real-life task: one helpful suggestion
GC = ''.join(f'<div class="gcl"><span>{em}</span><label>{e(l)}</label><input id="sg{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.SUG_CARD))
S.append(slide('Real-life task: a helpful suggestion', head('Real-life task', 'c-speak', 'Give <em>one helpful suggestion</em> to a classmate 💡') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard"><div class="rh">📝 My suggestion card</div>{GC}<button class="btn sm" id="sgMake">✨ Make my message</button></div>
    <div class="card ycout"><div class="rh">💬 My message</div><div id="sgTx" class="sttx"><span class="muted">Fill in the card, then click “Make my message”.</span></div>
      <div class="tip" style="font-size:15px">🗣 Now say it to your classmate. They answer: <i>That's a good idea. Thanks!</i><br>📲 After class: send it to them in English.</div></div>
  </div>
'''))

# game: sign race
S.append(slide('Game: Sign race', head('Game', 'c-prac', 'Sign race 🚦 — <em>what’s the rule?</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="rcDeal"><span>🚦</span><b>Next sign</b><small id="rcLeft">{len(C.SIGNS)} signs</small></button>
        <div class="pbcard rccard sgcard" id="rcCard"><span class="muted">Click “Next sign”. The first team to say the rule correctly wins the point.</span></div></div>
      <div class="rex" id="rcAns"></div>
    </div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="rcteams"><div class="card rct"><b>🔵 Team A</b><span id="rcA">0</span><button class="btn sm" data-rc="A">+1</button></div>
        <div class="card rct"><b>🟡 Team B</b><span id="rcB">0</span><button class="btn sm y" data-rc="B">+1</button></div></div>
      <button class="btn sm ghost" id="rcShow">👁 Show the answer</button>
      <div class="tip" style="font-size:15px">✅ You <b>have to</b>… · ⛔ You <b>mustn't</b>… · 🆗 You <b>don't have to</b>…</div>
      <button class="btn sm ghost" id="rcReset">↺ New game</button>
    </div>
  </div>
'''))

WRAP = [('💡', "I can give advice: You should probably… / If I were you, I'd…"),
        ('✅', 'I can say what is necessary: You have to… / must…'),
        ('⛔', "I can say what is not allowed: You mustn't…"),
        ('🆗', "I can say what is not necessary: You don't have to…"),
        ('🗣', 'I can have an advice conversation')]
KEY = [v['col'] for v in C.VOCAB] + ['You should probably…', "You mustn't…", "You don't have to…", "If I were you, I'd…", 'because · however · unless · so · in addition']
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
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S17 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 18</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">At the Clinic &amp; Pharmacy</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
