#!/usr/bin/env python3
"""next.py — what to write next, in course-priority order.

Rows are ranked by how directly they sell a course that exists on that site:
  Tier 1  the article IS about something we sell a dedicated course for
  Tier 2  the article is about the complaint process (the complaint course answers it)
  Tier 3  top of funnel or purely informational
Within a tier: highest search volume first, then cleanest course match, then easiest keyword.

  python3 next.py              next 2 per country
  python3 next.py 4            next 4 per country
  python3 next.py --done 1 7   mark plan rows published
  python3 next.py --status     counts
  python3 next.py --plan uk    the whole ranked queue for one site
"""
import json, sys, os, collections
import prio

D  = os.path.dirname(os.path.abspath(__file__))
PR = os.path.join(D, 'progress.json')

def progress():
    return json.load(open(PR)) if os.path.exists(PR) else {'done': {}}

def save(p):
    json.dump(p, open(PR, 'w'), indent=1)

def show(p):
    print(f"  #{p['prio']:<3} T{p['tier']}  row {p['row']:<3} [plan day {p['day']}]  {p['title']}")
    print(f"        focus: {p['kw']}   searches: {p['vol']}   KD: {p['kd']}   topic: {p['topic']}")
    print(f"        course card: {p['match']}")

a = sys.argv[1:]
P, g = prio.load(), progress()

if a and a[0] == '--done':
    for r in a[1:]:
        g['done'].setdefault(r, {'published': None})
    save(g)
    print(f"marked {len(a)-1} rows done; {len(g['done'])} total")
    sys.exit()

if a and a[0] == '--status':
    left = collections.Counter(p['country'] for p in P if str(p['row']) not in g['done'])
    tiers = collections.Counter((p['country'], p['tier']) for p in P if str(p['row']) not in g['done'])
    print(f"done {len(g['done'])} of {len(P)}   remaining per site: {dict(left)}")
    for c in ('uk', 'ie', 'ca', 'ftp'):
        print(f"  {c}: tier1 {tiers[(c,1)]}  tier2 {tiers[(c,2)]}  tier3 {tiers[(c,3)]}")
    sys.exit()

if a and a[0] == '--plan':
    c = a[1]
    rows = sorted([p for p in P if p['country'] == c], key=lambda p: p['prio'])
    for p in rows:
        mark = 'DONE ' if str(p['row']) in g['done'] else '     '
        print(f"{mark}#{p['prio']:<3} T{p['tier']} vol{p['vol']:>6}  {p['title'][:60]}")
        print(f"            -> {p['match']}")
    sys.exit()

n = int(a[0]) if a and a[0].isdigit() else 2
for c in ('uk', 'ie', 'ca', 'ftp'):
    todo = sorted([p for p in P if p['country'] == c and str(p['row']) not in g['done']],
                  key=lambda p: p['prio'])[:n]
    print(f"\n=== {c.upper()} ===")
    for p in todo:
        show(p)
