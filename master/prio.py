# -*- coding: utf-8 -*-
"""Rank every DAILY PLAN row by how directly it sells a course that exists on that site.

Tier 1  the article IS about something we sell a dedicated course for
Tier 2  the article is about the complaint process, answered by the complaint course
Tier 3  top-of-funnel or purely informational, no specific course to attach

Within a tier, rows are ordered by how cleanly they attach to a course, then by
search volume, then by keyword difficulty.
"""
import re, math, collections, openpyxl, os
import courses
import ftp_plan

D    = os.path.dirname(os.path.abspath(__file__))
XL   = os.path.join(D, 'MASTER-merged-plus-DAILY-PLAN.xlsx')
CMAP = {'Canada': 'ca', 'UK': 'uk', 'Ireland': 'ie'}

# topic -> (tier, family)
TOPIC_TIER = {
 'Course choice':          (1, 'course-choice'),
 'Duty of candour':        (1, 'candour'),
 'Remediation':            (1, 'remediation'),
 'Insight':                (1, 'insight'),
 'Reflective statement':   (1, 'reflection'),
 'Boundaries':             (1, 'boundaries'),
 'Records and data':       (1, 'records'),
 'Consent and capacity':   (1, 'consent'),
 'Medication':             (1, 'medication'),
 'CPD and competence':     (1, 'cpd'),
 'Standards and codes':    (1, 'standards'),
 'Registration and scope': (1, 'scope'),
 'Investigation letter':   (2, 'complaint'),
 'Patient complaint':      (2, 'complaint'),
 'Whole process':          (2, 'complaint'),
 'Referral triggers':      (2, 'complaint'),
 'Can I keep working':     (2, 'ftp'),
 'Entity page':            (3, 'complaint'),
 'Who decides':            (3, 'complaint'),
 'Hearing and tribunal':   (3, 'complaint'),
 'Sanctions and outcomes': (3, 'trust'),
 'Suspension':             (3, 'ftp'),
}

# family -> words that identify the right course in a catalogue
FAMILY_KEYS = {
 'course-choice': ['portfolio', 'revalidation', 'competence', 'reflection', 'reflective'],
 'candour':       ['candour', 'disclosure of harm', 'open disclosure'],
 'remediation':   ['remediation', 'not be repeated', 'no repeat', 'repeat errors', 'repeat misconduct'],
 'insight':       ['insight'],
 'reflection':    ['reflection', 'reflective'],
 'boundaries':    ['boundaries', 'boundary', 'social media', 'sexual'],
 'records':       ['documentation', 'record keeping', 'record-keeping', 'information governance', 'data protection', 'confidentiality', 'privacy'],
 'consent':       ['consent', 'chaperone', 'capacity', 'confidentiality', 'privacy', 'decision-making'],
 'medication':    ['medication', 'medicines', 'prescribing', 'controlled drugs'],
 'cpd':           ['portfolio', 'revalidation', 'appraisal', 'eportfolio', 'cpd', 'practice review', 'work-based', 'competence', 'supervision', 'reflective'],
 'standards':     ['professionalism', 'professional standards', 'standards', 'ethics', 'ethical'],
 'scope':         ['scope', 'return to practice', 'returning to practice', 'competence', 'delegation', 'accountability'],
 'complaint':     ['complaint', 'investigation', 'fitness to practise', 'respond'],
 'ftp':           ['fitness to practise'],
 'trust':         ['rebuilding trust', 'trust', 'remediation'],
}

PROF = {'nurse': 'nurses', 'nursing': 'nurses', 'nmc': 'nurses', 'nmbi': 'nurses',
        'cno': 'nurses', 'bccnm': 'nurses', 'midwife': 'nurses', 'midwives': 'nurses',
        'doctor': 'doctors', 'gmc': 'doctors', 'medical council': 'doctors',
        'cpso': 'doctors', 'cpsbc': 'doctors', 'physician': 'doctors',
        'pharmac': 'pharmac', 'psi': 'pharmac', 'gphc': 'pharmac', 'iiop': 'pharmac',
        'dentist': 'dent', 'dental': 'dent', 'gdc': 'dent',
        'hcpc': 'hcpc', 'coru': None, 'phecc': None}

# hand-checked corrections where token matching picks the wrong course
OVERRIDE = {
 ('uk', 58): 'Professionalism in Documentation for Healthcare Professionals',
 ('uk', 13): 'Professionalism and Professional Standards for Doctors',
 ('ie', 65): 'Reflection for Fitness to Practise',
 ('ie', 77): 'Professionalism for Healthcare Professionals',
 ('ie', 86): 'Probity for Healthcare Professionals',
 ('ie', 17): 'PSI ePortfolio: Evidence, Reflection and Review',
 ('ie', 29): 'Medical Council Practice Review and PDP',
 ('uk', 25): 'Preparing Your Appraisal and Revalidation Portfolio',
 ('ca', 45): 'Professional Standards Course for Regulated Health Professionals',
 ('ca', 66): 'Professional Standards Course for Regulated Health Professionals',
}

STOP = set("""a an and the for of in on to with your you or as at by is are be
course courses online cpd healthcare health care professional professionals
practitioners practice practise uk ireland canada irish canadian what how why
when who which it its their there this that from after before about into""".split())

def toks(s):
    return [w for w in re.findall(r"[a-z]+", (s or '').lower()) if w not in STOP and len(w) > 2]

_docs = [toks(t) for lst in courses.CAT.values() for t in lst]
_df   = collections.Counter(w for d in _docs for w in set(d))
_N    = len(_docs)
def idf(w): return math.log((_N + 1) / (_df.get(w, 0) + 1)) + 1

def pick(country, family, text):
    """Choose the best course for this family, preferring the right profession."""
    keys = FAMILY_KEYS.get(family, [])
    cands = [t for t in courses.CAT[country] if any(k in t.lower() for k in keys)]
    if not cands: cands = courses.CAT[country]
    low = (text or '').lower()
    want = next((v for k, v in PROF.items() if k in low and v), None)
    if want:
        narrowed = [t for t in cands if want in t.lower()]
        if narrowed: cands = narrowed
    else:
        # no profession named, or none matched: prefer the generic course over a
        # profession-specific one, so a doctors' row never lands on a PSI course
        marks = set(v for v in PROF.values() if v)
        generic = [t for t in cands if not any(m in t.lower() for m in marks)]
        if generic: cands = generic
    q = set(toks(text))
    best = (0.0, None)
    for t in cands:
        ct = set(toks(t))
        inter = q & ct
        s = (sum(idf(w) for w in inter) / (sum(idf(w) for w in ct) ** 0.5)) if inter else 0.0
        if s > best[0]: best = (round(s, 2), t)
    if best[0] < 0.5:
        # nothing matched on wording: fall back to the family's canonical course,
        # i.e. the first family keyword that names a course on this site
        for k in FAMILY_KEYS.get(family, []):
            hit = [t for t in cands if k in t.lower()] or [t for t in courses.CAT[country] if k in t.lower()]
            if hit: return (best[0], hit[0])
    return (best[0], best[1] or (cands[0] if cands else None))

def load():
    ws = openpyxl.load_workbook(XL, read_only=True)['DAILY PLAN']
    out = []
    for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True)):
        c = CMAP.get(r[2], r[2])
        topic = r[7]
        tier, family = TOPIC_TIER.get(topic, (3, 'complaint'))
        vol = r[5] if isinstance(r[5], (int, float)) else 60  # 'not measured'
        kd  = r[6] if isinstance(r[6], (int, float)) else 50
        score, match = pick(c, family, f"{topic} {r[4]} {r[3]}")
        if (c, i) in OVERRIDE: match = OVERRIDE[(c, i)]
        out.append({'row': i, 'day': r[0], 'country': c, 'title': r[3], 'kw': r[4],
                    'vol': vol, 'kd': kd, 'topic': topic, 'cta': r[8],
                    'tier': tier, 'family': family, 'score': score, 'match': match})
    out += ftp_plan.load()          # ftpethicscourses.co.uk, already ranked
    for c in ('uk', 'ie', 'ca'):
        rows = [p for p in out if p['country'] == c]
        rows.sort(key=lambda p: (p['tier'], -p['vol'], -p['score'], p['kd']))
        for n, p in enumerate(rows, 1): p['prio'] = n
    return out

if __name__ == '__main__':
    P = load()
    for c in ('uk', 'ie', 'ca'):
        rows = sorted([p for p in P if p['country'] == c], key=lambda p: p['prio'])
        print(f"\n######## {c.upper()}  tier1={sum(1 for p in rows if p['tier']==1)} "
              f"tier2={sum(1 for p in rows if p['tier']==2)} tier3={sum(1 for p in rows if p['tier']==3)}")
        for p in rows[:10]:
            print(f"  #{p['prio']:<2} T{p['tier']} m{p['score']:<5} vol{p['vol']:>6}  {p['title'][:56]}")
            print(f"           {p['topic']:<22} -> {p['match']}")
