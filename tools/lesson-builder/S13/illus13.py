"""Original flat SVG illustrations for S13 (same palette/helpers as S02–S11)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S08', 'S09', 'S10'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK, LISTEN_ART, TALK_ART  # noqa
from illus03 import person, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa


def target(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{N}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r * .66:.0f}" fill="{RED}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .33:.0f}" fill="{W}"/><circle cx="{cx}" cy="{cy}" r="{r * .12:.0f}" fill="{RED}"/>')


def jar(x, y, fill=.6):
    h = 60
    return (f'<rect x="{x}" y="{y}" width="50" height="{h}" rx="10" fill="{W}" stroke="{N}" stroke-width="3"/>'
            f'<rect x="{x + 4}" y="{y + h * (1 - fill):.0f}" width="42" height="{h * fill - 4:.0f}" rx="6" fill="{Y}"/>'
            f'<rect x="{x - 3}" y="{y - 8}" width="56" height="10" rx="4" fill="{GR}"/>')


def city(x, y, s=1):
    bs = [(0, 34, B), (18, 52, '#60A5FA'), (40, 26, N), (56, 44, B)]
    out = ''
    for dx, h, c in bs:
        out += f'<rect x="{x + dx * s}" y="{y - h * s}" width="{16 * s}" height="{h * s}" fill="{c}" stroke="{N}" stroke-width="1.5"/>'
        out += ''.join(f'<rect x="{x + (dx + 4) * s}" y="{y - h * s + (6 + r * 9) * s}" width="{3 * s}" height="{4 * s}" fill="{Y}"/><rect x="{x + (dx + 10) * s}" y="{y - h * s + (6 + r * 9) * s}" width="{3 * s}" height="{4 * s}" fill="{Y}"/>' for r in range(int(h / 9) - 1))
    return out


def steps(x, y, n=4, c=B):
    return ''.join(f'<rect x="{x + k * 26}" y="{y - k * 18}" width="26" height="{18 + k * 18}" fill="{c if k < n - 1 else G}" stroke="{N}" stroke-width="2"/>' for k in range(n))


WORD = {
    'intention': svg(person(70, 54, B, N, 1) + f'<path d="M104 44h52" stroke="{N}" stroke-width="3" stroke-dasharray="5 5"/><path d="M150 36l10 8l-10 8" fill="none" stroke="{N}" stroke-width="3"/>' + emo(170, 44, '🏁', 28), YS),
    'goal': svg(target(100, 66, 44) + f'<path d="M150 18L104 62" stroke="{N}" stroke-width="4"/><path d="M150 18l-4 14l14 -4z" fill="{RED}"/>'),
    'course': svg(f'<rect x="30" y="24" width="140" height="80" rx="8" fill="{G}" stroke="{N}" stroke-width="3"/>' + txt(100, 58, 'English', 15, W) + txt(100, 80, 'Course 101', 12, W)
                  + emo(58, 118, '🎓', 26) + emo(142, 118, '📚', 26), YS),
    'save up': svg(jar(76, 40, .7) + emo(70, 30, '🪙', 22) + emo(140, 52, '💰', 34)),
    'improve': svg(f'<path d="M30 112h150M30 112V22" stroke="{N}" stroke-width="3"/>' + ''.join(f'<rect x="{44 + k * 32}" y="{100 - k * 22}" width="22" height="{12 + k * 22}" rx="3" fill="{B if k < 3 else G}"/>' for k in range(4))
                   + f'<path d="M46 92L150 30" stroke="{RED}" stroke-width="3"/><path d="M150 30l-12 2l6 10z" fill="{RED}"/>', YS),
    'apply': svg(f'<rect x="54" y="16" width="80" height="104" rx="6" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(94, 36, 'CV', 15, B)
                 + ''.join(f'<rect x="66" y="{48 + k * 14}" width="56" height="6" rx="3" fill="{SKY2}"/>' for k in range(4)) + emo(150, 104, '✉️', 32)),
    'move': svg(emo(52, 74, '🏠', 44) + f'<path d="M80 74h44" stroke="{N}" stroke-width="3" stroke-dasharray="5 5"/><path d="M118 66l10 8l-10 8" fill="none" stroke="{N}" stroke-width="3"/>' + city(118, 100, 1), YS),
    'volunteer': svg(emo(100, 66, '🤝', 64) + emo(42, 40, '❤️', 24) + emo(160, 100, '🌱', 26)),
}

PHRASE = {
    'intention': svg(person(54, 54, Y, '#8B4513', .85, True, True) + bubble(90, 12, 104, 44, B) + txt(142, 30, 'I have a clear', 10.5, W) + txt(142, 45, 'intention!', 11, W) + emo(150, 100, '🎯', 30), YS),
    'goal': svg(f'<rect x="24" y="26" width="152" height="88" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>' + txt(100, 46, 'MY GOAL', 13, RED)
                + txt(100, 72, '10 new words', 13, N) + txt(100, 92, 'every week ✓', 12, G)),
    'course': svg(person(50, 56, G, N, .85) + emo(130, 70, '💻', 46) + badge(92, 112, 'online course', B, W, 11, 90), YS),
    'save up': svg(jar(36, 46, .4) + jar(112, 40, .9) + f'<path d="M92 76h14" stroke="{N}" stroke-width="3"/><path d="M102 70l6 6l-6 6" fill="none" stroke="{N}" stroke-width="3"/>' + emo(136, 22, '💻', 24)),
    'improve': svg(person(60, 56, B, N, .85) + steps(88, 112, 4) + emo(178, 40, '⭐', 22), YS),
    'apply': svg(person(56, 56, Y, N, .85) + emo(128, 80, '💼', 40) + bubble(94, 10, 100, 34, G) + txt(144, 31, "Here's my CV!", 10.5, W)),
    'move': svg(f'<path d="M16 112h168" stroke="{N}" stroke-width="3"/>' + emo(60, 86, '🚚', 50) + city(118, 104, 1), YS),
    'volunteer': svg(person(56, 58, G, N, .85) + person(140, 58, Y, '#8B4513', .85, True, True) + emo(98, 108, '🧺', 30) + badge(62, 10, 'VOLUNTEER', RED, W, 11, 76)),
}

PLAN_ART = svg(f'<rect x="20" y="20" width="160" height="96" rx="8" fill="{W}" stroke="{N}" stroke-width="3"/>' + ''.join(
    f'<circle cx="{40 + k * 40}" cy="70" r="9" fill="{[B, B, G, Y][k]}" stroke="{N}" stroke-width="2"/>' for k in range(4))
    + f'<path d="M40 70H160" stroke="{N}" stroke-width="2" stroke-dasharray="4 4"/>' + txt(100, 44, '12-month plan', 13, N) + emo(160, 100, '🏁', 22), YS)
LANG_ART = svg(person(56, 56, B, N, .9) + person(146, 56, Y, '#8B4513', .9, True, True) + bubble(70, 10, 64, 30, G) + txt(102, 30, 'Hello!', 12, W) + emo(100, 108, '📖', 26), YS)

ART = {'LISTEN': LISTEN_ART, 'TALK': TALK_ART}

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'plan': PLAN_ART, 'lang': LANG_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
