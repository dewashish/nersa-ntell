"""Contents slide from the deck order. Usage: python3 contents.py <proposal folder>"""
import json, sys
S = sys.argv[1]
sys.path.insert(0, S + '/tools')
from revise import ORDER, SECTIONS
pg = {s: i for i, s in enumerate(ORDER, 1)}
DESC = {
    1: 'Who we are, and how AI is changing work',
    2: 'Executive summary and criteria coverage',
    3: 'Architecture, product modules, worked example',
    4: 'API, stream, file, document and manual sources',
    5: 'Standardisation, validation and data quality',
    6: 'Zones, conformed data model, lineage',
    7: 'Analysis methods, price impact, reporting',
    8: 'Monitoring, screens, alerts, AVA, cases',
    9: 'Controls and role-based access',
    10: 'Connections to NERSA’s systems',
    11: 'Control room, roadmap, engagement, team, risks, value',
    12: 'Where to start, and how to reach us',
}
rows = []
for i, (n, name, w, first) in enumerate(SECTIONS[:-1]):  # the closing page is not a section to list
    a = pg[first]
    b = (pg[SECTIONS[i + 1][3]] - 1) if i + 1 < len(SECTIONS) else len(ORDER)
    pages = f'{a:02d}' if a == b else f'{a:02d}–{b:02d}'
    crit = f'<p class="crit">{w} points</p>' if w else ''
    rows.append(f'<div class="row" style="gap:22px; align-items:center; padding:13px 0; border-bottom:1px solid #E4E4EA">'
                f'<p class="m crim" style="width:44px">{n:02d}</p>'
                f'<div class="f1" style="display:flex; flex-direction:column; gap:2px"><div class="row" style="gap:14px; align-items:center"><p class="h3s">{name}</p>{crit}</div><p class="s">{DESC[n]}</p></div>'
                f'<p class="m mute" style="width:120px; text-align:right">{pages}</p></div>')
left, right = rows[:6], rows[6:]
html = f'''<section id="contents">
<img class="logo" src="/_blob/b19bfb037586a866a0f7fc4f49ab0e6d" alt="ntell.ai">
<div class="head">
<div class="eyerow"><p class="eyebrow">// Contents</p></div>
<h2 class="h1">Contents</h2>
</div>
<div class="row" style="gap:72px; align-items:flex-start">
<div class="f1 col" style="gap:0; border-top:2px solid #17090C">
{chr(10).join(left)}
</div>
<div class="f1 col" style="gap:0; border-top:2px solid #17090C">
{chr(10).join(right)}
</div>
</div>
<p class="foot">{pg['contents']:02d} · ntell.ai · Confidential</p>
<p class="src">Sections 04 to 10 carry their evaluation weight</p>
<aside>The document runs in twelve parts. It opens with who ntell.ai is, then sets out NERSA’s requirement and our overall solution. Sections four to ten follow the evaluation criteria in order, each marked with its weight: data extraction, transformation and load, and the central data hub at twenty points each; data analytics, monitoring and surveillance, security and integration at ten points each. It closes with delivery, the team, risks and value, and questions.</aside>
</section>
'''
open(S + '/deck/project/slides/contents.html', 'w').write(html)
print('contents ok')
