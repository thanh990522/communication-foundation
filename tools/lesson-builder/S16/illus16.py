"""Original flat SVG illustrations for S16 (same palette/helpers as S02–S15)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10', 'S13', 'S14', 'S15'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa


def thermo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-38" width="12" height="44" rx="6" fill="{W}" stroke="{N}" stroke-width="3"/>'
            f'<circle cx="0" cy="12" r="11" fill="{RED}" stroke="{N}" stroke-width="3"/><rect x="-2.5" y="-22" width="5" height="34" fill="{RED}"/></g>')


def bed(x, y):
    return (f'<rect x="{x}" y="{y}" width="110" height="24" rx="6" fill="{B}" stroke="{N}" stroke-width="3"/>'
            f'<rect x="{x - 6}" y="{y - 20}" width="10" height="56" rx="4" fill="{N}"/><rect x="{x + 6}" y="{y - 10}" width="30" height="14" rx="6" fill="{W}"/>')


WORD = {
    'headache': svg(person(80, 58, B, N, .95, False) + emo(80, 30, '⚡', 22) + emo(140, 60, '🤕', 46), YS),
    'throat': svg(person(70, 58, G, N, .95, False) + f'<circle cx="70" cy="66" r="9" fill="{RED}" opacity=".55"/>' + emo(140, 62, '😷', 46)),
    'fever': svg(person(70, 58, Y, '#8B4513', .95, False, True) + thermo(140, 70) + txt(140, 120, '39°C', 15, RED), YS),
    'cough': svg(person(70, 58, B, N, .95, False) + emo(124, 46, '💨', 30) + emo(150, 92, '🤧', 34)),
    'dizzy': svg(person(80, 60, G, N, .95, False) + emo(80, 30, '💫', 30) + emo(146, 60, '😵', 44), YS),
    'exhausted': svg(person(64, 64, Y, '#8B4513', .9, False, True) + emo(130, 40, '🔋', 30) + txt(130, 74, 'LOW', 14, RED) + emo(150, 104, '😩', 28)),
    'painful': svg(emo(70, 70, '🦵', 60) + emo(116, 54, '💥', 30) + emo(150, 92, '😣', 30), YS),
    'symptom': svg(f'<rect x="48" y="16" width="104" height="110" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(100, 38, 'SYMPTOMS', 13, B)
                   + ''.join(f'<rect x="62" y="{50 + k * 22}" width="12" height="12" rx="2" fill="{GREEN if k < 2 else W}" stroke="{N}" stroke-width="2"/>'
                             f'<rect x="82" y="{53 + k * 22}" width="{56 - k * 8}" height="6" rx="3" fill="{GR}"/>' for k in range(3))),
}
PHRASE = {
    'headache': svg(person(56, 58, B, N, .85, False) + bubble(92, 14, 96, 34, Y) + txt(140, 35, 'My head…', 12, N) + emo(140, 96, '🤕', 34)),
    'throat': svg(person(56, 58, G, N, .85, False) + emo(130, 52, '🍵', 34) + emo(150, 100, '😷', 28), YS),
    'fever': svg(person(56, 62, Y, '#8B4513', .85, False, True) + thermo(126, 66, .9) + emo(160, 40, '🥵', 28)),
    'cough': svg(person(56, 58, B, N, .85, False) + emo(110, 46, '💨', 24) + badge(118, 92, 'day 1 → day 3', N, Y, 11, 74), YS),
    'dizzy': svg(person(60, 60, G, N, .9, False) + f'<path d="M30 30q30 -20 60 0" fill="none" stroke="{B}" stroke-width="3" stroke-dasharray="6 5"/>' + emo(140, 64, '🌀', 44)),
    'exhausted': svg(bed(44, 90) + f'<circle cx="68" cy="82" r="12" fill="{SK}"/>' + emo(120, 44, '💤', 34) + emo(160, 44, '😩', 28), YS),
    'painful': svg(person(60, 58, G, N, .85, False) + emo(124, 70, '⚽', 34) + emo(160, 100, '🩹', 26) + emo(150, 34, '💥', 24)),
    'symptom': svg(person(50, 60, B, N, .8, True) + person(150, 60, W, '#8B4513', .8, True, True) + emo(150, 30, '🩺', 22)
                   + bubble(66, 10, 76, 30, Y) + txt(104, 30, "I've got…", 11, N), YS),
}

# body map: tall picture, hotspots are placed on top by the slide (x %, y %)
BODY_ART = (f'<svg viewBox="0 0 200 300" xmlns="http://www.w3.org/2000/svg" role="img" class="bmsvg">'
            f'<rect width="200" height="300" rx="18" fill="{SKY}"/>'
            f'<rect x="82" y="214" width="16" height="72" rx="8" fill="{N}"/><rect x="102" y="214" width="16" height="72" rx="8" fill="{N}"/>'
            f'<path d="M66 82q-18 40 -16 86" stroke="{SK}" stroke-width="13" fill="none" stroke-linecap="round"/>'
            f'<path d="M134 82q18 40 16 86" stroke="{SK}" stroke-width="13" fill="none" stroke-linecap="round"/>'
            f'<rect x="66" y="70" width="68" height="150" rx="22" fill="{B}" stroke="{N}" stroke-width="3"/>'
            f'<rect x="92" y="54" width="16" height="20" fill="{SK}"/>'
            f'<circle cx="100" cy="34" r="24" fill="{SK}" stroke="{N}" stroke-width="3"/>'
            f'<path d="M76 30q2 -26 24 -24q22 -2 24 24q-6 -12 -24 -12q-18 0 -24 12z" fill="{N}"/>'
            f'<circle cx="92" cy="36" r="2.6" fill="{N}"/><circle cx="108" cy="36" r="2.6" fill="{N}"/>'
            f'<path d="M93 46q7 -4 14 0" fill="none" stroke="#7A3E1D" stroke-width="2.4" stroke-linecap="round"/></svg>')

DOCTOR_ART = svg(person(56, 58, W, '#8B4513', .85, True, True) + emo(56, 92, '🩺', 18) + person(150, 58, B, N, .85, False)
                 + emo(150, 26, '🤕', 22) + bubble(68, 6, 72, 30, G) + txt(104, 26, 'How long?', 11, W), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'body': BODY_ART, 'doctor': DOCTOR_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
