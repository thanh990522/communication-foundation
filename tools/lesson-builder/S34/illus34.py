"""Original flat SVG illustrations for S34 (same palette/helpers as S02–S18)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in ('S02', 'S03', 'S06', 'S07', 'S13'): sys.path.insert(0, os.path.join(D, '..', _p))
from illus import svg, star, tick, badge, N, B, B2, SKY, SKY2, Y, Y2, YS, W, G, GR, SK  # noqa
from illus03 import person, head, emo, RED, GREEN, GREEN2  # noqa
from illus06 import txt  # noqa
from illus07 import bubble  # noqa


def stand(x, y):
    """microphone on a stand"""
    return (f'<path d="M{x} {y}v42" stroke="{N}" stroke-width="3"/><path d="M{x - 12} {y + 44}h24" stroke="{N}" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="{x - 5}" y="{y - 14}" width="10" height="16" rx="5" fill="{N}"/>')


def crowd(x, y, n=3, rows=2, gap=24, cols=(B, Y, G)):
    out = ''
    for r in range(rows):
        for k in range(n):
            out += head(x + k * gap + (r % 2) * gap / 2, y + r * 22, cols[(k + r) % 3], 7)
    return out


WORD = {
    'intro': svg(person(64, 60, B, N, .95) + stand(104, 64) + bubble(112, 16, 76, 30, B) + txt(150, 36, 'Hello!', 13, W), YS),
    'highlight': svg(f'<rect x="30" y="30" width="140" height="10" rx="5" fill="{GR}"/><rect x="24" y="52" width="152" height="22" rx="5" fill="{Y}"/>'
                     f'<rect x="30" y="58" width="140" height="10" rx="5" fill="{N}"/><rect x="30" y="88" width="104" height="10" rx="5" fill="{GR}"/>'
                     + emo(160, 104, '🖍️', 30)),
    'turning': svg(f'<path d="M24 112H96Q128 112 128 80V40" fill="none" stroke="{N}" stroke-width="12" stroke-linecap="round"/>'
                   f'<path d="M24 112H96Q128 112 128 80V40" fill="none" stroke="{W}" stroke-width="2" stroke-dasharray="6 6"/>'
                   f'<path d="M116 44l12 -18l12 18z" fill="{RED}"/>' + emo(158, 88, '⭐', 30), YS),
    'lesson': svg(emo(70, 76, '📖', 52) + emo(140, 54, '💡', 46) + txt(140, 112, 'learn', 14, B)),
    'achievement': svg(emo(100, 66, '🏆', 64) + star(40, 40, 7) + star(160, 38, 7) + star(150, 104, 5), YS),
    'conclusion': svg(''.join(f'<circle cx="{30 + k * 22}" cy="70" r="5" fill="{GR}"/>' for k in range(5)) + emo(156, 64, '🏁', 40)
                      + txt(100, 112, 'To sum up…', 15, B)),
    'audience': svg(person(100, 34, Y, N, .62) + crowd(52, 86, 4, 2, 28), YS),
    'message': svg(bubble(30, 22, 140, 62, Y) + txt(100, 50, 'Never', 16, N) + txt(100, 70, 'give up!', 16, N) + emo(160, 108, '❤️', 24)),
}

PHRASE = {
    'intro': svg(person(52, 60, G, N, .85) + bubble(80, 12, 112, 36, B) + txt(136, 28, "I'd like to tell", 10.5, W) + txt(136, 41, 'you about…', 10.5, W)
                 + crowd(110, 92, 3, 1, 26), YS),
    'highlight': svg(f'<path d="M20 80H180" stroke="{N}" stroke-width="4"/>' + ''.join(f'<circle cx="{x}" cy="80" r="7" fill="{GR}"/>' for x in (40, 160))
                     + f'<circle cx="100" cy="80" r="20" fill="{Y}" stroke="{N}" stroke-width="3"/>' + emo(100, 80, '⭐', 22)
                     + txt(100, 122, 'the big event', 13, B)),
    'turning': svg(person(70, 64, B, N, .85) + f'<path d="M138 30v84" stroke="#8B5A2B" stroke-width="5"/>'
                   f'<path d="M140 34h40l8 9l-8 9h-40z" fill="{G}"/><path d="M136 62h-36l-8 9l8 9h36z" fill="{Y}"/>' + txt(162, 47, 'NEW', 11, W) + txt(116, 75, 'OLD', 11, N)),
    'lesson': svg(person(80, 66, B, N, .9) + emo(80, 22, '💡', 30) + bubble(118, 40, 72, 30, Y) + txt(154, 59, 'Aha!', 14, N), YS),
    'achievement': svg(person(76, 62, G, N, .9) + emo(118, 66, '🏆', 40) + badge(120, 104, 'proud!', N, Y, 13, 64) + star(160, 30, 6)),
    'conclusion': svg(person(52, 62, B, N, .85) + stand(90, 66) + bubble(98, 18, 92, 32, G) + txt(144, 38, 'To sum up…', 12, W) + emo(150, 100, '🏁', 30), YS),
    'audience': svg(person(46, 60, Y, N, .8) + txt(46, 18, '?', 22, RED) + crowd(104, 76, 3, 2, 28) + emo(170, 50, '✋', 22) + emo(118, 50, '✋', 22)),
    'message': svg(person(50, 62, B, N, .85) + emo(92, 60, '📣', 34) + bubble(112, 22, 80, 46, Y) + txt(152, 41, 'Never', 13, N) + txt(152, 58, 'give up!', 13, N), YS),
}

STORY_ART = svg(person(60, 60, G, N, .9) + stand(100, 66) + bubble(106, 14, 86, 40, Y) + txt(149, 30, 'Good morning,', 11, N) + txt(149, 44, 'everyone…', 11, N), YS)

if __name__ == '__main__':
    h = '<body style="margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px">'
    for d in (WORD, PHRASE, {'story': STORY_ART}):
        for k, v in d.items(): h += f'<div><b style="font:700 13px sans-serif">{k}</b>{v}</div>'
    open(os.path.join(D, 'illus_preview.html'), 'w').write(h + '</body>')
