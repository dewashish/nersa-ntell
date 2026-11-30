"""Evaluation criteria coverage table with page references. Usage: python3 reqmap.py <proposal folder>"""
import json, re, sys
S = sys.argv[1]
pg = json.load(open(S + '/pages.json'))
def rng(a, b): return f'{pg[a]:02d}–{pg[b]:02d}' if a != b else f'{pg[a]:02d}'
ROWS = [
    ('Data extraction', 20, 'Data Operations', 'API, stream, file, document and manual intake', rng('extraction', 'documents')),
    ('Transformation and load', 20, 'Data Quality', 'One standard out; quarantine with a reason', rng('transform', 'quality')),
    ('Central data hub', 20, 'Data Hub', 'Raw, staging and curated zones; lineage to source', rng('hub', 'lineage')),
    ('Data analytics', 10, 'Market Analytics', 'What happened, why, how unusual, what it cost', rng('lenses', 'reporting')),
    ('Monitoring and surveillance', 10, 'Surveillance', 'Scored alert queue, screen library, reports built live', rng('market', 'casefile')),
    ('Security', 10, 'Security', 'MFA, role views, controls, audit log, residency', rng('security', 'roles')),
    ('Integration', 10, 'Integrations', 'One alert through Entra ID, Teams, SharePoint, Outlook', rng('integration', 'integration')),
]
COLS = 'grid-template-columns:380px 160px 250px 1fr 90px; column-gap:22px'
rows = [f'<div style="display:grid; {COLS}; align-items:center; padding:12px 0; border-bottom:2px solid #17090C">'
        '<p class="k mute">Criterion</p><p class="k mute">Weight</p><p class="k mute">Where it lives</p><p class="k mute">What NERSA sees</p><p class="k mute" style="text-align:right">Pages</p></div>']
for i, (c, w, mod, what, pages) in enumerate(ROWS):
    last = i == len(ROWS) - 1
    rows.append(f'<div style="display:grid; {COLS}; align-items:center; padding:7px 0;{"" if last else " border-bottom:1px solid #E4E4EA"}">'
                f'<p class="h3s" style="font-size:26px">{c}</p>'
                f'<div class="row" style="align-items:center; gap:14px"><div class="trk" style="width:110px"><div class="bar{" c" if w == 20 else ""}" style="width:{110 if w == 20 else 55}px"></div></div><p class="m">{w}</p></div>'
                f'<p class="pill" style="justify-self:start">{mod}</p><p class="s">{what}</p><p class="m crim" style="text-align:right">{pages}</p></div>')
note = ('<div class="note" style="margin-top:14px; display:flex; align-items:center; gap:24px"><p class="k" style="white-space:nowrap">Also in the product</p>'
        '<p class="t" style="font-size:24px">Enforcement end to end · Board dashboards with drill-down · operator oversight · the AVA analyst agent</p></div>')
p = S + '/deck/project/slides/reqmap.html'
h = open(p).read()
start = h.index('<div class="card"')
end = h.index('<p class="foot"')
h = h[:start] + '<div class="card" style="padding:6px 32px; gap:0">\n' + '\n'.join(rows) + '\n</div>\n' + note + '\n' + h[end:]
open(p, 'w').write(h)
print('reqmap ok')
