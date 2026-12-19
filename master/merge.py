# -*- coding: utf-8 -*-
import sys,re,datetime
sys.path.insert(0,'/home/claude/net'); sys.path.insert(0,'/home/claude/pe')
import d_irr,d_ftps,d_ftp1,d_prob,d_ukhp,d_iehp,d_cahp
from titles_paired import PAIRS
from overrides import O
from collections import defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# ---------- merge 912 competitor posts ----------
posts=[]
for m in (d_irr,d_ftps,d_ftp1,d_prob,d_ukhp,d_iehp,d_cahp):
    for ln in m.D.strip().split("\n"):
        if ln.strip():
            t,s=ln.rsplit("|",1)
            posts.append({"t":t.strip(),"s":s.strip(),"site":m.SITE,"c":m.COUNTRY,
                "src":"Competitor network","url":"https://%s/%s/"%(m.SITE,s.strip())})
seen=set()
for t,s in list(PAIRS)+list(O.items()):
    if s in seen: continue
    seen.add(s)
    posts.append({"t":t,"s":s,"site":"probityandethics.com","c":"UK","src":"Probity sheet",
        "url":"https://www.probityandethics.com/%s/"%s})

# ---------- real keyword data (OpenSEO, 16 Dec 2026) ----------
REAL={
"UK":{"nmc revalidation":(27100,0),"nmc code":(18100,0),"duty of candour":(12100,24),
 "nmc registration":(40500,28),"gmc registration":(110000,3),"good medical practice":(1600,8),
 "fitness to practise":(1000,0),"gmc tribunal":(720,12),"gmc revalidation":(480,17),"hcpc cpd":(390,4),
 "nmc fitness to practise":(390,0),"nmc hearing":(390,0),"cpd courses for nurses":(320,12),
 "hcpc fitness to practise":(260,0),"nmc investigation":(260,0),"gmc investigation":(210,4),
 "nmc sanctions":(210,0),"professional boundaries in healthcare":(210,0),"nmc referral":(170,0),
 "hcpc standards of conduct":(110,14),"reflective statement":(110,4),"nmc record keeping":(90,9),
 "gmc warning":(70,0),"nmc suspension":(70,0),"insight course":(50,0)},
"Ireland":{"coru":(8100,8),"nmbi":(6600,1),"coru registration":(4400,0),"medical council":(2400,6),
 "nmbi registration":(2400,20),"medical council ireland":(1900,13),"iiop":(1600,2),"phecc":(1600,12),
 "psi registration":(1300,63),"dental council ireland":(1000,11),"professional competence scheme":(210,0),
 "hse national consent policy":(140,0),"nmbi code of professional conduct":(110,0),
 "advance healthcare directive ireland":(110,0),"coru cpd":(70,0),"psi code of conduct":(70,0),
 "nmbi scope of practice":(70,0),"coru code of professional conduct and ethics":(70,0)},
"Canada":{"cpso":(60500,1),"cno":(33100,11),"bccnm":(18100,15),"cpsbc":(9900,0),"cmto":(8100,8),
 "crpo":(8100,0),"rcdso":(8100,14),"ocswssw":(6600,23),"cdho":(5400,0),"phipa":(5400,22),
 "coto":(2900,15),"crna alberta":(1300,0),"icrc":(1300,56),"cno practice standards":(1000,0),
 "rhpa":(1000,11),"nurse practitioner ontario":(720,0),"cpso complaint":(390,3),
 "cco chiropractic":(390,11),"hparb":(320,0),"quality assurance program cno":(210,0),
 "cno learning plan":(170,0),"practice ready assessment":(140,9),"as of right ontario":(50,0)},
}

TOPIC=[("Entity page: the regulator itself",r"\bcoru\b|\bnmbi\b|\bcpso\b|\bcno\b|bccnm|cpsbc|crpo|rcdso|cdho|cmto|coto|ocswssw|\bcco\b|crna|iiop|phecc|dental-council|medical-council|psi-|\brhpa\b|phipa|hparb|\bicrc\b"),
("Standards and codes",r"standards|code-of-conduct|\bcode\b|principles|domains|good-medical-practice|guide-9th|practice-standards"),
("CPD, revalidation and competence",r"\bcpd\b|revalidation|competence|\bpcs\b|eportfolio|\baudit\b|renewal|proficiency|learning-plan|ce-points|pdap|\bqa\b"),
("The whole process, stage by stage",r"fitness-to-practise-process|fitness-to-practise-stages|investigation-process|investigation-guide|step-by-step|dealing-with|complaint-process|what-happens-after|concern-what-happens|complete-guide|uk-guide|how-gmc-regulates"),
("Remediation evidence",r"remediation|remediate|risk-of-repetition|preventing-recurrence|action-plan|root-cause"),
("Sanctions and outcomes",r"sanction|warning|undertaking|conditions-of-practice|conditions-practice|agreed-outcome|consent-order|caution|outcomes|closed-without|scerp"),
("Hearing and tribunal",r"what-happens-at|hearing|tribunal|inquiry|giving-evidence|witness"),
("Reflective statement",r"reflect"),("Insight",r"insight"),
("Boundaries",r"boundar|intimate|chaperone|dating-former"),
("Investigation letter, first response",r"investigation-letter|rule-7|rule-12|letter-from|first-48|first-30-days|first-steps|complaint-response|complaint-written-response|observations|30-day"),
("Records, data and confidentiality",r"record-keeping|\brecords\b|documentation|data-breach|confidentiality|snooping|unauthorised|inappropriate-access"),
("Dishonesty and probity",r"dishonesty|probity|fraud|false-statement|cv-dishonesty|theft|misleading-reference|undeclared|conflict|billing|financial"),
("Patient safety incident",r"never-event|pressure-ulcer|escalate|missed-diagnosis|missed-sepsis|neglect|patient-fall|handover|adverse-event|patient-safety|incident|inquest|negligence|psirf|safeguarding|transfusion"),
("Registration and scope",r"registration|scope|as-of-right|lapsed|indemnity|licence|declaring|self-refer|readmission|practice-ready|\bien\b|regulation-physician"),
("Can I keep working",r"can-i-work|can-you-work|working-during|stop-you-working|keep-working|work-during|working-while|return-to-work|returning-to"),
("Suspension, erasure, restoration",r"suspension|suspended|erasure|striking|struck|restoration|removal|exclusion"),
("Health, stress and substance",r"mental-health|health-assessment|health-pathway|alcohol|drink-driving|unfit|incapacity|\bstress\b|sick-leave|health-condition"),
("Consent and capacity",r"consent|capacity|montgomery|gillick|dnacpr|covert|advance-healthcare|\bhvt\b"),
("Medication and prescribing",r"prescrib|medication|dispensing|controlled-drug|\bpgd\b"),
("Patient complaint about you",r"patient-complained|patient-complaint|complaint-against|family-complaint|complained-to|why-do-patients-complain|online-review"),
("Who decides: case examiners, screening",r"case-examiner|investigating-committee|investigating-panel|screening|triage|provisional-enquir|registrar"),
("Employer stage: disciplinary and dismissal",r"disciplinary|dismissed|suspended-pending|final-written-warning|mhps|employer|do-not-book|privileges|internal-investigation|statement-for|iscas|phso"),
("Bullying, harassment, discrimination",r"bullying|harassment|racism|discriminat|temper|civility"),
("Sexual misconduct",r"sexual"),("Social media",r"social-media"),
("Conduct outside work",r"conduct-outside|conviction|police|arrested|shoplifting"),
("Interim orders",r"interim-order|\biot\b"),("Duty of candour",r"candour"),
("Course choice (conversion page)",r"course|training|workshop"),
("Referral triggers",r"referral|refer\b|reported|whistleblow|raising-concerns|grudge|malicious"),
]
def mt(p,t,s): return re.search(p,(t+" "+s).lower().replace(' ','-')) is not None

# replication score
rep={}
for n,p in TOPIC:
    h=[x for x in posts if mt(p,x["t"],x["s"])]
    rep[n]={"sites":len({x["site"] for x in h}),"posts":len(h),
            "countries":len({x["c"] for x in h})}
# real-volume score per topic+country
vol=defaultdict(lambda:{"v":0,"kd":None,"kw":""})
for c,d in REAL.items():
    for kw,(v,kd) in d.items():
        for n,p in TOPIC:
            if mt(p,kw,kw.replace(' ','-')):
                if v>vol[(n,c)]["v"]: vol[(n,c)]={"v":v,"kd":kd,"kw":kw}
                break
for x in posts:
    best=None
    for n,p in TOPIC:
        if mt(p,x["t"],x["s"]): best=n; break
    x["topic"]=best or "Other"
    r=rep.get(best,{"sites":0,"posts":0,"countries":0})
    vv=vol[(best,x["c"])]
    x["vol"]=vv["v"] or ""
    x["kd"]=vv["kd"] if vv["kd"] is not None else ""
    x["kw"]=vv["kw"]
    repscore=(r["sites"]/8)*40+(r["countries"]/3)*15
    volscore=min(vv["v"],30000)/30000*45 if vv["v"] else 0
    x["score"]=round(repscore+volscore)
posts.sort(key=lambda x:(-x["score"],x["topic"],x["c"]))
print("merged",len(posts),"posts")
import json; json.dump(posts,open('posts.json','w'))
json.dump({k:{"rep":rep[k]} for k in rep},open('rep.json','w'))
