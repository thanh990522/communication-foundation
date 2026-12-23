"""Listening slides (from S08 on): a real recording on two slides.

1. Questions — player + one list of questions in the order of the recording. Clicking an option only selects it;
   "Check" marks every answer at once and shows the score (nothing is revealed before that).
2. Script — the full transcript, copied onto the slide as chat bubbles. "Show answers" highlights the words in the
   script that answer each question, with the question number.

Content (C.LISTEN):
  slide   short name used in the slide titles, e.g. 'Getting a refund'
  title, source, url, url_slow ('' = none), dur (seconds), gloss [(word, meaning)] — shown on the script slide only
  names   {key: speaker name}
  script  [(key, text)]  — text may mark the answer to question n as [[n|words]]
  qs      [('mc', question, options, answer) | ('gap', question with ___, [accepted answers])]  — in script order

Question rules: each question asks a different point; no question, option or title gives away another answer;
wrong options are things said in the recording or easy to mishear, not silly choices.
"""
import html, json, os, re
from mcshuffle import shuffle_rows

e = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
JS = open(os.path.join(HERE, 'listening.js'), encoding='utf-8').read()
CSS = open(os.path.join(HERE, 'listening.css'), encoding='utf-8').read()
MARK = re.compile(r'\[\[(\d+)\|([^\]]+)\]\]')


def check(L):
    """every question has its answer marked in the script, and every mark points to a question"""
    marks = {int(m.group(1)) for _, t in L['script'] for m in MARK.finditer(t)}
    want = set(range(1, len(L['qs']) + 1))
    assert marks == want, (L['slide'], 'script marks', sorted(marks), 'questions', sorted(want))
    for q in L['qs']:
        if q[0] == 'mc':
            assert q[3] in q[2], q


def _players(L):
    b = '<button class="btn" data-a="EL">▶ Normal</button>'
    if L.get('url_slow'):
        b += '<button class="btn ghost" data-a="EL2">▶ Slower</button>'
    return b


def listen_slides(slide, head, L, art, sid):
    check(L)
    mc = [i for i, q in enumerate(L['qs']) if q[0] == 'mc']
    shuf = shuffle_rows([(L['qs'][i][1], L['qs'][i][2], L['qs'][i][3]) for i in mc], f'{sid}-LS')
    qs = list(L['qs'])
    for i, r in zip(mc, shuf):
        qs[i] = ('mc', r[0], r[1], r[2])

    cards = ''
    for n, q in enumerate(qs, 1):
        if q[0] == 'mc':
            opts = ''.join(f'<button class="ls-opt"{" data-ok=1" if o == q[3] else ""}>{e(o)}</button>' for o in q[2])
            cards += (f'<div class="ls-q" data-t="mc"><div class="ls-qh"><span class="ls-n">{n}</span><span class="ls-qt">{e(q[1])}</span></div>'
                      f'<div class="ls-o">{opts}</div></div>')
        else:
            qt = e(q[1]).replace('___', '<input class="ls-in" autocomplete="off" spellcheck="false">')
            cards += (f'<div class="ls-q" data-t="gap" data-ans="{e(json.dumps(q[2]))}"><div class="ls-qh"><span class="ls-n">{n}</span>'
                      f'<span class="ls-qt">{qt}</span></div><div class="ls-key"></div></div>')
    m, s = divmod(int(L['dur']), 60)
    rows = (len(qs) + 1) // 2

    names = list(L['names'])
    def text(t):
        out, k = '', 0
        for mt in MARK.finditer(t):
            out += e(t[k:mt.start()]) + f'<mark class="ls-ev"><i>{mt.group(1)}</i>{e(mt.group(2))}</mark>'
            k = mt.end()
        return out + e(t[k:])
    lines = [f'<div class="ls-b sp{names.index(w)}"><b>{e(L["names"][w])}</b><span>{text(t)}</span></div>' for w, t in L['script']]
    words = sum(len(t.split()) for _, t in L['script'])
    size = 'xl' if words < 120 else 'm'   # one column for a short script; font size is fitted in the browser
    if size == 'm':
        # two explicit columns, split in script order where the running length is closest to half
        # (browser column balancing can push the last lines into a hidden third column)
        ln = [len(t) + 12 for _, t in L['script']]
        cut = min(range(1, len(ln)), key=lambda k: abs(sum(ln[:k]) - sum(ln[k:])))
        bub = f'<div class="ls-col">{"".join(lines[:cut])}</div><div class="ls-col">{"".join(lines[cut:])}</div>'
    else:
        bub = ''.join(lines)
    gl = ''.join(f'<span><b>{e(a)}</b> {e(b)}</span>' for a, b in L.get('gloss', []))

    return [slide(f'Listening: {L["slide"]}', head('Listening', 'c-listen', f'{e(L["slide"])} — <em>{e(L.get("tag", "a real conversation"))}</em>') + f'''  <div class="ls">
    <aside class="ls-side">
      <div class="ls-art">{art}</div>
      <div class="card ls-player"><div class="ls-pt">🎧 {e(L['title'])}</div><div class="ls-pb">{_players(L)}</div>
        <div class="ls-meta">⏱ {m}:{s:02d} · listen twice</div></div>
      <div class="ls-act"><button class="btn y" data-lscheck>✓ Check</button><button class="btn sm ghost" data-lsreset title="Reset">↺</button><span class="ls-score" data-lsscore>– / {len(qs)}</span></div>
      <button class="btn ls-sbtn" data-lsscript>📜 Show script</button>
    </aside>
    <div class="ls-main">
      <div class="ls-qs" style="grid-template-rows:repeat({rows},1fr)">{cards}</div>
      <div class="card ls-ov" hidden>
        <div class="ls-bar"><b class="ls-ovt">📜 Script</b><button class="btn sm y" data-lsshow>💡 Show answers</button><div class="ls-gl">{gl}</div></div>
        <div class="ls-scr {size}" style="--nc:{max(len(n) for n in L['names'].values())}">{bub}</div>
        <div class="ls-src">Audio &amp; transcript: {e(L['source'])}</div>
      </div>
    </div>
  </div>
''')]
