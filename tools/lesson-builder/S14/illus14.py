"""Original flat SVG illustrations for S14 (same palette/helpers as S02–S13)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10', 'S13'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa


def env(x, y, c=Y):
    return (f'<rect x="{x}" y="{y}" width="80" height="54" rx="6" fill="{W}" stroke="{N}" stroke-width="3"/>'
            f'<path d="M{x} {y}l40 30l40 -30" fill="none" stroke="{N}" stroke-width="3"/><circle cx="{x + 40}" cy="{y + 32}" r="8" fill="{c}" stroke="{N}" stroke-width="2"/>')


def cal(x, y, mark=None, cross=None):
    o = f'<rect x="{x}" y="{y}" width="110" height="90" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/><rect x="{x}" y="{y}" width="110" height="22" rx="8" fill="{B}"/>'
    for r in range(3):
        for c in range(4):
            cx, cy = x + 16 + c * 26, y + 38 + r * 20
            o += f'<rect x="{cx - 8}" y="{cy - 6}" width="16" height="12" rx="2" fill="{SKY2}"/>'
            if mark == (r, c): o += f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="{GREEN}" stroke-width="3"/>'
            if cross == (r, c): o += f'<path d="M{cx - 8} {cy - 8}L{cx + 8} {cy + 8}M{cx + 8} {cy - 8}L{cx - 8} {cy + 8}" stroke="{RED}" stroke-width="3"/>'
    return o


def clock(cx, cy, r=26):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{N}" stroke-width="3"/><path d="M{cx} {cy}V{cy - r * .65:.0f}M{cx} {cy}H{cx + r * .5:.0f}" stroke="{N}" stroke-width="3"/>')


WORD = {
    'invitation': svg(env(60, 40, RED) + emo(150, 40, '🎉', 30), YS),
    'available': svg(person(70, 56, G, N, .9) + badge(110, 40, 'FREE ✓', GREEN, W, 14, 80) + emo(150, 100, '🙂', 26)),
    'arrange': svg(cal(45, 26, mark=(1, 2)) + clock(160, 96, 22), YS),
    'cancel': svg(cal(45, 26, cross=(1, 1)) + f'<rect x="132" y="22" width="50" height="22" rx="5" fill="{RED}"/>' + txt(157, 38, 'NO', 12, W)),
    'accept': svg(person(66, 56, Y, '#8B4513', .9, True, True) + bubble(104, 16, 80, 34, GREEN) + txt(144, 38, 'Yes! ✓', 13, W), YS),
    'decline': svg(person(66, 56, B, N, .9) + bubble(98, 16, 94, 34, RED) + txt(145, 38, 'Sorry… ✗', 12, W)),
    'join': svg(person(50, 60, G, N, .75) + person(100, 60, Y, '#8B4513', .75, True, True) + person(150, 60, B, N, .75) + emo(100, 14, '➕', 20), YS),
    'convenient': svg(clock(70, 68, 36) + tick(140, 68) if 'tick' in dir() else clock(70, 68, 36) + emo(146, 68, '👍', 40)),
}
WORD['convenient'] = svg(clock(70, 68, 36) + emo(146, 68, '👍', 40))

PHRASE = {
    'invitation': svg(person(50, 56, B, N, .85) + f'<path d="M86 60h30" stroke="{N}" stroke-width="3" stroke-dasharray="4 4"/>' + env(110, 40, RED)),
    'available': svg(f'<rect x="30" y="20" width="140" height="94" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(100, 44, 'FRIDAY', 14, B)
                     + f'<rect x="46" y="56" width="108" height="24" rx="6" fill="{GREEN2 if False else SKY2}"/>' + txt(100, 73, '7 pm · free ✓', 12, G) + txt(100, 102, 'Are you available?', 11, N), YS),
    'arrange': svg(person(46, 58, Y, '#8B4513', .75, True, True) + person(154, 58, G, N, .75) + cal(72, 30, mark=(2, 1))),
    'cancel': svg(f'<ellipse cx="60" cy="56" rx="38" ry="20" fill="#94A3B8" stroke="{N}" stroke-width="3"/>' + ''.join(f'<path d="M{x} 84l-5 14" stroke="{B}" stroke-width="4" stroke-linecap="round"/>' for x in (40, 58, 76)) + emo(140, 66, '🧺', 40) + f'<path d="M116 42L166 92" stroke="{RED}" stroke-width="5"/>', YS),
    'accept': svg(env(30, 44, GREEN) + emo(140, 70, '✅', 44)),
    'decline': svg(person(60, 56, G, N, .85) + bubble(96, 12, 98, 46, B) + txt(145, 31, "I'd love to,", 10.5, W) + txt(145, 47, 'but… 🙏', 11, W), YS),
    'join': svg(person(40, 60, B, N, .7) + person(82, 60, G, N, .7) + person(124, 60, Y, '#8B4513', .7, True, True) + f'<path d="M150 64h24" stroke="{N}" stroke-width="3"/><path d="M168 56l8 8l-8 8" fill="none" stroke="{N}" stroke-width="3"/>' + emo(176, 34, '🙋', 22)),
    'convenient': svg(cal(30, 26, mark=(0, 3)) + clock(160, 70, 26) + badge(126, 112, '10:00 ✓', GREEN, W, 11, 60), YS),
}

SOCIAL_ART = svg(person(56, 56, B, N, .85) + person(146, 56, G, N, .85) + bubble(70, 8, 70, 30, Y) + txt(105, 28, 'Tag along?', 10.5, N) + emo(100, 108, '📚', 26), YS)
ART = {'LISTEN': LISTEN_ART, 'TALK': TALK_ART}

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'social': SOCIAL_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
