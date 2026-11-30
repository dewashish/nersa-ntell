"""Static revision of the NERSA deck: plain headings, hard page numbers, no motion.
Re-runnable. Usage: python3 revise.py <proposal folder>"""
import json, re, sys
S = sys.argv[1]
P = S + '/deck/project/'

ORDER = ['cover', 'contents', 'about', 'shift',
         'summary', 'reqmap',
         'architecture', 'platform', 'evening',
         'extraction', 'documents',
         'transform', 'quality',
         'hub', 'lineage',
         'lenses', 'reclear', 'reporting',
         'market', 'screens', 'scoring', 'alert', 'oversight', 'ava', 'cycle', 'ask', 'guardrails', 'cases', 'casefile',
         'security', 'roles',
         'integration',
         'controlroom', 'roadmap', 'engage', 'team', 'risks', 'value',
         'close']

# section number, section name, criterion weight (or None), first slide
SECTIONS = [
    (1, 'About ntell.ai', None, 'about'),
    (2, 'NERSA’s requirement', None, 'summary'),
    (3, 'Proposed solution', None, 'architecture'),
    (4, 'Data extraction', 20, 'extraction'),
    (5, 'Transformation and load', 20, 'transform'),
    (6, 'Central data hub', 20, 'hub'),
    (7, 'Data analytics', 10, 'lenses'),
    (8, 'Monitoring and surveillance', 10, 'market'),
    (9, 'Security', 10, 'security'),
    (10, 'Integration', 10, 'integration'),
    (11, 'Delivery', None, 'controlroom'),
    (12, 'Thank you', None, 'close'),
]

HEADS = {
    'about': ('About ntell.ai', 'Your partner for AI transformation, across industries.'),
    'shift': ('How AI is changing the way organisations work', 'Small, senior teams supported by AI agents now do work that once needed deep hierarchies.'),
    'whynow': ('Why NERSA needs this now', 'The South African Wholesale Electricity Market is due to open in 2027. Oversight has to be ready from the start.'),
    'summary': ('Executive summary', 'What ntell.ai proposes to build for NERSA’s Market Surveillance Unit.'),
    'reqmap': ('Evaluation criteria coverage', 'Each criterion, its weight, where the solution meets it and where this document covers it.'),
    'architecture': ('Solution architecture', 'From source systems to the Board, hosted on Microsoft Azure in South Africa.'),
    'platform': ('Product modules', 'The modules the Market Surveillance Unit will work in, grouped by purpose.'),
    'evening': ('Worked example used in this deck', 'A fictional generator declares a unit unavailable at the evening peak while the unit keeps running.'),
    'extraction': ('Data extraction', 'Each source is collected through the channel it supports: API, stream, file, document or manual upload.'),
    'documents': ('Unstructured and manual data', 'Documents and spreadsheets are read, checked by a person where confidence is low, and linked to the record.'),
    'transform': ('Transformation and load', 'Every source format is validated, standardised and loaded as the same standard record.'),
    'quality': ('Data quality management', 'A record that fails a rule is quarantined with a reason and resolved by a named person.'),
    'hub': ('Central data hub', 'Raw, staging and curated zones, with certified datasets on one conformed data model.'),
    'lineage': ('Data lineage and audit trail', 'Any figure on a report can be traced back to the raw record and the call that collected it.'),
    'lenses': ('Data analytics', 'Descriptive, diagnostic, statistical and impact analysis, applied to the same market event.'),
    'reclear': ('Price impact analysis', 'Re-clearing the market without each behaviour shows how much of the price that behaviour caused.'),
    'reporting': ('Reporting and dashboards', 'Board and executive views, with drill-down to the underlying transaction.'),
    'market': ('Market monitoring', 'Prices, demand, supply, reserves and notices, live and replayable for any past interval.'),
    'screens': ('Surveillance screens', 'Each screen is written against a Market Code clause and runs on every trading interval.'),
    'scoring': ('Alert scoring and prioritisation', 'Alerts are scored on severity, materiality, confidence and repetition, so the highest risks are read first.'),
    'alert': ('Alert investigation', 'Each alert shows the rule, the evidence, and the explanations that were tested and ruled out.'),
    'oversight': ('Market and System Operator oversight', 'The operator’s own obligations are monitored alongside participant behaviour.'),
    'ava': ('AVA, the analyst agent', 'An AI agent that watches every interval, writes the daily brief and ranks the day’s work.'),
    'cycle': ('How AVA works', 'The cycle AVA runs on every trading interval, and the schedule it keeps through the day.'),
    'ask': ('Questions in plain language', 'Analysts ask AVA in plain words and get an answer with its working and its sources.'),
    'guardrails': ('AI governance and human oversight', 'AVA prepares and drafts. People make every decision that affects a participant.'),
    'cases': ('Case management', 'From detection to resolution, with every step and decision on the record.'),
    'casefile': ('Case file and evidence', 'The event is replayed interval by interval, and the evidence is sealed for appeal.'),
    'security': ('Security controls', 'Controls across identity, data, infrastructure and operations, hosted in South Africa.'),
    'roles': ('Role-based access', 'The same data, filtered to what each role is permitted to see.'),
    'integration': ('Integration with NERSA systems', 'Alerts and evidence move through NERSA’s existing systems under each person’s own identity.'),
    'controlroom': ('MSU control room', 'A proposed layout for the surveillance room, designed around how analysts work.'),
    'roadmap': ('Delivery roadmap', 'Live surveillance within the first year, then deeper analytics in each year after.'),
    'engage': ('Engagement model', 'Delivery in gated stages. NERSA signs off each stage before the next one starts.'),
    'team': ('Delivery team', 'A senior team that works inside the Market Surveillance Unit.'),
    'risks': ('Risks and mitigations', 'The delivery risks we expect, and how each one is managed.'),
    'value': ('Value for NERSA', 'How the Market Surveillance Unit’s work changes with the hub in place.'),
}


def section_of(slide):
    idx = ORDER.index(slide)
    cur = None
    for sec in SECTIONS:
        if ORDER.index(sec[3]) <= idx:
            cur = sec
    return cur


def head_html(slide):
    title, sub = HEADS[slide]
    n, name, w, _ = section_of(slide)
    crit = f'<p class="crit">Evaluation criterion · {w} points</p>' if w else ''
    return (f'<div class="head">\n<div class="eyerow"><p class="eyebrow">// {n:02d} · {name}</p>{crit}</div>\n'
            f'<h2 class="h1">{title}</h2>\n<p class="sub">{sub}</p>\n</div>')


HEAD_RE = r'''<div class="head">\n<div class="eyerow">.*?</div>\n<h2 class="h1">.*?</h2>\n(?:<p class="sub">.*?</p>\n)?</div>'''

ANIM = {'a', 'af', 'ap', 'as', 'ag', 'agy'}


def strip_motion(h):
    def cls(m):
        toks = [t for t in m.group(1).split() if t not in ANIM]
        return f'class="{" ".join(toks)}"' if toks else ''
    h = re.sub(r'class="([^"]*)"', cls, h)
    h = re.sub(r'<(\w+) (?=[ >/])', r'<\1', h)  # tidy a double space left behind
    h = re.sub(r'\s*--i:\s*\d+;?', '', h)
    h = re.sub(r'style="\s*;?\s*"', '', h)
    h = re.sub(r'<animate(Motion|Transform)?\b[^>]*/>', '', h)
    h = re.sub(r'<animate(Motion|Transform)?\b[^>]*>.*?</animate(Motion|Transform)?>', '', h, flags=re.S)
    h = re.sub(r'(<\w+[^<>]*?)\s+>', r'\1>', h)
    return h


def main():
    deck = json.load(open(P + 'deck.json'))
    deck['order'] = ORDER
    deck['sections'] = {f's{n}': {'description': name, 'start': first} for n, name, _, first in SECTIONS}
    deck['sections']['s1']['start'] = 'cover'
    deck['faces'] = {
        'inter-tight': {'family': 'Inter Tight', 'src': '/_blob/16a40caa0d7fd209c9852425bbd264eb'},
        'inter-tight-italic': {'family': 'Inter Tight Italic', 'src': '/_blob/11f46dea1eb83b4bc816509226b288d9'},
        'dm-sans': {'family': 'DM Sans', 'src': '/_blob/90938e2b51f24a4fc5fae61110e39159'},
        'jetbrains-mono': {'family': 'JetBrains Mono', 'src': '/_blob/e242c045835a7052d4495894172a2e49'},
    }
    json.dump(deck, open(P + 'deck.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    for i, slide in enumerate(ORDER, 1):
        f = P + 'slides/' + slide + '.html'
        try:
            h = open(f).read()
        except FileNotFoundError:
            print('missing', slide); continue
        h = strip_motion(h)
        if slide in HEADS:
            h, k = re.subn(HEAD_RE, head_html(slide), h, count=1, flags=re.S)
            if not k:
                h, k = re.subn(r'<div class="head">.*?</div>\s*</div>', head_html(slide), h, count=1, flags=re.S)
            if not k: print('no head', slide)
        if slide != 'cover':
            h = re.sub(r'<p class="foot"([^>]*)>(?:\d+ · )?ntell\.ai · ', lambda m: f'<p class="foot"{m.group(1)}>{i:02d} · ntell.ai · ', h)
        open(f, 'w').write(h)
    # page index for the contents slide
    json.dump({s: i for i, s in enumerate(ORDER, 1)}, open(S + '/pages.json', 'w'))
    print('ok', len(ORDER))


if __name__ == '__main__':
    main()
