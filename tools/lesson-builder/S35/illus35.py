"""Original flat SVG illustrations for S35 (same palette/helpers as S02–S34)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S13'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK  # noqa
from illus03 import person, head, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble, receipt, table  # noqa


def desk(x, y, w=90):
    return f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="5" fill="#8B5A2B"/><rect x="{x - 4}" y="{y - 6}" width="{w + 8}" height="8" rx="3" fill="#A86B35"/>'


WORD = {
    'scenario': svg(emo(70, 64, '🎬', 54) + f'<rect x="112" y="34" width="64" height="44" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>'
                    + txt(144, 54, 'SCENE', 11, B) + txt(144, 70, '1', 15, N) + txt(100, 116, 'real life', 14, B), YS),
    'negotiate': svg(person(48, 54, B, N, .8) + person(152, 54, Y, '#8B4513', .8) + emo(100, 100, '🤝', 34)),
    'clarify': svg(emo(78, 66, '🔍', 54) + txt(140, 76, '?', 56, RED), YS),
    'confirm': svg(f'<rect x="56" y="22" width="88" height="100" rx="10" fill="{W}" stroke="{N}" stroke-width="3"/>'
                   + ''.join(f'<rect x="70" y="{40 + k * 24}" width="16" height="16" rx="4" fill="{G}"/><path d="M73 {48 + k * 24}l4 4l7 -8" stroke="{W}" stroke-width="3" fill="none"/>'
                             f'<rect x="94" y="{44 + k * 24}" width="38" height="8" rx="4" fill="{GR}"/>' for k in range(3))),
    'apologise': svg(person(76, 58, B, N, .9) + emo(140, 54, '🙏', 40) + txt(140, 106, 'Sorry!', 15, RED), YS),
    'suggest': svg(emo(62, 62, '💡', 54) + f'<path d="M104 70h40" stroke="{N}" stroke-width="4"/><path d="M140 62l10 8l-10 8" fill="none" stroke="{N}" stroke-width="4"/>'
                   + badge(120, 92, 'Plan B', G, W, 13, 64)),
    'respond': svg(bubble(24, 24, 84, 34, B) + txt(66, 46, 'Guess what?', 11, W) + bubble(92, 72, 88, 34, Y, 'right') + txt(136, 94, 'Oh, really?', 12, N), YS),
    'resolve': svg(emo(72, 66, '🔧', 50) + f'<circle cx="140" cy="66" r="26" fill="{G}"/><path d="M127 66l9 9l17 -18" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>'),
}

PHRASE = {
    'scenario': svg(person(56, 56, G, N, .8) + desk(96, 84, 90) + person(140, 52, B, N, .7) + bubble(70, 8, 92, 28, Y) + txt(116, 26, 'Check-in, please.', 10, N), YS),
    'negotiate': svg(person(42, 64, B, N, .75) + person(158, 64, Y, '#8B4513', .75) + bubble(10, 10, 64, 28, B) + txt(42, 28, '50–50?', 13, W)
                     + bubble(126, 10, 64, 28, Y, 'right') + txt(158, 28, '60–40?', 13, N) + emo(100, 104, '🤝', 28)),
    'clarify': svg(person(60, 62, G, N, .85) + bubble(92, 20, 98, 44, B) + txt(141, 38, 'What does', 11.5, W) + txt(141, 54, '“refund” mean?', 11.5, W), YS),
    'confirm': svg(emo(52, 70, '📱', 44) + bubble(84, 22, 106, 48, G) + txt(137, 41, 'So that’s Saturday', 10.5, W) + txt(137, 57, 'at ten?', 10.5, W)
                   + emo(150, 104, '✅', 24)),
    'apologise': svg(person(64, 62, N, N, .85) + bubble(98, 20, 92, 34, B) + txt(144, 41, 'I’m so sorry!', 12, W) + emo(150, 100, '🍝', 26), YS),
    'suggest': svg(badge(22, 30, '9:00 ✗', RED, W, 14, 76) + f'<path d="M104 46h30" stroke="{N}" stroke-width="4"/><path d="M130 38l10 8l-10 8" fill="none" stroke="{N}" stroke-width="4"/>'
                   + badge(22, 74, '10:30 ✓', G, W, 14, 84) + emo(160, 74, '💡', 40) + txt(100, 124, 'How about…?', 13, B)),
    'respond': svg(person(52, 62, Y, '#8B4513', .8) + person(148, 62, B, N, .8) + bubble(10, 8, 82, 28, B) + txt(51, 26, 'I got the job!', 10, W)
                   + bubble(104, 8, 88, 28, Y, 'right') + txt(148, 26, 'Oh, that’s great!', 10, N), YS),
    'resolve': svg(emo(56, 66, '🧩', 46) + f'<path d="M92 66h24" stroke="{N}" stroke-width="4"/><path d="M112 58l10 8l-10 8" fill="none" stroke="{N}" stroke-width="4"/>'
                   + f'<circle cx="152" cy="66" r="24" fill="{G}"/><path d="M140 66l8 8l16 -17" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                   + txt(100, 120, 'problem solved', 13, B)),
}

BILL_ART = svg(f'<rect x="10" y="100" width="180" height="32" rx="10" fill="#FDE2E2"/>' + person(46, 50, Y, '#8B4513', .75, long_hair=True) + person(154, 50, B, N, .75)
               + receipt(78, 26, 44, 60, ('', '', ''), '£ ?') + emo(100, 116, '🍽', 18), YS)
DLG_ART = svg(person(52, 60, G, N, .85, long_hair=True) + desk(96, 86, 92) + person(146, 54, B, N, .75) + emo(122, 76, '📱', 18), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'bill': BILL_ART, 'dlg': DLG_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
