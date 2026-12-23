"""Original flat SVG illustrations for S18 (same palette/helpers as S02–S17)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10', 'S13', 'S14', 'S15', 'S16', 'S17'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa
from illus17 import paper, cal  # noqa


def box(x, y, label='Rx'):
    return (f'<path d="M{x} {y + 14}l18 -14h70l-18 14z" fill="{B2}" stroke="{N}" stroke-width="3"/>'
            f'<rect x="{x}" y="{y + 14}" width="70" height="56" fill="{W}" stroke="{N}" stroke-width="3"/><path d="M{x + 70} {y + 14}l18 -14v56l-18 14z" fill="{B}" stroke="{N}" stroke-width="3"/>'
            + txt(x + 35, y + 48, label, 14, B))


def pill(x, y, c=RED, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r})"><rect x="-16" y="-7" width="32" height="14" rx="7" fill="{W}" stroke="{N}" stroke-width="2.5"/>'
            f'<path d="M0 -7h9a7 7 0 0 1 0 14h-9z" fill="{c}" stroke="{N}" stroke-width="2.5"/></g>')


WORD = {
    'dose': svg(emo(60, 70, '🥄', 44) + txt(120, 64, '5 ml', 20, B) + badge(128, 96, 'correct dose', N, Y, 12, 92), YS),
    'tablet': svg(pill(60, 60) + pill(100, 82, B, 30) + pill(140, 58, GREEN, -20) + emo(150, 104, '💧', 22)),
    'twice': svg(emo(62, 56, '☀️', 34) + emo(138, 56, '🌙', 34) + txt(100, 110, '2 × a day', 18, N) + txt(100, 62, '+', 22, N), YS),
    'side': svg(pill(56, 70, RED, -10) + txt(96, 76, '→', 24, N) + emo(146, 66, '😴', 40) + txt(146, 112, 'sleepy', 13, B)),
    'prescription': svg(paper(36, 24) + emo(146, 56, '✍️', 34) + emo(150, 102, '🩺', 26), YS),
    'pharmacist': svg(person(70, 60, W, N, .95, True) + emo(70, 96, '💊', 16) + f'<rect x="118" y="30" width="62" height="80" rx="6" fill="{B2}"/>'
                      + ''.join(pill(136 + (k % 2) * 26, 46 + (k // 2) * 24, [RED, B, GREEN][k % 3]) for k in range(6))),
    'appointment': svg(cal(34, 40, '15') + emo(134, 56, '🕘', 36) + txt(134, 106, '9:30', 16, B), YS),
    'emergency': svg(emo(70, 70, '🚑', 64) + txt(150, 76, '115', 28, RED)),
}
PHRASE = {
    'dose': svg(person(56, 60, B, N, .85, True) + emo(116, 56, '🥄', 30) + txt(154, 60, '10 ml', 14, B) + tick(150, 100, 1, GREEN)),
    'tablet': svg(person(60, 60, G, N, .9, True) + pill(118, 64, RED, 20) + emo(156, 70, '🥛', 30), YS),
    'twice': svg(f'<circle cx="100" cy="70" r="46" fill="{W}" stroke="{N}" stroke-width="3"/>' + emo(100, 40, '☀️', 22) + emo(100, 100, '🌙', 22)
                 + pill(60, 70, RED) + pill(140, 70, RED)),
    'side': svg(person(60, 60, Y, '#8B4513', .85, False, True) + emo(60, 26, '💤', 22) + pill(124, 60, B, 15) + badge(140, 100, 'possible', N, Y, 12, 66), YS),
    'prescription': svg(paper(30, 30, 58, 76) + txt(110, 74, '→', 24, N) + box(126, 36)),
    'pharmacist': svg(person(56, 60, B, N, .85, True) + bubble(84, 10, 70, 30, Y) + txt(119, 30, 'How much?', 11, N) + person(160, 64, W, N, .8, True) + emo(160, 96, '💊', 14), YS),
    'appointment': svg(person(56, 60, G, N, .85, True) + emo(84, 54, '📞', 22) + bubble(102, 16, 88, 32, B) + txt(146, 37, 'Friday 2:15', 11, W) + emo(146, 100, '🏥', 30)),
    'emergency': svg(person(54, 62, B, N, .85, True) + emo(84, 54, '📱', 20) + txt(130, 50, '115', 26, RED) + emo(140, 100, '🚑', 34), YS),
}

PHARMACY_ART = svg(person(56, 60, W, N, .85, True) + emo(56, 92, '💊', 16) + person(150, 60, G, '#8B4513', .85, True, True)
                   + bubble(76, 6, 108, 30, Y) + txt(130, 26, 'How often…?', 11, N), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'pharmacy': PHARMACY_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
