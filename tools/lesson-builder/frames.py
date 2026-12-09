"""Speaking frames: the sentence pattern students copy when they speak — only the {slots} change.

frame(lines, title='', roles=None) → HTML card.
  lines  [(who, text)]  who = role key ('A', 'C', …) or '' ; text marks the part to change as {words}
  roles  {key: label}   shown as a coloured badge before each line
"""
import html, re

e = html.escape
SLOT = re.compile(r'\{([^}]*)\}')

CSS = """
.fr{background:#FFFDF4;border:2px solid var(--yellow);border-radius:14px;padding:8px 12px;display:flex;flex-direction:column;gap:4px;min-height:0}
.fr-h{font-size:14px;font-weight:900;color:var(--navy);letter-spacing:.3px;display:flex;gap:6px;align-items:center}
.fr-h small{font-weight:700;color:var(--muted);font-size:12.5px}
.fr-l{display:flex;gap:7px;align-items:baseline;font-size:15px;line-height:1.35;color:var(--navy);font-weight:600}
.fr label.fr-l{border:none;padding:0;margin:0;background:none;box-shadow:none;min-height:0;border-radius:0;width:auto}.fr-l.chk{cursor:pointer}.fr-l.chk input{width:15px;height:15px;margin:0;align-self:center;accent-color:var(--green);flex:none}
.fr-w{flex:none;min-width:22px;height:20px;border-radius:6px;font-size:11.5px;font-weight:900;display:inline-flex;align-items:center;justify-content:center;padding:0 5px;background:var(--navy);color:var(--yellow)}
.fr-w.r1{background:var(--yellow);color:var(--navy)}.fr-w.r2{background:#0F766E;color:#fff}
.fr-s{color:var(--blue);font-weight:800;border-bottom:2px dashed var(--blue);padding:0 2px;background:var(--sky)}
"""


def slots(t):
    out, k = '', 0
    for m in SLOT.finditer(t):
        out += e(t[k:m.start()]) + f'<span class="fr-s">{e(m.group(1))}</span>'
        k = m.end()
    return out + e(t[k:])


def frame(lines, title='', roles=None, sub='', ticks=False, cls='', style=''):
    roles = roles or {}
    keys = list(roles)
    rows = ''
    for who, t in lines:
        badge = f'<span class="fr-w r{keys.index(who) % 3}">{e(roles.get(who, who))}</span>' if who else ''
        if ticks:
            rows += f'<label class="fr-l chk"><input type="checkbox">{badge}<span>{slots(t)}</span></label>'
        else:
            rows += f'<div class="fr-l">{badge}<span>{slots(t)}</span></div>'
    h = f'<div class="fr-h">{title}{f" <small>{sub}</small>" if sub else ""}</div>' if title else ''
    return f'<div class="fr {cls}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}>{h}{rows}</div>'
