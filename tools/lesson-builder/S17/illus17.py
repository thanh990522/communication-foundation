"""Original flat SVG illustrations for S17 (same palette/helpers as S02–S16)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10', 'S13', 'S14', 'S15', 'S16'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa
from illus16 import bed, thermo  # noqa


def paper(x, y, w=70, h=86, title='Rx'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(x + 16, y + 22, title, 15, B)
            + ''.join(f'<rect x="{x + 12}" y="{y + 34 + k * 14}" width="{w - 24 - k * 6}" height="5" rx="2.5" fill="{GR}"/>' for k in range(3)))


def cal(x, y, d='12'):
    return (f'<rect x="{x}" y="{y}" width="58" height="56" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/><rect x="{x}" y="{y}" width="58" height="16" rx="6" fill="{RED}"/>'
            + txt(x + 29, y + 46, d, 22, N))


WORD = {
    'rest': svg(bed(44, 86) + f'<circle cx="68" cy="78" r="12" fill="{SK}"/>' + emo(130, 44, '😴', 40), YS),
    'avoid': svg(emo(70, 70, '🏋', 52) + f'<circle cx="70" cy="70" r="36" fill="none" stroke="{RED}" stroke-width="6"/><path d="M45 45l50 50" stroke="{RED}" stroke-width="6"/>' + emo(150, 70, '🙅', 40)),
    'treatment': svg(person(60, 58, W, '#8B4513', .85, True, True) + emo(60, 92, '🩺', 18) + emo(130, 56, '💉', 32) + emo(160, 96, '🏥', 30), YS),
    'prescription': svg(paper(40, 24) + emo(150, 56, '💊', 40) + emo(140, 104, '📋', 26)),
    'necessary': svg(f'<circle cx="80" cy="70" r="38" fill="{GREEN}"/>' + tick(80, 70, 2.2) + txt(150, 76, 'MUST', 18, N), YS),
    'habit': svg(cal(30, 30, '7') + emo(120, 48, '🥗', 32) + emo(160, 48, '🚶', 32) + emo(140, 100, '🔁', 30)),
    'appointment': svg(cal(34, 40, '12') + emo(130, 58, '📞', 36) + txt(130, 110, '10:30', 16, B), YS),
    'recover': svg(person(70, 60, G, N, .95, True) + emo(140, 50, '💪', 40) + txt(140, 104, '100%', 16, GREEN)),
}
PHRASE = {
    'rest': svg(emo(60, 66, '🛌', 54) + emo(130, 44, '🌙', 30) + badge(130, 100, '8 hours', N, Y, 13, 70)),
    'avoid': svg(person(56, 60, B, N, .85, True) + emo(124, 48, '🏋', 28) + f'<path d="M106 30l36 36M142 30l-36 36" stroke="{RED}" stroke-width="5"/>' + emo(160, 100, '🚶', 26), YS),
    'treatment': svg(bed(40, 92) + f'<circle cx="64" cy="84" r="12" fill="{SK}"/>' + person(150, 58, W, '#8B4513', .8, True, True) + emo(150, 90, '🩺', 16)),
    'prescription': svg(paper(30, 26, 62, 80) + emo(124, 46, '💊', 26) + txt(140, 90, '2 × a day', 13, N) + tick(164, 112, .9, GREEN), YS),
    'necessary': svg(emo(60, 66, '🩻', 50) + txt(140, 58, 'X-ray?', 16, N) + badge(140, 92, 'not necessary', RED, W, 12, 92)),
    'habit': svg(person(56, 60, G, N, .85, True) + emo(120, 52, '🚶', 30) + emo(156, 52, '🏢', 28) + badge(138, 100, 'every day', N, Y, 12, 76), YS),
    'appointment': svg(person(56, 60, B, N, .85, True) + emo(84, 54, '📱', 22) + bubble(104, 18, 84, 34, G) + txt(146, 39, 'Friday 9:00', 11, W) + emo(146, 100, '🏥', 30)),
    'recover': svg(emo(52, 70, '🤒', 36) + txt(92, 76, '→', 24, N) + emo(140, 70, '😄', 44), YS),
}

ADVICE_ART = svg(person(56, 60, B, N, .85, False) + emo(56, 26, '🤧', 20) + person(150, 60, G, '#8B4513', .85, True, True)
                 + bubble(84, 8, 96, 30, Y) + txt(132, 28, 'You should…', 11, N), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'advice': ADVICE_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
