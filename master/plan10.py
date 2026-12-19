# -*- coding: utf-8 -*-
import datetime, re, json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

VOL={ # real, OpenSEO 16 Dec 2026
"nmc revalidation":(27100,0),"nmc code":(18100,0),"duty of candour":(12100,24),"nmc registration":(40500,28),
"gmc registration":(110000,3),"good medical practice":(1600,8),"fitness to practise":(1000,0),"gmc tribunal":(720,12),
"gmc revalidation":(480,17),"hcpc cpd":(390,4),"nmc fitness to practise":(390,0),"nmc hearing":(390,0),
"cpd courses for nurses":(320,12),"hcpc fitness to practise":(260,0),"nmc investigation":(260,0),
"gmc investigation":(210,4),"nmc sanctions":(210,0),"professional boundaries in healthcare":(210,0),
"nmc referral":(170,0),"hcpc standards of conduct":(110,14),"reflective statement":(110,4),"nmc record keeping":(90,9),
"gmc warning":(70,0),"nmc suspension":(70,0),"insight course":(50,0),"gmc undertakings":(20,43),"nmc case examiners":(30,42),
"coru":(8100,8),"nmbi":(6600,1),"coru registration":(4400,0),"medical council ireland":(1900,13),"nmbi registration":(2400,20),
"iiop":(1600,2),"phecc":(1600,12),"psi registration":(1300,63),"dental council ireland":(1000,11),
"professional competence scheme":(210,0),"hse national consent policy":(140,0),"nmbi code of professional conduct":(110,0),
"advance healthcare directive ireland":(110,0),"coru cpd":(70,0),"psi code of conduct":(70,0),"nmbi scope of practice":(70,0),
"assisted decision making capacity act":(90,3),
"cpso":(60500,1),"cno":(33100,11),"bccnm":(18100,15),"cpsbc":(9900,0),"cmto":(8100,8),"crpo":(8100,0),"rcdso":(8100,14),
"ocswssw":(6600,23),"cdho":(5400,0),"phipa":(5400,22),"coto":(2900,15),"crna alberta":(1300,0),"icrc":(1300,56),
"cno practice standards":(1000,0),"rhpa":(1000,11),"nurse practitioner ontario":(720,0),"cpso complaint":(390,3),
"cco chiropractic":(390,11),"hparb":(320,0),"quality assurance program cno":(210,0),"cno learning plan":(170,0),
"practice ready assessment":(140,9),"as of right ontario":(50,0),"complaint against doctor ontario":(30,2)}

# template: (title pattern, topic, course CTA)
T=[("{R} Complaint Against You? What Happens From Letter to Decision","Whole process","Dealing With a Complaint"),
("{R} Investigation Letter Arrived? Your First 48 Hours","Investigation letter","Responding to Complaints"),
("Can You Keep Working While {T} Investigates You?","Can I keep working","Dealing With a Complaint"),
("Who Decides Your {R} Case, and What Should You Send Them?","Who decides","Responding to Complaints"),
("Can {T} Stop You Working Right Now? Interim Orders Explained","Interim orders","Fitness to Practise"),
("Your {R} Hearing: What Actually Happens on the Day","Hearing","Fitness to Practise"),
("What Sanction Could {T} Give You?","Sanctions","Fitness to Practise"),
("Suspended by {T}? What Happens at the Review","Suspension","Remediation"),
("Removed From the {R} Register? How Restoration Works","Erasure and restoration","Remediation"),
("Told You Lack Insight? What {T} Means by It","Insight","Insight"),
("What Remediation Evidence Does {T} Actually Accept?","Remediation","Remediation"),
("Writing a Reflective Statement {T} Will Believe","Reflective statement","Reflection"),
("{R} CPD Audit: What Counts as Evidence","CPD","Reflective Practice"),
("Which {R} Standard Does Your Case Engage?","Standards and codes","Professionalism"),
("Boundaries Allegation at {T}: Where the Line Sits","Boundaries","Professional Boundaries"),
("Honesty Questioned? How {T} Judges Probity Cases","Dishonesty and probity","Probity"),
("Record Keeping Concern at {T}? How to Put It Right","Records","Record Keeping"),
("A Social Media Post Reached {T}: What Happens Next","Social media","Social Media Professionalism"),
("Health Condition and Your {R} Registration: What to Declare","Health","Fitness to Practise"),
("Consent Complaint at {T}: When a Signed Form Is Not Enough","Consent","Consent and Confidentiality"),
("Medication Error Reported to {T}? What Follows","Medication","Medication Safety"),
("A Patient Complained About You to {T}: What Now","Patient complaint","Dealing With a Complaint"),
("Working Outside Your Scope: What {T} Counts as Too Far","Scope and registration","Professionalism"),
("Does a Course Satisfy {T}? What Panels Accept","Course choice","Ethics and Professionalism"),
("Referred to {T} by Your Employer: What to Do First","Referral triggers","Responding to Complaints"),
]
SITES=[
 ("UK site 1 — doctors","UK","UK-SITE-1.co.uk",[("GMC","the GMC"),("MPTS","the MPTS")]),
 ("UK site 2 — nurses and midwives","UK","UK-SITE-2.co.uk",[("NMC","the NMC")]),
 ("UK site 3 — allied health and other regulators","UK","uk.healthcarepractises.com",
     [("HCPC","the HCPC"),("GDC","the GDC"),("GPhC","the GPhC"),("GOC","the GOC"),("GOsC","the GOsC"),
      ("GCC","the GCC"),("Social Work England","Social Work England"),("SSSC","the SSSC")]),
 ("Ireland","Ireland","ie.healthcarepractises.com",
     [("Medical Council","the Medical Council"),("NMBI","NMBI"),("CORU","CORU"),("PSI","the PSI"),
      ("Dental Council","the Dental Council"),("PHECC","PHECC")]),
 ("Canada","Canada","ca.healthcarepractises.com",
     [("CPSO","the CPSO"),("CNO","the CNO"),("BCCNM","BCCNM"),("CPSBC","CPSBC"),("CRPO","the CRPO"),
      ("RCDSO","the RCDSO"),("CDHO","the CDHO"),("CMTO","the CMTO"),("COTO","COTO"),("OCSWSSW","the OCSWSSW")]),
]
KWMAP={"GMC":"gmc investigation","MPTS":"gmc tribunal","NMC":"nmc investigation","HCPC":"hcpc fitness to practise",
"GDC":"","GPhC":"","GOC":"","GOsC":"","GCC":"","Social Work England":"","SSSC":"",
"Medical Council":"medical council ireland","NMBI":"nmbi","CORU":"coru","PSI":"psi registration",
"Dental Council":"dental council ireland","PHECC":"phecc","CPSO":"cpso","CNO":"cno","BCCNM":"bccnm",
"CPSBC":"cpsbc","CRPO":"crpo","RCDSO":"rcdso","CDHO":"cdho","CMTO":"cmto","COTO":"coto","OCSWSSW":"ocswssw"}
def slug(t):
    x=re.sub(r"[^a-z0-9 ]","",t.lower()); return "/guides/"+"-".join(re.sub(r"\s+","-",x.strip()).split("-")[:7])+"/"

PER=40
plan={}
for label,country,host,regs in SITES:
    out=[]; i=0
    while len(out)<PER:
        tpl,topic,cta = T[i % len(T)]
        bare,art = regs[i % len(regs)]
        title = tpl.format(R=bare, T=art)
        kw = KWMAP.get(bare,"")
        v,kd = VOL.get(kw,(None,None))
        out.append({"site":label,"country":country,"host":host,"t":title,"topic":topic,"cta":cta,
                    "kw":kw or "(not measured)","v":v if v else "not measured","kd":kd if kd is not None else "—",
                    "url":"https://"+host+slug(title)})
        i+=1
    out.sort(key=lambda r: -(r["v"] if isinstance(r["v"],int) else 0))
    plan[label]=out

sched=[]; d=datetime.date(2026,12,17); day=0
while any(plan[k] for k in plan):
    while d.weekday()>=5: d+=datetime.timedelta(days=1)
    day+=1
    for label,_,_,_ in SITES:
        for _ in range(2):
            if plan[label]:
                r=plan[label].pop(0); r["day"]=day; r["date"]=d.isoformat(); sched.append(r)
    d+=datetime.timedelta(days=1)

wb=openpyxl.Workbook()
def sty(ws,w,hex="1F3864",h=34):
    H=PatternFill("solid",fgColor=hex); hf=Font(name="Arial",bold=True,color="FFFFFF",size=10)
    bd=Border(bottom=Side(style="thin",color="D8D8D8"))
    for c in ws[1]: c.fill=H; c.font=hf; c.alignment=Alignment(vertical="center",wrap_text=True)
    ws.row_dimensions[1].height=h
    for col,x in zip("ABCDEFGHIJK",w): ws.column_dimensions[col].width=x
    ws.freeze_panes="A2"
    for r in ws.iter_rows(min_row=2):
        for c in r: c.font=Font(name="Arial",size=10); c.border=bd; c.alignment=Alignment(vertical="top",wrap_text=True)

w0=wb.active; w0.title="ASSUMPTIONS - READ"
for r in [["I asked, you did not answer, so I assumed these. Change them and I rebuild.",""],
["Your two other UK domains","NOT SUPPLIED. The plan uses UK-SITE-1.co.uk and UK-SITE-2.co.uk as placeholders. Find and replace once you tell me the real ones."],
["UK split","By profession. Site 1 doctors (GMC, MPTS). Site 2 nurses and midwives (NMC). Site 3 allied health and the smaller regulators (HCPC, GDC, GPhC, GOC, GOsC, GCC, Social Work England, SSSC)."],
["Why that split","Your ranked competitor runs exactly this split across its own three UK sites: ftpcourses.co.uk is doctor-led, ftpcourse.co.uk is nurse-led, irrpractice.co.uk covers allied health and the small regulators. Without a split, six UK posts a day on one topic set cannibalise each other and the cluster starts to look like a doorway network."],
["Research depth","Cluster research. Research a topic once, write the UK, Ireland and Canada versions from it. At 10 posts a day, full statutory research on every post is not realistic."],
["",""],
["THE HONEST CAPACITY WARNING",""],
["The maths","10 posts a day x 5 weekdays = 50 a week, about 200 a month. At 2,000 words each that is 20,000 words a day."],
["What I can do","I can draft at this structure and depth, but not 10 finished 2,400-word researched posts per message. Expect 3 to 4 finished posts per batch from me. The plan is the schedule; the writing is the bottleneck."],
["Keyword reality","Only 26 UK keywords in my research returned measurable volume. Six UK posts a day works through that in under a week. After that you are writing for long-tail and AI-answer citations, not for measured volume. That is a legitimate strategy, but go in knowing it."],
["Rows marked 'not measured'","No volume from the tool. Below threshold, not proof of zero demand. Most of the smaller UK regulators (GDC, GPhC, GOC, GOsC, GCC) fall here."],
]: w0.append(r)
sty(w0,[40,110])

w1=wb.create_sheet("DAILY PLAN 10 a day")
w1.append(["Day","Date","Site","Country","Working title","Focus keyword","Searches","KD","Topic","Course card","Suggested URL"])
for r in sched:
    w1.append([r["day"],r["date"],r["site"],r["country"],r["t"],r["kw"],r["v"],r["kd"],r["topic"],r["cta"],r["url"]])
    f={"UK site 1 — doctors":"DCE3F0","UK site 2 — nurses and midwives":"E2ECF7","UK site 3 — allied health and other regulators":"EDF2F9",
       "Ireland":"EAE3F2","Canada":"DCE4F5"}[r["site"]]
    w1.cell(w1.max_row,3).fill=PatternFill("solid",fgColor=f)
    if isinstance(r["v"],int) and r["v"]>=5000: w1.cell(w1.max_row,7).font=Font(name="Arial",size=10,bold=True,color="1F6B3A")
sty(w1,[5,11,30,9,56,26,12,7,24,26,50])
w1.auto_filter.ref="A1:K%d"%w1.max_row

w2=wb.create_sheet("Site briefs")
w2.append(["Site","Country","Domain","Regulators it owns","Posts in this plan","Never write about"])
own={"UK site 1 — doctors":"GMC, MPTS","UK site 2 — nurses and midwives":"NMC only",
"UK site 3 — allied health and other regulators":"HCPC, GDC, GPhC, GOC, GOsC, GCC, Social Work England, SSSC",
"Ireland":"Medical Council, NMBI, CORU, PSI, Dental Council, PHECC","Canada":"CPSO, CNO, BCCNM, CPSBC, CRPO, RCDSO, CDHO, CMTO, COTO, OCSWSSW"}
never={"UK site 1 — doctors":"NMC, HCPC and the small regulators. Those belong to sites 2 and 3.",
"UK site 2 — nurses and midwives":"GMC and the allied health regulators.",
"UK site 3 — allied health and other regulators":"GMC and NMC as primary topics.",
"Ireland":"UK regulators.","Canada":"UK and Irish regulators."}
for label,country,host,_ in SITES:
    w2.append([label,country,host,own[label],sum(1 for r in sched if r["site"]==label),never[label]])
sty(w2,[30,9,26,56,11,56])
wb.save("/home/claude/master/DAILY-PLAN-10-a-day-5-sites.xlsx")
print("posts:",len(sched),"| days:",sched[-1]["day"])
from collections import Counter
for k,v in Counter(r["site"] for r in sched).items(): print(" ",k,v)
