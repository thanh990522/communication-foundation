from frames import frame, slots
# Slides for S14 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 05 · Session 14</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Invitations &amp;<br><span>Social Arrangements</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🎟', 'Warm-up · Event posters', 'yes or no?'),
      ('input', '💬', 'A chat thread', 'invite → decline → new plan'),
      ('input', '🃏', 'Words → collocations', 'accept an invitation · decline politely…'),
      ('input', '📘', 'Grammar', "would like to · How about + V-ing · Let's"),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '💬', 'Model dialogue', 'Hoa invites Ben'),
      ('listen', '🎯', 'Pronunciation', "I'd / we're · friendly tone"),
      ('listen', '🎧', 'Listening', 'Social life'),
      ('speak', '📅', 'Diary clash', 'find a free evening'),
      ('speak', '📲', 'Invitation message', 'real-life task'),
      ('prac', '🎡', 'Game: Reply roulette', 'accept · decline · suggest')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('💌', 'Invite someone', 'Would you like to come?'),
       ('✅', 'Accept an invitation', "I'd love to! What time?"),
       ('🙏', 'Decline politely', "I'd love to, but I'm busy."),
       ('🔁', 'Suggest another plan', 'How about Sunday instead?'),
       ('📅', 'Arrange time &amp; place', "That sounds like a plan. We're meeting at six.")]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: event posters
PO = ''.join(f'''<div class="pst" data-pst="{i}"><span class="pse">{em}</span><b>{e(t)}</b><small>{e(w)}</small>
  <div class="psr"><span class="pyes">✅ {e(a)}</span><span class="pno">🙏 {e(d)}</span></div></div>''' for i, (em, t, w, a, d) in enumerate(C.POSTERS))
S.append(slide('Warm-up: Event posters', head('Warm-up', 'c-warm', 'Event posters — <em>would you go?</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="pstgrid">{PO}</div>
    <div class="col" style="width:330px;flex:none;gap:10px">
      {frame([('A', 'Would you like to come to {movie night} on {Friday}?'), ('B', "Yes! I'd love to."), ('B', "Sorry, I'm {working} on {Friday}.")], '🗣 Ask a partner', roles={'A': 'A', 'B': 'B'})}
      <div class="tip" style="font-size:15px">Click a poster to see two possible replies.<br>Which one is <b>your</b> answer?</div>
      <button class="btn sm ghost" id="pstReset">↺ Reset</button>
    </div>
  </div>
'''))

# 5 a chat thread (step reveal)
def hl(t):
    for k in ('invitations', 'available', 'arrange', 'cancel', 'declined politely', 'join', 'convenient time', "Would you like to", "I'd love to, but", 'How about', 'instead', 'That sounds like a plan', 'unfortunately', 'If'):
        t = _re.sub(r'\b' + _re.escape(k) + r'\b', lambda m: f'<b>{m.group(0)}</b>', t, count=1)
    return t


CH = ''.join(f'<div class="msg {"me" if w == "M" else "them"}" id="ch{i}"><div class="mtx"><i>{C.CHAT_NAMES[w]}</i>{hl(e(t))}<small>{e(v)}</small></div>{pb(f"CH_{i}")}</div>' for i, (w, t, v) in enumerate(C.CHAT))
FIND = [('💌', 'an invitation'), ('🙏', 'a polite “no”'), ('🔁', 'a new plan'), ('📍', 'a time and a place'), ('🌧', 'an “if” sentence')]
S.append(slide('A chat thread', head('Input · Invitations', 'c-input', "Vy's birthday — <em>a chat thread</em>") + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="phone"><div class="phd">💬 Vy &amp; Minh</div><div class="phb" id="chatBox">{CH}</div></div>
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="row" style="gap:8px"><button class="btn" id="chNext">Next message ▶</button><button class="btn sm ghost" id="chAll">👁 All</button><button class="btn sm ghost" id="chVi">🇻🇳 Vietnamese</button><button class="btn sm ghost" id="chReset">↺</button></div>
      <div class="card chfind"><div class="rh">🔍 Find in the chat</div>{''.join(f'<label class="chk"><span class="wi">{ic}</span><span class="grow">{e(t)}</span><input type="checkbox"></label>' for ic, t in FIND)}</div>
      <div class="tip" style="font-size:15px">Linkers: <b>unfortunately · but · instead · if · so</b></div>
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

# model dialogue
CF = ''.join(f'<div class="cfld"><label>{lb}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide('Model dialogue: Hoa invites Ben', head('Model dialogue', 'c-listen', 'Hoa invites Ben — <em>a new plan</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 The plan <span>LISTEN &amp; WRITE</span></div>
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
      <div style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600">H = Hoa · B = Ben</div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: contractions + friendly intonation
CO = ''.join(f'<button class="lline" data-a="CO_{i}">{P}<span><b>{e(t)}</b> <span class="fipa">{e(ip)}</span></span></button>' for i, (t, ip) in enumerate(C.CONTR))
IN = ''.join(f'<button class="lline" data-a="IN_{i}">{P}<span>{e(t)} <b class="arw {"up" if a == "↗" else "dn"}">{a}</b></span></button>' for i, (t, a) in enumerate(C.INTON))
I1 = ','.join(f'CO_{i}' for i in range(len(C.CONTR))); I2 = ','.join(f'IN_{i}' for i in range(len(C.INTON)))
S.append(slide("Pronunciation: I'd · we're · friendly tone", head('Pronunciation', 'c-listen', "Contractions <em>I'd · we're</em> · a friendly tone") + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card lkbox pk13" style="width:420px;flex:none"><div class="rh">✂️ Short forms <button class="btn sm y rep" data-rep="{I1}">🔁 Listen &amp; repeat</button></div>{CO}
      <div class="tip" style="font-size:14.5px">Say the short form: <b>I'd love to</b> — not <i>I would love to</i>.</div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🎵 Friendly tone <button class="btn sm y rep" data-rep="{I2}">🔁 Listen &amp; repeat</button></div>{IN}
      <div class="tip" style="font-size:14.5px"><b class="arw up">↗</b> yes/no questions go <b>up</b> · <b class="arw dn">↘</b> answers go <b>down</b>. Smile when you say it! 😊</div></div>
  </div>
'''))

# listening (real recording, played from the source)
S.extend(listen_slides(slide, head, C.LISTEN, I.SOCIAL_ART, SID))

# speaking: diary clash
S.append(slide('Diary clash', head('Speaking · Output', 'c-speak', 'Diary clash 📅 — <em>find an evening you are both free</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="card diary" id="dyA"><div class="dyh">🅰 Student A <button class="btn sm ghost" data-cover="dyA">🙈 Cover</button></div><div class="dyl" id="dyAl"></div></div>
    <div class="card diary" id="dyB"><div class="dyh">🅱 Student B <button class="btn sm ghost" data-cover="dyB">🙈 Cover</button></div><div class="dyl" id="dyBl"></div></div>
    <div class="col" style="flex:1;gap:9px;min-width:0">
      {frame(C.DIARY_FRAME, '🗣 Invite · decline · suggest', roles={'A': 'A', 'B': 'B'})}
      <div class="card dyans"><b>Our plan: which evening?</b><div class="dyds" id="dyDays"></div><span id="dyMsg" class="muted">Talk first — then click the day.</span></div>
      <button class="btn y" id="dyNew">🎲 New diaries</button>
    </div>
  </div>
'''))

# real-life task: invitation message
def chips(name, arr):
    return ''.join(f'<button class="opt cmo" data-cm="{name}" data-v="{e(v)}">{e(v)}</button>' for v in arr)


S.append(slide('Real-life task: invitation message', head('Real-life task', 'c-speak', 'Invite someone by <em>English message</em> 📲') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col cmcol" style="width:520px;flex:none">
      <div class="gcl"><span>👤</span><label>Friend's name</label><input id="cmName" autocomplete="off" placeholder="Lan"></div>
      <div class="rh2">🎉 What?</div><div class="pbs">{chips('events', C.COMPOSE['events'])}</div>
      <div class="rh2">📅 When?</div><div class="pbs">{chips('days', C.COMPOSE['days'])}</div>
      <div class="rh2">📍 Where?</div><div class="pbs">{chips('places', C.COMPOSE['places'])}</div>
      <div class="rh2">⏰ Time</div><div class="pbs">{chips('times', C.COMPOSE['times'])}</div>
    </div>
    <div class="phone ph2"><div class="phd">💬 <span id="cmTo">Friend</span></div><div class="phb" id="cmBox"><div class="muted" style="padding:10px">Choose what, when, where and a time.</div></div>
      <div class="row cmr"><button class="btn sm" data-rep2="yes">✅ Accept</button><button class="btn sm ghost" data-rep2="no">🙏 Decline + new plan</button></div></div>
  </div>
  <div class="ftools"><span>📲 After class: send a real invitation in English to one friend!</span></div>
'''))

# game: reply roulette
TY = ''.join(f'<div class="rty" data-ty="{i}"><span>{em}</span><b>{e(t)}</b></div>' for i, (em, t, ex) in enumerate(C.ROULETTE['types']))
S.append(slide('Game: Reply roulette', head('Game', 'c-prac', 'Reply roulette 🎡 — <em>spin and answer in 10 seconds</em>') + f'''  <div class="col" style="flex:1;min-height:0;gap:14px">
    <div class="rtys">{TY}</div>
    <div class="card rinv"><span class="muted">Teacher / partner reads:</span><b id="rInv">🎡 Press “Spin”!</b></div>
    <div class="row" style="gap:12px;justify-content:center;align-items:center">
      <button class="btn y" id="rSpin">🎡 Spin</button><div class="tkt rtime" id="rTime">10</div><button class="btn sm ghost" id="rEx">💡 Example</button>
    </div>
    <div class="rex" id="rExTx"></div>
  </div>
'''))

WRAP = [('💌', 'I can invite: Would you like to…?'),
        ('✅', "I can accept: I'd love to! What time?"),
        ('🙏', "I can decline politely: I'd love to, but…"),
        ('🔁', 'I can suggest: How about… instead?'),
        ('📅', "I can arrange: That sounds like a plan. We're meeting at…")]
KEY = [v['col'] for v in C.VOCAB] + ['Would you like to…?', "I'd love to, but…", 'How about… instead?', 'That sounds like a plan.', 'unfortunately · but · instead · if · so']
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
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S14 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 15</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Predictions, Decisions &amp; Offers</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
