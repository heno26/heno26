#!/usr/bin/env python3
"""Generate every SVG used by README.md (stdlib only).

    python tools/generate_assets.py        # writes ./assets/*.svg

Design tokens live in PAL / TILE / ICON below, so the whole profile can be
re-themed in one place. Adaptive assets (hero, metrics, pipeline) are written
as -light/-dark pairs; tiles and icons are self-contained and theme-neutral.
"""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'assets')
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

PAL = {
    'light': dict(bg1='#F7FAFC', bg2='#E8F0F4', border='#CBD8E1', ink='#0D1B2A', mute='#44586B',
                  teal='#0B6E80', tealsoft='#D6ECF0', amber='#A8460A', ambersoft='#FBE8D2', card='#FFFFFF'),
    'dark':  dict(bg1='#0B1220', bg2='#111E2E', border='#243447', ink='#E8EEF4', mute='#9DB0C3',
                  teal='#4FD1C5', tealsoft='#12353B', amber='#F6AD55', ambersoft='#3A2A17', card='#0F1A29'),
}

def write(name, text):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(text)

# ------------------------------------------------------------------ hero
def hero(c):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 360" role="img" aria-labelledby="t d">
  <title id="t">Mohammed El-Henawi: cybersecurity and software development</title>
  <desc id="d">Profile banner. Aspiring SOC and Incident Response Analyst. A three-step motif reads signal, evidence, decision: AI assists, humans decide.</desc>
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="998" height="358" rx="20" fill="url(#g)" stroke="{c['border']}" stroke-width="2"/>
  <rect x="56" y="52" width="44" height="5" rx="2.5" fill="{c['teal']}"/>
  <text x="56" y="94" font-family="{MONO}" font-size="16" letter-spacing="3" font-weight="700" fill="{c['teal']}">CYBERSECURITY  ·  SOFTWARE DEVELOPMENT</text>
  <text x="56" y="168" font-family="{SANS}" font-size="68" font-weight="700" letter-spacing="-1.5" fill="{c['ink']}">Mohammed El-Henawi</text>
  <text x="56" y="214" font-family="{SANS}" font-size="27" font-weight="500" fill="{c['mute']}">Aspiring SOC &amp; Incident Response Analyst</text>

  <line x1="150" y1="278" x2="500" y2="278" stroke="{c['teal']}" stroke-width="3" stroke-linecap="round"/>
  <line x1="500" y1="278" x2="850" y2="278" stroke="{c['amber']}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="150" cy="278" r="26" fill="{c['card']}" stroke="{c['teal']}" stroke-width="3"/>
  <circle cx="150" cy="278" r="8" fill="{c['teal']}"/>
  <rect x="472" y="250" width="56" height="56" rx="11" transform="rotate(45 500 278)" fill="{c['tealsoft']}" stroke="{c['teal']}" stroke-width="3"/>
  <path d="M 487 279 L 496 288 L 514 267" fill="none" stroke="{c['teal']}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="850" cy="278" r="30" fill="{c['ambersoft']}" stroke="{c['amber']}" stroke-width="3"/>
  <circle cx="850" cy="270" r="8" fill="{c['amber']}"/>
  <path d="M 835 292 C 835 280, 865 280, 865 292" fill="{c['amber']}"/>
  <g font-family="{SANS}" text-anchor="middle">
    <text x="150" y="332" font-size="19" font-weight="700" fill="{c['ink']}">Signal</text>
    <text x="500" y="332" font-size="19" font-weight="700" fill="{c['ink']}">Evidence</text>
    <text x="850" y="332" font-size="19" font-weight="700" fill="{c['ink']}">Decision</text>
  </g>
  <text x="944" y="94" text-anchor="end" font-family="{SANS}" font-size="20" font-weight="700" fill="{c['amber']}">AI assists. Humans decide.</text>
</svg>
'''

# --------------------------------------------------------------- metrics
def metrics(c):
    tiles = [  # (width, big number, label line 1, label line 2)
        (120, '4',     'integrated',  'weeks'),
        (150, '3',     'local LLMs',  'benchmarked'),
        (150, '19',    'correlated',  'cases'),
        (172, '26/26', 'integration tests', '20/20 API tests'),
    ]
    x, parts = 0, []
    for w, big, l1, l2 in tiles:
        parts.append(f'''  <rect x="{x+1}" y="1" width="{w-2}" height="118" rx="14" fill="{c['card']}" stroke="{c['border']}" stroke-width="2"/>
  <text x="{x+18}" y="54" font-family="{SANS}" font-size="38" font-weight="700" fill="{c['teal']}">{big}</text>
  <text x="{x+18}" y="82" font-family="{SANS}" font-size="15" fill="{c['ink']}" font-weight="600">{l1}</text>
  <text x="{x+18}" y="102" font-family="{SANS}" font-size="15" fill="{c['mute']}">{l2}</text>
''')
        x += w + 16
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 120" role="img" aria-labelledby="t">
  <title id="t">DEPI capstone at a glance: four integrated weeks, three local LLMs benchmarked, 19 correlated cases, 26 of 26 integration tests and 20 of 20 dashboard API tests passed in the final recorded run.</title>
{''.join(parts)}</svg>
'''

# -------------------------------------------------------------- pipeline
def pipeline(c):
    W, H, GAP, RG = 300, 88, 40, 20
    xs = [0, W + GAP]
    steps = [('Replayed datasets', 'public and lab security data'), ('OpenObserve SIEM', 'five SQL detection rules'),
             ('Webhook receivers', 'authenticated, Python'), ('Evidence check', 'SIEM re-queried per alert'),
             ('Local LLM triage', 'Ollama, Mistral 7B'), ('SOAR playbooks', 'dispatcher + orchestrator')]
    s = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 424" role="img" aria-labelledby="t d">
  <title id="t">DEPI capstone pipeline in seven steps</title>
  <desc id="d">1 Replayed datasets feed 2 an OpenObserve SIEM with five SQL detection rules. 3 Authenticated webhook receivers pass alerts to 4 an evidence check that re-queries the SIEM. 5 A local LLM produces triage reports for 6 SOAR playbooks. 7 A human validates every decision in a Flask analyst dashboard; responses are simulated only.</desc>
''']
    def arrow_r(x, y):
        return f'  <line x1="{x}" y1="{y}" x2="{x+GAP-12}" y2="{y}" stroke="{c["teal"]}" stroke-width="2.5"/><path d="M {x+GAP-14} {y-6} L {x+GAP-3} {y} L {x+GAP-14} {y+6} z" fill="{c["teal"]}"/>\n'
    for i, (title, sub) in enumerate(steps):
        r, col = divmod(i, 2)
        x, y = xs[col], r * (H + RG + 4)
        s.append(f'''  <rect x="{x+1}" y="{y+1}" width="{W-2}" height="{H-2}" rx="14" fill="{c['card']}" stroke="{c['teal']}" stroke-width="2"/>
  <circle cx="{x+34}" cy="{y+H/2}" r="16" fill="{c['tealsoft']}" stroke="{c['teal']}" stroke-width="2"/>
  <text x="{x+34}" y="{y+H/2+6}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{c['teal']}">{i+1}</text>
  <text x="{x+62}" y="{y+40}" font-family="{SANS}" font-size="22" font-weight="700" fill="{c['ink']}">{title}</text>
  <text x="{x+62}" y="{y+66}" font-family="{SANS}" font-size="16" fill="{c['mute']}">{sub}</text>
''')
        if col == 0:
            s.append(arrow_r(W + 2, y + H / 2))
        if col == 1:  # elbow to next row's left node (or to the human bar)
            y_mid = y + H + (RG + 4) / 2
            if r < 2:
                x_end = xs[0] + W / 2
                s.append(f'  <path d="M {x+W/2} {y+H+1} L {x+W/2} {y_mid} L {x_end} {y_mid} L {x_end} {y+H+RG+4-7}" fill="none" stroke="{c["teal"]}" stroke-width="2.5" stroke-linejoin="round"/><path d="M {x_end-6} {y+H+RG+4-12} L {x_end} {y+H+RG+4-2} L {x_end+6} {y+H+RG+4-12} z" fill="{c["teal"]}"/>\n')
    by = 3 * (H + RG + 4) - 4 + 8
    xr = xs[1] + W / 2
    s.append(f'''  <path d="M {xr} {2*(H+RG+4)+H+1} L {xr} {by-8}" stroke="{c['amber']}" stroke-width="2.5"/><path d="M {xr-6} {by-12} L {xr} {by-2} L {xr+6} {by-12} z" fill="{c['amber']}"/>
  <rect x="1" y="{by+1}" width="638" height="{H-2-8}" rx="14" fill="{c['ambersoft']}" stroke="{c['amber']}" stroke-width="2"/>
  <circle cx="34" cy="{by+H/2-4}" r="16" fill="{c['card']}" stroke="{c['amber']}" stroke-width="2"/>
  <text x="34" y="{by+H/2+2}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{c['amber']}">7</text>
  <text x="62" y="{by+34}" font-family="{SANS}" font-size="22" font-weight="700" fill="{c['ink']}">Human validation, then Flask analyst dashboard</text>
  <text x="62" y="{by+58}" font-family="{SANS}" font-size="16" fill="{c['mute']}">approve or reject  ·  MITRE ATT&amp;CK mapping  ·  responses are simulated only</text>
</svg>
''')
    return ''.join(s)

for mode, c in PAL.items():
    write(f'hero-{mode}.svg', hero(c))
    write(f'metrics-{mode}.svg', metrics(c))
    write(f'pipeline-{mode}.svg', pipeline(c))

# ------------------------------------------------- project tiles (neutral)
T = dict(bg='#0F1B2A', edge='#27405A', soft='#17304A', dim='#5F7B96', teal='#4FD1C5', amber='#F6AD55')

def tile(name, label, body):
    write(f'tile-{name}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" role="img" aria-label="{label}">
  <rect x="1.5" y="1.5" width="157" height="157" rx="22" fill="{T['bg']}" stroke="{T['edge']}" stroke-width="3"/>
{body}</svg>
''')

# CyberWatch: dashboard motif, line trend with one flagged point
tile('cyberwatch', 'Abstract dashboard motif: summary cards, a trend line with one flagged point, severity bars', f'''  <rect x="22" y="24" width="32" height="22" rx="5" fill="{T['soft']}"/><rect x="64" y="24" width="32" height="22" rx="5" fill="{T['soft']}"/><rect x="106" y="24" width="32" height="22" rx="5" fill="{T['soft']}"/>
  <circle cx="30" cy="35" r="4" fill="{T['teal']}"/><circle cx="72" cy="35" r="4" fill="{T['teal']}"/><circle cx="114" cy="35" r="4" fill="{T['amber']}"/>
  <polyline points="22,104 46,92 68,98 92,72 116,80 138,58" fill="none" stroke="{T['teal']}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="92" cy="72" r="7" fill="{T['bg']}" stroke="{T['amber']}" stroke-width="3.5"/>
  <rect x="22" y="120" width="116" height="6" rx="3" fill="{T['soft']}"/><rect x="22" y="120" width="70" height="6" rx="3" fill="{T['teal']}"/>
  <rect x="22" y="134" width="116" height="6" rx="3" fill="{T['soft']}"/><rect x="22" y="134" width="34" height="6" rx="3" fill="{T['amber']}"/>
''')
# Portfolio: browser frame with page structure
tile('portfolio', 'Abstract browser window with a hero block and three content cards', f'''  <rect x="20" y="26" width="120" height="108" rx="10" fill="none" stroke="{T['dim']}" stroke-width="3"/>
  <line x1="20" y1="48" x2="140" y2="48" stroke="{T['dim']}" stroke-width="3"/>
  <circle cx="32" cy="37" r="3.5" fill="{T['amber']}"/><circle cx="43" cy="37" r="3.5" fill="{T['teal']}"/><circle cx="54" cy="37" r="3.5" fill="{T['dim']}"/>
  <rect x="32" y="58" width="62" height="9" rx="4.5" fill="{T['teal']}"/><rect x="32" y="73" width="86" height="6" rx="3" fill="{T['dim']}"/>
  <rect x="32" y="92" width="26" height="30" rx="5" fill="{T['soft']}"/><rect x="67" y="92" width="26" height="30" rx="5" fill="{T['soft']}"/><rect x="102" y="92" width="26" height="30" rx="5" fill="{T['soft']}"/>
  <path d="M 36 106 L 41 111 L 50 99" fill="none" stroke="{T['teal']}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
''')
# ServiceFlow: booking calendar
cells = []
for r in range(4):
    for col in range(5):
        x, y = 24 + col * 23, 58 + r * 21
        fill = T['soft']
        if (r, col) in [(0, 1), (1, 3), (2, 0), (2, 2), (3, 4)]: fill = T['teal']
        if (r, col) == (1, 1): fill = T['amber']
        cells.append(f'<rect x="{x}" y="{y}" width="18" height="16" rx="4" fill="{fill}"/>')
tile('serviceflow', 'Abstract booking calendar with reserved time slots', f'''  <rect x="20" y="22" width="120" height="22" rx="6" fill="{T['soft']}"/>
  <rect x="30" y="29" width="42" height="8" rx="4" fill="{T['dim']}"/>
  {''.join(cells)}
  <rect x="20" y="144" width="120" height="0" fill="none"/>
''')
# VELORA: storefront grid + bag
tile('velora', 'Abstract storefront: shopping bag above a grid of product tiles', f'''  <path d="M 62 52 L 62 42 C 62 28, 98 28, 98 42 L 98 52" fill="none" stroke="{T['amber']}" stroke-width="4" stroke-linecap="round"/>
  <rect x="48" y="50" width="64" height="38" rx="8" fill="{T['soft']}" stroke="{T['amber']}" stroke-width="3.5"/>
  <rect x="24" y="100" width="34" height="34" rx="7" fill="{T['soft']}"/><rect x="63" y="100" width="34" height="34" rx="7" fill="{T['soft']}"/><rect x="102" y="100" width="34" height="34" rx="7" fill="{T['soft']}"/>
  <rect x="29" y="124" width="14" height="4" rx="2" fill="{T['teal']}"/><rect x="68" y="124" width="14" height="4" rx="2" fill="{T['teal']}"/><rect x="107" y="124" width="14" height="4" rx="2" fill="{T['teal']}"/>
''')
# FlowTask: kanban columns, one card mid-drag
tile('flowtask', 'Abstract Kanban board with three columns and one card being moved', f'''  <rect x="18" y="26" width="38" height="108" rx="7" fill="{T['soft']}"/><rect x="61" y="26" width="38" height="108" rx="7" fill="{T['soft']}"/><rect x="104" y="26" width="38" height="108" rx="7" fill="{T['soft']}"/>
  <rect x="23" y="34" width="28" height="14" rx="4" fill="{T['dim']}"/><rect x="23" y="53" width="28" height="14" rx="4" fill="{T['dim']}"/><rect x="23" y="72" width="28" height="14" rx="4" fill="{T['dim']}"/>
  <rect x="66" y="34" width="28" height="14" rx="4" fill="{T['teal']}"/><rect x="66" y="53" width="28" height="14" rx="4" fill="{T['teal']}"/>
  <rect x="109" y="34" width="28" height="14" rx="4" fill="{T['teal']}"/>
  <rect x="73" y="78" width="30" height="16" rx="4" fill="{T['bg']}" stroke="{T['amber']}" stroke-width="3" transform="rotate(-6 88 86)"/>
''')

# ------------------------------------------------ category icons (neutral)
I_T, I_A = '#14909F', '#D97706'
def icon(name, label, body):
    write(f'icon-{name}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" role="img" aria-label="{label}" fill="none" stroke="{I_T}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
{body}</svg>
''')
icon('security', 'Shield icon', f'  <path d="M24 5 L40 11 V23 C40 33 33 40 24 43 C15 40 8 33 8 23 V11 Z"/>\n  <path d="M16 24 H21 L24 18 L28 30 L31 24 H33" stroke="{I_A}"/>\n')
icon('automation', 'Processor icon', f'  <rect x="12" y="12" width="24" height="24" rx="4"/>\n  <rect x="19" y="19" width="10" height="10" rx="2" stroke="{I_A}"/>\n  <path d="M18 6 V12 M30 6 V12 M18 36 V42 M30 36 V42 M6 18 H12 M6 30 H12 M36 18 H42 M36 30 H42"/>\n')
icon('software', 'Code brackets icon', f'  <path d="M17 14 L7 24 L17 34"/>\n  <path d="M31 14 L41 24 L31 34"/>\n  <path d="M27 11 L21 37" stroke="{I_A}"/>\n')
icon('engineering', 'Branching icon', f'  <circle cx="14" cy="11" r="4"/><circle cx="14" cy="37" r="4"/><circle cx="34" cy="19" r="4" stroke="{I_A}"/>\n  <path d="M14 15 V33"/>\n  <path d="M34 23 C34 30, 14 27, 14 33" />\n')
icon('networking', 'Network topology icon', f'  <circle cx="24" cy="10" r="4"/><circle cx="9" cy="36" r="4"/><circle cx="39" cy="36" r="4"/>\n  <path d="M22 14 L11 32 M26 14 L37 32 M13 36 H35" />\n  <circle cx="24" cy="28" r="2.5" stroke="{I_A}"/>\n')

print(sorted(os.listdir(OUT)))
