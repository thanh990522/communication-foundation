"""Original flat SVG illustrations for S15 (same palette/helpers as S02–S14)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10', 'S13', 'S14'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa


def cloud(cx, cy, s=1, c='#94A3B8'):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{38 * s}" ry="{20 * s}" fill="{c}" stroke="{N}" stroke-width="3"/>'
            f'<circle cx="{cx - 12 * s}" cy="{cy - 14 * s}" r="{16 * s}" fill="{c}" stroke="{N}" stroke-width="3"/><circle cx="{cx + 12 * s}" cy="{cy - 16 * s}" r="{18 * s}" fill="{c}"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{36 * s}" ry="{18 * s}" fill="{c}"/>')


def rain(cx, cy):
    return ''.join(f'<path d="M{cx + d} {cy}l-5 14" stroke="{B}" stroke-width="4" stroke-linecap="round"/>' for d in (-20, 0, 20))


def ball(cx, cy, r=38):
    return (f'<rect x="{cx - 30}" y="{cy + r - 8}" width="60" height="16" rx="5" fill="#8B5CF6" stroke="{N}" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#C4B5FD" stroke="{N}" stroke-width="3"/><circle cx="{cx - 12}" cy="{cy - 12}" r="9" fill="{W}" opacity=".7"/>')


WORD = {
    'probably': svg(cloud(80, 66) + rain(80, 92) + badge(128, 40, '80%', B, W, 16, 56), YS),
    'perhaps': svg(person(70, 56, G, N, .9) + emo(120, 30, '🤔', 30) + badge(122, 92, '50%?', Y, N, 16, 60)),
    'decision': svg(person(100, 60, B, N, .85) + emo(40, 30, '✅', 26) + emo(160, 30, '❓', 26), YS),
    'option': svg(f'<rect x="20" y="36" width="70" height="64" rx="10" fill="{W}" stroke="{N}" stroke-width="3"/><rect x="110" y="36" width="70" height="64" rx="10" fill="{W}" stroke="{N}" stroke-width="3"/>'
                  + txt(55, 30, 'A', 15, B) + txt(145, 30, 'B', 15, B) + emo(55, 70, '🚌', 34) + emo(145, 70, '🚕', 34)),
    'promise': svg(emo(100, 66, '🤞', 70) + emo(160, 34, '❤️', 22), YS),
    'expect': svg(person(66, 56, Y, '#8B4513', .9, True, True) + f'<rect x="112" y="28" width="66" height="78" rx="6" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(145, 60, 'A+', 22, GREEN) + emo(145, 90, '⭐', 18)),
    'worry': svg(person(70, 56, B, N, .9) + emo(124, 34, '😟', 32) + emo(150, 90, '💭', 26), YS),
    'solution': svg(emo(70, 66, '🧩', 54) + emo(140, 66, '💡', 54)),
}
PHRASE = {
    'probably': svg(person(50, 58, G, N, .8) + cloud(130, 50, .9) + rain(130, 74) + emo(64, 112, '☂️', 22)),
    'perhaps': svg(person(60, 56, Y, '#8B4513', .85, True, True) + bubble(96, 14, 98, 46, B) + txt(145, 33, "Perhaps", 11.5, W) + txt(145, 49, 'next time!', 11.5, W), YS),
    'decision': svg(person(56, 58, B, N, .85) + f'<rect x="104" y="40" width="74" height="40" rx="8" fill="{GREEN}" stroke="{N}" stroke-width="3"/>' + txt(141, 66, 'YES!', 15, W) + emo(140, 104, '✍️', 24)),
    'option': svg(badge(40, 18, 'a good option ✓', GREEN, W, 12, 120) + emo(100, 82, '🚌', 54), YS),
    'promise': svg(person(56, 58, G, N, .8) + person(144, 58, Y, '#8B4513', .8, True, True) + emo(100, 54, '🤝', 36) + emo(100, 108, '✅', 20)),
    'expect': svg(f'<rect x="40" y="22" width="120" height="92" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>' + ''.join(f'<rect x="{58 + k * 22}" y="{96 - k * 16}" width="14" height="{k * 16 + 8}" fill="{B if k < 3 else GREEN}"/>' for k in range(4)) + emo(146, 34, '🎯', 22), YS),
    'worry': svg(person(56, 58, B, N, .85) + bubble(92, 14, 96, 34, Y) + txt(140, 35, 'The test…', 11.5, N) + emo(140, 96, '📝', 32)),
    'solution': svg(person(56, 58, Y, '#8B4513', .8, True, True) + person(144, 58, G, N, .8) + emo(100, 30, '💡', 30) + emo(100, 104, '🧩', 24), YS),
}
CRYSTAL_ART = svg(ball(100, 58) + emo(100, 58, '✨', 26), YS)
HOST_ART = svg(person(56, 58, Y, '#8B4513', .85, True, True) + person(150, 58, B, N, .85) + emo(102, 108, '🍐', 24) + bubble(70, 6, 70, 30, G) + txt(105, 26, 'Tea?', 12, W), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'crystal': CRYSTAL_ART, 'host': HOST_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
