"""Illustrative product screens, drawn natively, for the slides that used to carry
prototype screenshots. Usage: python3 screens.py <proposal folder> [slide ...]"""
import json, re, sys
S = sys.argv[1]
only = sys.argv[2:]
P = S + '/deck/project/slides/'
D = json.load(open(S + '/data.json'))
EV = range(30, 45)  # 15:00 to 22:00, half-hourly
AVA_HEAD = '/_blob/6e929545b55c8c0c3d603b735136a266'
AVA_SMILE = '/_blob/eba50bf384419420add05a58f40b3601'
AVA_PEEK = '/_blob/a9bab8d805122b9cb59b92bc51c9ff3f'


def orb(uid, size):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 100 100" style="flex:none"><defs>'
            f'<radialGradient id="{uid}G" cx="0.39" cy="0.36" r="0.675"><stop offset="0" stop-color="#FF6F86"/><stop offset="0.42" stop-color="#E5174A"/>'
            f'<stop offset="0.8" stop-color="#C20E36"/><stop offset="1" stop-color="#930A29"/></radialGradient>'
            f'<clipPath id="{uid}C"><circle cx="50" cy="50" r="49.2"/></clipPath></defs><circle cx="50" cy="50" r="50" fill="url(#{uid}G)"/>'
            f'<g clip-path="url(#{uid}C)" fill="none" stroke="#FFFFFF" stroke-opacity="0.4" stroke-width="2.4"><circle cx="75" cy="50" r="25"/>'
            f'<circle cx="62.5" cy="71.65" r="25"/><circle cx="37.5" cy="71.65" r="25"/><circle cx="25" cy="50" r="25"/><circle cx="37.5" cy="28.35" r="25"/>'
            f'<circle cx="62.5" cy="28.35" r="25"/></g></svg>')


def xs(w, n=len(EV)):
    return [round(i * w / (n - 1), 1) for i in range(n)]


def poly(xv, yv):
    return ' '.join(f'{x},{y:.1f}' for x, y in zip(xv, yv))


def replace_body(slide, body, aside):
    f = P + slide + '.html'
    h = open(f).read()
    head_end = re.search(r'''<div class="head">\n<div class="eyerow">.*?</div>\n<h2 class="h1">.*?</h2>\n(?:<p class="sub">.*?</p>\n)?</div>\n''', h, re.S).end()
    foot = h.index('<p class="foot"')
    h = h[:head_end] + body.strip() + '\n' + h[foot:]
    h = re.sub(r'<p class="src">.*?</p>\n?', '', h)
    h = re.sub(r'<aside>.*?</aside>', '<aside>' + aside + '</aside>', h, flags=re.S)
    if src_line.get(slide):
        h = h.replace('<aside>', f'<p class="src">{src_line[slide]}</p>\n<aside>')
    h = mark_foot(h)
    open(f, 'w').write(h)


def mark_foot(h):
    h = re.sub(r' · Illustrative screen[^<]*', '', h)
    if 'Illustrative screen</p>' not in h:
        h = re.sub(r'(<p class="foot"[^>]*>[^<]*?)</p>', r'\1 · Illustrative screen</p>', h, count=1)
    return h


src_line = {'market': 'Also on the page: merit order, corridors, reserves, notices'}


# ------------------------------------------------------------------ market
def market():
    W, H1, H2 = 1010, 124, 64
    x = xs(W)
    pr = [D['price'][i] for i in EV]
    nm = [D['norm'][i] for i in EV]
    sg = [D['sigma'][i] for i in EV]
    py = lambda v: 8 + (H1 - 16) * (1 - v / 4500)
    band = poly(x, [py(n + 2 * s) for n, s in zip(nm, sg)]) + ' ' + poly(x[::-1], [py(max(n - 2 * s, 0)) for n, s in zip(nm[::-1], sg[::-1])])
    x0w, x1w = x[5] - x[1] / 2, x[11] - x[1] / 2
    svg1 = (f'<svg aria-label="System price through the evening against its 30-day norm and range; the declared-out window from 17:30 to 20:30 is shaded and the price peaks at R 4 250 at 18:30" width="{W}" height="{H1}" viewBox="0 0 {W} {H1}">'
            f'<rect x="{x0w}" y="0" width="{x1w - x0w}" height="{H1}" fill="#FBE8EC"/>'
            f'<polygon points="{band}" fill="#ECECF0"/>'
            f'<polyline points="{poly(x, [py(v) for v in nm])}" fill="none" stroke="#A29EA9" stroke-width="2" stroke-dasharray="6 6"/>'
            f'<polyline points="{poly(x, [py(v) for v in pr])}" fill="none" stroke="#D7143C" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<circle cx="{x[7]}" cy="{py(pr[7]):.1f}" r="7" fill="#D7143C" stroke="#FFFFFF" stroke-width="3"/>'
            f'<line x1="0" y1="{H1 - 0.5}" x2="{W}" y2="{H1 - 0.5}" stroke="#D1D1DA"/></svg>')
    mt = [D['met'][i] for i in EV]
    dc = [D['dec'][i] for i in EV]
    my = lambda v: 6 + (H2 - 12) * (1 - v / 700)
    svg2 = (f'<svg aria-label="KST-2 declared availability drops to zero at 17:30 while metered output stays near 545 MW until 20:30" width="{W}" height="{H2}" viewBox="0 0 {W} {H2}">'
            f'<rect x="{x0w}" y="0" width="{x1w - x0w}" height="{H2}" fill="#FBE8EC"/>'
            f'<polyline points="{poly(x, [my(v) for v in dc])}" fill="none" stroke="#17090C" stroke-width="2.5" stroke-dasharray="7 5"/>'
            f'<polyline points="{poly(x, [my(v) for v in mt])}" fill="none" stroke="#D7143C" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<line x1="0" y1="{H2 - 0.5}" x2="{W}" y2="{H2 - 0.5}" stroke="#D1D1DA"/></svg>')

    def tile(k, v, note, tone=''):
        c = {'r': '#D7143C', 'a': '#E0A100', '': '#15803D'}[tone]
        return (f'<div class="ui-tile"><p class="k mute">{k}</p><p class="num" style="font-size:38px; letter-spacing:-0.8px">{v}</p>'
                f'<div class="row" style="gap:8px; align-items:center"><div class="dot" style="width:12px; height:12px; background:{c}"></div><p class="s">{note}</p></div></div>')
    tiles = ''.join([tile('Price', 'R 4 250', '3.1× norm', 'r'), tile('Demand', '26 140', 'MW at peak', 'a'),
                     tile('Margin', '4.1%', 'below 5%', 'r'), tile('RSI', '0.92', 'pivotal', 'a'), tile('Alerts', '7', '1 critical', 'r')])
    pk = round(x[7])
    screen = f'''<div class="ui" style="width:1060px; height:586px; flex:none">
<div class="ui-bar">{orb('mkO', 30)}<p class="ui-title">Market overview</p><div class="f1"></div><p class="pill" style="padding:4px 14px">Live</p><p class="pill on" style="padding:4px 14px">Replay · 13 Jul 2027 · 18:30</p></div>
<div class="ui-body" style="gap:12px">
<div class="g5" style="gap:12px">{tiles}</div>
<div class="row" style="justify-content:space-between; align-items:baseline; margin-top:4px"><p class="k mute">System price · R/MWh</p><p class="m crim">R 4 250 at 18:30 · 3.1× norm</p></div>
<div style="position:relative; width:{W}px; height:{H1}px">{svg1}<p class="s" style="position:absolute; left:{round(x0w) + 10}px; top:{H1 - 34}px; width:300px; color:#AE0F30">KST-2 declared out</p></div>
<div class="row" style="justify-content:space-between; align-items:baseline"><p class="k mute">KST-2 · declared and metered · MW</p><div class="row" style="gap:20px"><p class="s" style="color:#17090C">- - declared 0</p><p class="s" style="color:#AE0F30">— metered 545</p></div></div>
<div style="width:{W}px; height:{H2}px">{svg2}</div>
<div class="row" style="justify-content:space-between"><p class="m mute">15:00</p><p class="m mute" style="margin-left:{round(x[7]) - 120}px">18:30</p><div class="f1"></div><p class="m mute">22:00</p></div>
</div>
</div>'''

    def item(n, t, s):
        return (f'<div class="row" style="gap:18px; padding:14px 0; border-bottom:1px solid #E4E4EA"><div class="mark c">{n}</div>'
                f'<div class="f1"><p class="h3s" style="font-size:26px">{t}</p><p class="s">{s}</p></div></div>')
    marks = ''.join(f'<div class="mark c" style="position:absolute; left:{l}px; top:{t}px; width:40px; height:40px">{n}</div>'
                    for n, l, t in [(1, 1040, 6), (2, -20, 84), (3, -20, 254), (4, -20, 432), (5, 604, 70)])
    body = f'''<div class="body" style="gap:44px">
<div style="position:relative; width:1060px; height:586px; flex:none">
{screen}
{marks}
</div>
<div class="f1 col" style="gap:0">
{item(1, 'Interval slider', 'Rebuild the market at any half-hour, live or replayed from the raw zone.')}
{item(2, 'Headline tiles', 'Price against norm, demand, margin, pivotal supplier, alerts, feeds; each red, amber or green.')}
{item(3, 'System price', 'Against its 30-day norm and range, with the declared-out window marked.')}
{item(4, 'Declared against metered', 'The contradiction the hub exists to catch.')}
{item(5, 'Demand and capacity', 'How tight the market is, interval by interval.')}
</div>
</div>'''
    aside = ('Market overview is the analyst’s view of the market itself, live or replayed. This illustrative screen shows the evening of 13 July replayed at 18:30. '
             'Any half-hour can be rebuilt from the raw zone, so the market can be seen exactly as it stood. The headline measures carry a red, amber or green state: '
             'price at 3.1 times its norm, a reserve margin of 4.1 per cent and a pivotal supplier. The system price sits against its 30-day norm and range, with the '
             'declared-out window shaded, and below it KST-2’s declared availability against its metered output, which is the contradiction the hub exists to catch. '
             'The same page also carries the merit order, transmission corridors, operating reserves and market notices.')
    replace_body('market', body, aside)


# ------------------------------------------------------------------ documents
def documents():
    # a stylised notice: grey text lines with highlighted spans the model read
    def ln(w, top, left=0):
        return f'<div style="position:absolute; left:{30 + left}px; top:{top}px; width:{w}px; height:10px; border-radius:5px; background:#E4E4EA"></div>'

    def hl(left, top, w, n, amber=False):
        bg, bd = ('#FFF4D6', '#E0A100') if amber else ('#FBE8EC', '#D7143C')
        return (f'<div style="position:absolute; left:{30 + left}px; top:{top - 8}px; width:{w}px; height:26px; border-radius:6px; background:{bg}; border:2px solid {bd}"></div>'
                f'<p class="m" style="position:absolute; left:{30 + left + w + 8}px; top:{top - 12}px; width:40px; color:{bd}">{n}</p>')
    page = ''.join([
        '<div style="position:absolute; left:30px; top:30px; width:150px; height:16px; border-radius:4px; background:#17090C"></div>',
        ln(240, 64), ln(200, 84),
        hl(0, 128, 170, 1), ln(80, 128, 190),
        hl(0, 172, 120, 2), ln(120, 172, 150),
        ln(250, 216), hl(0, 246, 96, 3), ln(130, 246, 130),
        ln(260, 290), ln(220, 310),
        hl(0, 352, 180, 4), hl(0, 396, 150, 5, True),
        ln(240, 440), ln(170, 460)])

    def fld(name, val, conf, amber=False):
        bg = 'background:#FFF4D6; border-radius:10px; padding:10px 14px; margin:0 -14px;' if amber else 'padding:10px 0;'
        cc = '#7A4A00' if amber else '#15803D'
        return (f'<div class="row" style="{bg} gap:14px; align-items:center; border-bottom:1px solid #ECECF0">'
                f'<p class="s" style="width:200px">{name}</p><p class="t f1" style="font-size:24px; color:#17090C">{val}</p>'
                f'<p class="m" style="width:70px; text-align:right; color:{cc}">{conf}</p></div>')
    fields = ''.join([fld('Notice', 'ON-0713-044', '0.99'), fld('Participant', 'Kestrel Power → P-007', '0.98'),
                      fld('Unit', 'KST-2 · forced outage', '0.97'), fld('From', '13 Jul 2027 · 17:30', '0.98'),
                      fld('Return', '13 Jul 2027 · 20:30', '0.91', True)])
    screen = f'''<div class="ui" style="width:1080px; height:478px">
<div class="ui-bar">{orb('dcO', 30)}<p class="ui-title">Document intake</p><p class="chip">ON-0713-044.pdf</p><div class="f1"></div><p class="pill amber" style="padding:4px 14px">1 field to confirm</p></div>
<div class="row" style="gap:28px; padding:22px 24px; flex:1">
<div style="position:relative; width:360px; height:380px; background:#FFFFFF; border:1px solid #D9D9E0; border-radius:8px; box-shadow:0 4px 14px rgba(23,9,12,.06); flex:none">{page}</div>
<div class="f1 col" style="gap:0">
<div class="row" style="gap:14px; padding-bottom:8px; border-bottom:2px solid #17090C"><p class="k mute" style="width:200px">Field</p><p class="k mute f1">Value read</p><p class="k mute" style="width:70px; text-align:right">Conf</p></div>
{fields}
<div class="row" style="gap:12px; margin-top:auto; padding-top:14px"><p class="btn on">Confirm 20:30</p><p class="btn">Correct value</p><p class="btn">Open record</p></div>
</div>
</div>
</div>'''

    def card(k, t):
        return f'<div class="card tight"><p class="k">{k}</p><p class="s" style="color:#45404A">{t}</p></div>'
    body = f'''<div class="body" style="gap:36px">
<div class="col" style="width:1080px; gap:18px">
{screen}
<div class="note"><p class="t" style="font-size:24px">A field read below 0.95 confidence waits for a person to confirm it. The PDF itself stays in the raw zone, sealed with its hash.</p></div>
</div>
<div class="f1 col" style="gap:16px">
{card('Participant e-mail', 'Classified, key fields read, linked to the participant and any open case.')}
{card('Market Code', 'Each revision compared clause by clause; dependent screens flagged.')}
{card('Manual upload', 'Schema, codes and ranges checked; loads only after a second approval.')}
</div>
</div>'''
    aside = ('The hardest sources are the unstructured ones. This illustrative screen shows an outage notice on the left, with the passages the document model read '
             'highlighted, and the fields it extracted on the right: notice number, participant, unit and outage type, and the times, each with a confidence score and '
             'each mapped to the standard code. The return-to-service time was corrected by hand on the original, so it was read at 0.91 and waits for a person to '
             'confirm or correct it. Participant e-mail is classified and linked to the case it concerns. Market Code revisions are compared clause by clause. '
             'A manual upload is the controlled exception: validated, and approved by a second person before it moves.')
    replace_body('documents', body, aside)


# ------------------------------------------------------------------ ava
def ava():
    def status(name, tone):
        c = {'r': '#D7143C', 'a': '#E0A100', 'g': '#15803D'}[tone]
        return (f'<div class="ui-tile" style="flex-direction:row; align-items:center; gap:10px; padding:9px 14px; flex:1"><div class="dot" style="background:{c}"></div>'
                f'<p class="t" style="font-size:24px; color:#17090C">{name}</p></div>')

    def pri(n, t, m, pill):
        return (f'<div class="ui-row" style="padding:8px 0"><div class="mark{" c" if n == 1 else ""}" style="width:36px; height:36px">{n}</div>'
                f'<div class="f1"><p class="t" style="font-size:24px; color:#17090C; font-weight:600">{t}</p><p class="s">{m}</p></div>{pill}</div>')

    def item(n, t, s):
        return (f'<div class="row" style="gap:18px"><div class="mark c">{n}</div><div class="f1"><p class="h3s" style="font-size:26px">{t}</p>'
                f'<p class="s">{s}</p></div></div>')
    card = f'''<div class="ui" style="width:954px; height:586px; flex:none">
<div class="ui-bar"><img src="{AVA_HEAD}" alt="AVA" style="width:44px; height:44px; border-radius:22px; background:#ECECF0"><p class="ui-title">Today</p><p class="m mute">Tue 14 Jul 2027 · 06:00</p><div class="f1"></div><p class="pill on" style="padding:4px 14px">Decisions due 10:00</p></div>
<div class="ui-body" style="gap:12px">
<p class="k mute">Morning brief</p>
<p class="t" style="font-size:24px; color:#17090C; margin-top:-6px">The evening peak cleared at <b>R 4 250</b> at 18:30, 3.1 times its norm, while KST-2 was declared out but metered at about <b>545 MW</b>. Estimated cost to buyers: <b>R 179m</b>.</p>
<div class="row" style="gap:10px">{status('Market', 'r')}{status('Data feeds', 'g')}{status('Operator', 'a')}{status('Cases', 'a')}</div>
<p class="k mute" style="margin-top:2px">Priorities</p>
<div class="col" style="gap:0; margin-top:-6px">
{pri(1, 'Approve the information request to Kestrel Power', 'Case 0047 · drafted by AVA · due 10:00', '<p class="pill on">Decision</p>')}
{pri(2, 'Review the evidence for alert A-1094', 'Score 94 · price 6.1σ above norm', '<p class="pill">Review</p>')}
</div>
<div class="row" style="gap:12px; align-items:center; margin-top:auto"><p class="k mute" style="white-space:nowrap">Tonight’s watch</p><p class="s" style="color:#45404A">Margin 6.2% at 18:00 · pivotal suppliers flagged · KST-2 watch armed</p></div>
</div>
</div>'''
    body = f'''<div class="body" style="gap:40px">
<div class="col" style="width:670px; gap:20px">
<div class="card flat" style="position:relative; height:250px; padding:0; overflow:hidden; box-sizing:border-box">
<p class="bubble" style="position:absolute; left:28px; top:34px; width:330px">Last night needs three decisions before 10:00. Every figure I give you links to its record.</p>
<div class="tail" style="position:absolute; left:396px; top:100px; transform:rotate(-45deg)"></div>
<img src="{AVA_SMILE}" alt="AVA, the ntell.ai analyst agent" style="position:absolute; left:440px; top:20px; width:200px; height:230px">
</div>
{item(1, 'Morning brief', 'What changed overnight, every figure cited.')}
{item(2, 'Status at a glance', 'Red, amber or green for each area, with the reason.')}
{item(3, 'Ranked priorities', 'Ordered by harm, deadline and what each blocks.')}
{item(4, 'Tonight’s watch', 'Forecast margin, pivotal suppliers, watches armed.')}
</div>
{card}
</div>'''
    aside = ('AVA is the analyst agent that runs inside the hub. It never goes off watch. When an analyst signs in, the Today page holds what AVA did overnight: '
             'a morning brief in plain words where every figure links to its record, a red, amber and green strip by area, the day’s work ranked by what is at stake, '
             'when it expires and what it blocks, and tonight’s watch for the evening peak. On the morning after 13 July, the first item is the information request '
             'to Kestrel, already drafted and waiting for the MSU lead’s approval.')
    f = P + 'ava.html'; h = open(f).read()
    h = re.sub(r'<p class="foot"[^>]*>', '<p class="foot">', h)
    h = re.sub(r' · Illustrative screen[^<]*', '', h)
    open(f, 'w').write(h)
    replace_body('ava', body, aside)


# ------------------------------------------------------------------ ask
def ask():
    def step(t):
        return f'<div class="row" style="gap:14px; align-items:center"><div class="check"><div></div></div><p class="s" style="color:#45404A">{t}</p></div>'
    card = f'''<div class="ui" style="width:1110px; height:586px; flex:none">
<div class="ui-bar"><img src="{AVA_HEAD}" alt="AVA" style="width:44px; height:44px; border-radius:22px; background:#ECECF0"><p class="ui-title">AVA</p><p class="m mute">analyst agent</p></div>
<div class="ui-body" style="gap:14px">
<p class="t" style="align-self:flex-end; font-size:25px; color:#17090C; background:#FBE8EC; border-radius:14px; padding:10px 20px">Was Kestrel pivotal at 18:30 yesterday?</p>
<div class="ui-tile" style="gap:6px">{step('Read offers, availability and demand for 13 July, 17:00 to 21:00')}{step('Computed the residual supply index for every participant')}{step('Compared KST-2 declared availability with metered output')}</div>
<p class="t" style="font-size:25px; color:#17090C">Yes. At 18:30 Kestrel’s residual supply index was <b>0.92</b>: demand could not be met without its offers. In the same window KST-2 was declared out but metered at about <b>545 MW</b>.</p>
<div class="col" style="gap:10px; margin-top:auto; padding-top:12px; border-top:1px solid #ECECF0"><p class="k mute">Asked of the hub</p><div class="row" style="gap:10px; flex-wrap:wrap"><p class="pill">Why did the price spike at 18:30 yesterday?</p><p class="pill">Summarise Case 0047 for the Board</p><p class="pill">Which units were declared out while metered above zero?</p></div></div>
</div>
</div>'''

    def chk(t):
        return f'<div class="row" style="gap:14px; align-items:flex-start"><div class="check" style="margin-top:6px"><div></div></div><p class="t" style="font-size:25px">{t}</p></div>'
    body = f'''<div class="body" style="gap:44px">
<div class="col" style="width:1110px; gap:22px; flex:none">
{card}
</div>
<div class="f1 col" style="gap:16px">
<p class="k mute">Every answer carries</p>
{chk('The answer in plain words, with the figure behind it')}
{chk('The certified datasets it read, and nothing else')}
{chk('The query, the row count and the data time')}
{chk('The checks made before answering')}
{chk('A plain refusal when the data cannot support an answer')}
</div>
</div>
<img src="{AVA_PEEK}" alt="AVA, the ntell.ai analyst agent, peeking over the edge of the slide" style="position:absolute; left:1546px; top:850px; width:250px; height:140px">
<div style="position:absolute; left:1460px; top:984px; width:460px; height:96px; background:#D7143C; border-radius:14px 0 0 0"></div>
<p class="bubble" style="position:absolute; left:1300px; top:764px; width:400px">Ask me anything, any time.</p>
<div class="tail" style="position:absolute; left:1650px; top:816px"></div>'''
    aside = ('Anyone with access can ask the hub a question in plain words. The answer comes only from the certified datasets the person is allowed to see. '
             'Every answer shows its working: the figure, the datasets, the query, the row count and the time of the data, and the checks made before answering. '
             'When the data cannot support an answer, AVA says so instead of guessing. An answer can be pinned to Today, added to a case as a working paper, or used '
             'to open the page behind it. In delivery this runs on a model hosted in NERSA’s Azure tenant in South Africa.')
    replace_body('ask', body, aside)


# ------------------------------------------------------------------ casefile
def casefile():
    W, H = 740, 120
    x = xs(W, 9)  # 17:00 to 21:00
    idx = range(34, 43)
    pr = [D['price'][i] for i in idx]
    mt = [D['met'][i] for i in idx]
    py = lambda v: 6 + (H - 12) * (1 - v / 4500)
    my = lambda v: 6 + (H - 12) * (1 - v / 1500)
    svg = (f'<svg aria-label="Price and KST-2 metered output from 17:00 to 21:00; the price rises to R 4 250 at 18:30 while KST-2 keeps running near 545 MW" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<rect x="{x[1] - x[1] / 2}" y="0" width="{x[7] - x[1]:.1f}" height="{H}" fill="#FBE8EC"/>'
           f'<line x1="{x[3]}" y1="0" x2="{x[3]}" y2="{H}" stroke="#17090C" stroke-width="2"/>'
           f'<polyline points="{poly(x, [my(v) for v in mt])}" fill="none" stroke="#17090C" stroke-width="3" stroke-dasharray="7 5"/>'
           f'<polyline points="{poly(x, [py(v) for v in pr])}" fill="none" stroke="#D7143C" stroke-width="3.5" stroke-linejoin="round"/>'
           f'<line x1="0" y1="{H - 0.5}" x2="{W}" y2="{H - 0.5}" stroke="#D1D1DA"/></svg>')
    tabs = ''.join(f'<p class="s" style="padding:10px 0; {"color:#17090C; font-weight:600; border-bottom:3px solid #D7143C" if t == "Event replay" else ""}">{t}</p>'
                   for t in ['Summary', 'Event replay', 'Evidence', 'Decisions'])

    def ev(t, s):
        return f'<div class="row" style="gap:16px; padding:7px 0; border-bottom:1px solid #ECECF0"><p class="m crim" style="width:130px">{t}</p><p class="s f1" style="color:#45404A">{s}</p></div>'
    screen = f'''<div class="ui" style="width:800px; height:586px; flex:none">
<div class="ui-bar">{orb('cfO', 30)}<p class="ui-title">Case 0047 · Kestrel Power</p><div class="f1"></div><p class="pill on" style="padding:4px 14px">Investigation</p></div>
<div class="row" style="gap:32px; padding:0 30px; border-bottom:1px solid #E4E4EA">{tabs}</div>
<div class="ui-body" style="gap:10px; padding:18px 30px">
<div class="row" style="gap:16px; align-items:center"><p class="btn" style="padding:6px 16px">Play</p><div class="f1" style="position:relative; height:24px"><div style="position:absolute; left:0; right:0; top:10px; height:4px; border-radius:2px; background:#E4E4EA"></div><div style="position:absolute; left:0; width:38%; top:10px; height:4px; border-radius:2px; background:#D7143C"></div><div style="position:absolute; left:36%; top:0; width:24px; height:24px; border-radius:12px; background:#FFFFFF; border:3px solid #D7143C; box-sizing:border-box"></div></div><p class="m">18:30</p></div>
<div style="position:relative; width:{W}px; height:{H}px">{svg}<p class="s" style="position:absolute; left:{W - 330}px; top:-2px; width:330px; text-align:right"><span style="color:#AE0F30">— price</span> · - - KST-2 output</p></div>
<div class="row" style="gap:14px; padding:6px 0 4px; border-bottom:2px solid #17090C; margin-top:6px"><p class="k mute f1">Kestrel offers</p><p class="k mute" style="width:150px; text-align:right">Before</p><p class="k mute" style="width:150px; text-align:right">17:22</p></div>
<div class="row" style="gap:14px; padding:4px 0"><p class="s f1" style="color:#45404A">KST-2 band 3 · 200 MW</p><p class="m" style="width:150px; text-align:right">R 1 420</p><p class="m crim" style="width:150px; text-align:right">R 4 250</p></div>
<div class="row" style="gap:14px; padding:4px 0; border-bottom:1px solid #ECECF0"><p class="s f1" style="color:#45404A">KST-2 band 4 · 143 MW</p><p class="m" style="width:150px; text-align:right">R 1 650</p><p class="m crim" style="width:150px; text-align:right">R 4 250</p></div>
{ev('17:22:08', 'Two offer bands re-priced to R 4 250')}
</div>
</div>'''
    f = P + 'casefile.html'
    h = open(f).read()
    h = re.sub(r'(<div class="body"[^>]*>\n).*?(\n<div class="f1 col")', lambda m: m.group(1) + screen + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'<aside>.*?</aside>', '<aside>Inside Case 0047. This illustrative screen shows the event replay, which rebuilds the evening from the raw zone: the price and KST-2’s metered output interval by interval, Kestrel’s offers exactly as they stood, with the two bands re-priced at 17:22, and the record of what happened when. Press play and the market moves forward half an hour at a time. The evidence tab holds six items, each hashed when it was added: the outage notice as received, metering, SCADA telemetry, the offer amendments, the market re-clear and the analyst’s note. Sealing fixes them into one bundle with its own SHA-256 hash, filed to SharePoint with a custody log. Any later change to any item changes the bundle hash, so tampering is evident.</aside>', h, flags=re.S)
    h = re.sub(r'<p class="src">Illustrative screen · synthetic data</p>\n?', '', h)
    h = mark_foot(h)
    open(f, 'w').write(h)


for name in (only or ['market', 'documents', 'ava', 'ask', 'casefile']):
    globals()[name]()
    print('built', name)
