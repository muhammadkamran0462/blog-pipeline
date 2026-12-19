# -*- coding: utf-8 -*-
import json,datetime,re
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
posts=json.load(open('posts.json'))

# (focus keyword, working title, topic, course CTA)
CA=[
("cpso","CPSO Complaint Against You? How the Process Runs to an ICRC Decision","Entity page","How to Deal with a Complaint or Investigation"),
("cno","CNO Complaint or Report? What the College of Nurses of Ontario Does Next","Entity page","How to Deal with a Complaint or Investigation"),
("bccnm","BCCNM Complaint? What BC Nurses Face Under the HPOA","Entity page","How to Deal with a Complaint or Investigation"),
("cpsbc","CPSBC Complaint? How BC Physicians Should Respond","Entity page","How to Deal with a Complaint or Investigation"),
("crpo","CRPO Complaint? A Psychotherapist's Plan Before the ICRC Decides","Entity page","How to Deal with a Complaint or Investigation"),
("rcdso","RCDSO Complaint? What Ontario Dentists Must Send and When","Entity page","How to Deal with a Complaint or Investigation"),
("cmto","CMTO Complaint? What Ontario RMTs Should Do in the First 30 Days","Entity page","How to Deal with a Complaint or Investigation"),
("cdho","CDHO Complaint? What Ontario Dental Hygienists Do Next","Entity page","How to Deal with a Complaint or Investigation"),
("ocswssw","OCSWSSW Complaint? Answering the College as a Social Worker","Entity page","Ethics and Professionalism"),
("coto","COTO Complaint? What Ontario OTs Should Do After the Notice","Entity page","How to Deal with a Complaint or Investigation"),
("crna alberta","CRNA Complaint in Alberta? What Nurses Can Expect","Entity page","How to Deal with a Complaint or Investigation"),
("cco chiropractic","CCO Complaint? What Ontario Chiropractors Face After a Letter","Entity page","Ethics and Professionalism"),
("phipa","PHIPA Breach Flagged by an Audit? What Happens to You","Records and data","Ensuring Confidentiality"),
("rhpa","RHPA Explained: What the Act Actually Requires of You","Standards and codes","Ethics and Professionalism"),
("icrc","ICRC Decision Coming? What the Committee Can and Cannot Do","Who decides","How to Deal with a Complaint or Investigation"),
("hparb","HPARB Review of an ICRC Decision: Should You Ask?","Sanctions and outcomes","How to Deal with a Complaint or Investigation"),
("cno practice standards","CNO Practice Standards: Which One Does Your Case Engage?","Standards and codes","Professionalism for Healthcare Professionals"),
("quality assurance program cno","Selected for the CNO QA Program? What Assessors Look For","CPD and competence","Ethics and Professionalism"),
("cno learning plan","CNO Learning Plan: Two Goals That Pass Review","CPD and competence","Module on Reflection"),
("practice ready assessment","Practice-Ready Assessment: The 12-Week Route to a Licence","Registration and scope","Ethics and Professionalism"),
("as of right ontario","As of Right in Ontario: Do You Qualify, and for How Long?","Registration and scope","Ethics and Professionalism"),
("nurse practitioner ontario","Nurse Practitioner in Ontario: The 2026 Registration Rules","Registration and scope","Ethics and Professionalism"),
("cpso complaint","CPSO Complaint Response: What the ICRC Reads First","Investigation letter","How to Deal with a Complaint or Investigation"),
("complaint against doctor ontario","A Patient Complained About You in Ontario: What Happens Now","Patient complaint","How to Deal with a Complaint or Investigation"),
("scerp","Given a SCERP? What It Means and What You Must Complete","Sanctions and outcomes","Module on Remediation"),
("college complaint process ontario","College Complaint in Ontario: Every Stage, Start to Finish","Whole process","How to Deal with a Complaint or Investigation"),
("remediation plan canada","Remediation Plan Your College Can Actually Check","Remediation","Module on Remediation"),
("demonstrating insight college","Told You Lack Insight? What Canadian Panels Want to See","Insight","Module on Insight"),
("reflective writing college canada","Writing a Reflection the College Will Believe","Reflective statement","Module on Reflection"),
("college investigation can i work","Can You Keep Working While Your College Investigates?","Can I keep working","How to Deal with a Complaint or Investigation"),
]
UK=[
("nmc revalidation","NMC Revalidation 2027: Every Requirement and the Dates","CPD and competence","Fitness to Practise"),
("nmc code","Which NMC Code Standard Does Your Case Engage?","Standards and codes","NMC Code"),
("duty of candour","Duty of Candour: What You Must Say When Care Goes Wrong","Duty of candour","Duty of Candour Training"),
("nmc registration","NMC Registration About to Lapse? How to Save It","Registration and scope","Fitness to Practise"),
("good medical practice","Good Medical Practice 2024: The Four Domains, Plainly","Standards and codes","Good Medical Practice"),
("fitness to practise","What Fitness to Practise Actually Means for Your Registration","Whole process","Fitness to Practise"),
("gmc tribunal","Facing an MPTS Tribunal? The Three Stages Explained","Hearing and tribunal","Fitness to Practise"),
("hcpc cpd","HCPC CPD Audit: Selected? What Counts as Evidence","CPD and competence","Reflective Practice"),
("nmc hearing","Your NMC Hearing: What Happens on the Day","Hearing and tribunal","Fitness to Practise"),
("nmc investigation","NMC Investigation Letter Arrived? Your First 48 Hours","Investigation letter","Responding to Complaints"),
("gmc investigation","GMC Investigation Opened? What Happens and When","Whole process","Fitness to Practise"),
("nmc sanctions","What Sanction Could the NMC Give You?","Sanctions and outcomes","Fitness to Practise"),
("professional boundaries in healthcare","Boundaries Allegation From a Patient or Colleague? What Follows","Boundaries","Professional Boundaries"),
("reflective statement","Writing a Reflective Statement a Panel Will Believe","Reflective statement","Reflective Practice"),
("nmc record keeping","Record Keeping Concern at the NMC? How to Put It Right","Records and data","Record Keeping"),
("cpd courses for nurses","Which CPD Courses Actually Count for NMC Revalidation?","Course choice","Reflective Practice"),
("gmc warning","Issued a GMC Warning? What It Means for Your Career","Sanctions and outcomes","Professionalism"),
("nmc suspension","Suspended by the NMC? What Happens at Review","Suspension","Remediation"),
("hcpc standards of conduct","HCPC Standards of Conduct: Which One Is Your Case About?","Standards and codes","HCPC Ethics"),
("gmc revalidation","GMC Revalidation With an Open Concern: What Changes","CPD and competence","Fitness to Practise"),
("nmc referral","Referred to the NMC by Your Employer? What to Do Now","Referral triggers","Responding to Complaints"),
("insight course","Told You Lack Insight? What a Course Can and Cannot Fix","Insight","Insight"),
("gmc undertakings","Offered GMC Undertakings? Accept or Go to Tribunal","Sanctions and outcomes","Fitness to Practise"),
("nmc case examiners","NMC Case Examiners: What They Decide and What to Send","Who decides","Responding to Complaints"),
("hcpc fitness to practise","HCPC Fitness to Practise: One Process, 15 Professions","Whole process","HCPC Ethics"),
("professional boundaries nursing","Boundaries for Nurses: Where the NMC Draws the Line","Boundaries","Professional Boundaries"),
("gmc rule 7 letter","GMC Rule 7 Letter: How to Respond Inside 28 Days","Investigation letter","Responding to Complaints"),
("remediation portfolio uk","Building a Remediation Portfolio That Convinces Case Examiners","Remediation","Remediation"),
("can i work during investigation uk","Can You Keep Working While the NMC or GMC Investigates?","Can I keep working","Fitness to Practise"),
("struck off nmc","Struck Off by the NMC? Restoration After Five Years","Suspension","Remediation"),
]
IE=[
("coru","CORU Complaint? What Happens After the Letter Reaches You","Entity page","Fitness to Practise Ireland"),
("nmbi","NMBI Complaint? How It Moves From Letter to Board","Entity page","Fitness to Practise Ireland"),
("coru registration","CORU Registration: Renewal, Lapses and Getting Back On","Registration and scope","CPD Portfolio"),
("medical council ireland","Medical Council Complaint? The Process Since May 2025","Entity page","Dealing With a Complaint"),
("nmbi registration","NMBI Registration: Renewal, Scope and What Trips People Up","Registration and scope","Fitness to Practise Ireland"),
("iiop","IIOP ePortfolio: What Pharmacists Must Actually Submit","CPD and competence","CPD Portfolio"),
("phecc","PHECC CPC: Case Study, Reflection and the Portfolio","CPD and competence","CPD Portfolio"),
("dental council ireland","Dental Council Complaint? What Dentists Face Next","Entity page","Dealing With a Complaint"),
("psi registration","PSI Registration and ePortfolio Review: Who Must Submit","Registration and scope","CPD Portfolio"),
("professional competence scheme","Professional Competence Scheme: Which One Do You Join?","CPD and competence","CPD Portfolio"),
("nmbi code of professional conduct","Which NMBI Code Principle Does Your Case Engage?","Standards and codes","Ethics for Nurses"),
("coru code of professional conduct and ethics","CORU Code of Conduct and Ethics: What It Asks of You","Standards and codes","Ethics for Health Professionals"),
("psi code of conduct","PSI Code of Conduct: The Seven Principles Applied","Standards and codes","Ethics for Pharmacists"),
("hse national consent policy","HSE National Consent Policy: Getting Consent Right","Consent and capacity","Consent and Confidentiality"),
("assisted decision making capacity act","Assisted Decision-Making Act: What Clinicians Must Do Now","Consent and capacity","Consent and Confidentiality"),
("advance healthcare directive ireland","Advance Healthcare Directive: What the Clinician Must Do","Consent and capacity","Consent and Confidentiality"),
("nmbi scope of practice","Working Outside Your Scope? What NMBI Expects","Registration and scope","Fitness to Practise Ireland"),
("coru cpd","CORU CPD Audit: Deadlines, Deferrals and Non-Compliance","CPD and competence","CPD Portfolio"),
("preliminary proceedings committee","The PPC Is Reviewing Your Case: What to Send","Who decides","Insight"),
("fitness to practise inquiry ireland","Is Your Fitness to Practise Inquiry Public or Private?","Hearing and tribunal","Fitness to Practise Ireland"),
("medical council reflective statement","Medical Council Reflective Statement: What to Include","Reflective statement","Reflection"),
("undertakings consent to censure","Offered Undertakings or Consent to Censure? What It Means","Sanctions and outcomes","Remediation"),
("ceo screening medical council","The CEO Screening Stage: What Happens First","Who decides","Dealing With a Complaint"),
("communication complaint ireland","One in Three Complaints Is About Communication, Not Care","Patient complaint","Communication"),
("professional misconduct ireland","Professional Misconduct in Ireland: How It Is Judged","Standards and codes","Ethics for Health Professionals"),
("open disclosure ireland","Open Disclosure: What You Must Tell a Patient After Harm","Duty of candour","Open Disclosure"),
("nurse medication error ireland","Medication Error as a Nurse in Ireland: When NMBI Steps In","Medication","Medication Safety"),
("coru social worker complaint","CORU Social Worker Complaint: Answering the PPC","Patient complaint","Ethics for Health Professionals"),
("probity course ireland","Honesty Questioned in Ireland? What a Probity Course Does","Course choice","Probity"),
("restoration to register ireland","Registration Cancelled in Ireland? How Restoration Works","Suspension","Remediation"),
]

VOL={
"UK":{"nmc revalidation":(27100,0),"nmc code":(18100,0),"duty of candour":(12100,24),
 "nmc registration":(40500,28),"good medical practice":(1600,8),"fitness to practise":(1000,0),
 "gmc tribunal":(720,12),"gmc revalidation":(480,17),"hcpc cpd":(390,4),"nmc hearing":(390,0),
 "cpd courses for nurses":(320,12),"hcpc fitness to practise":(260,0),"nmc investigation":(260,0),
 "gmc investigation":(210,4),"nmc sanctions":(210,0),"professional boundaries in healthcare":(210,0),
 "nmc referral":(170,0),"hcpc standards of conduct":(110,14),"reflective statement":(110,4),
 "nmc record keeping":(90,9),"gmc warning":(70,0),"nmc suspension":(70,0),"insight course":(50,0),
 "gmc undertakings":(20,43),"nmc case examiners":(30,42),"professional boundaries nursing":(40,4)},
"Ireland":{"coru":(8100,8),"nmbi":(6600,1),"coru registration":(4400,0),"medical council ireland":(1900,13),
 "nmbi registration":(2400,20),"iiop":(1600,2),"phecc":(1600,12),"psi registration":(1300,63),
 "dental council ireland":(1000,11),"professional competence scheme":(210,0),
 "hse national consent policy":(140,0),"nmbi code of professional conduct":(110,0),
 "advance healthcare directive ireland":(110,0),"coru cpd":(70,0),"psi code of conduct":(70,0),
 "nmbi scope of practice":(70,0),"coru code of professional conduct and ethics":(70,0),
 "assisted decision making capacity act":(90,3),"open disclosure ireland":(10,None)},
"Canada":{"cpso":(60500,1),"cno":(33100,11),"bccnm":(18100,15),"cpsbc":(9900,0),"cmto":(8100,8),
 "crpo":(8100,0),"rcdso":(8100,14),"ocswssw":(6600,23),"cdho":(5400,0),"phipa":(5400,22),
 "coto":(2900,15),"crna alberta":(1300,0),"icrc":(1300,56),"cno practice standards":(1000,0),
 "rhpa":(1000,11),"nurse practitioner ontario":(720,0),"cpso complaint":(390,3),
 "cco chiropractic":(390,11),"hparb":(320,0),"quality assurance program cno":(210,0),
 "cno learning plan":(170,0),"practice ready assessment":(140,9),"as of right ontario":(50,0),
 "complaint against doctor ontario":(30,2)},
}
HOST={"UK":"uk.healthcarepractises.com","Ireland":"ie.healthcarepractises.com","Canada":"ca.healthcarepractises.com"}
def slug(t):
    x=re.sub(r"[^a-z0-9 ]","",t.lower()); x=re.sub(r"\s+","-",x.strip())
    return "/guides/"+"-".join(x.split("-")[:7])+"/"

plan=[]
for c,rows in (("Canada",CA),("UK",UK),("Ireland",IE)):
    for kw,title,topic,cta in rows:
        v,kd=VOL[c].get(kw,(None,None))
        plan.append({"c":c,"kw":kw,"t":title,"topic":topic,"cta":cta,
                     "v":v if v else "not measured","kd":kd if kd is not None else "—",
                     "url":"https://"+HOST[c]+slug(title)})
# order: by real volume desc within country, countries interleaved Canada/UK/Ireland
def key(r): return -(r["v"] if isinstance(r["v"],int) else 0)
byc={c:sorted([p for p in plan if p["c"]==c],key=key) for c in ("Canada","UK","Ireland")}
sched=[]
start=datetime.date(2026,12,17)
d=start; day=0
i=0
while any(byc[c] for c in byc):
    while d.weekday()>=5: d+=datetime.timedelta(days=1)
    day+=1
    for c in ("Canada","UK","Ireland"):
        if byc[c]:
            r=byc[c].pop(0); r["day"]=day; r["date"]=d.isoformat(); sched.append(r)
    d+=datetime.timedelta(days=1)

wb=openpyxl.Workbook()
CC={"UK":"1F3864","Ireland":"2E1B4D","Canada":"12296C"}
def sty(ws,w,hex="1F3864",h=34):
    H=PatternFill("solid",fgColor=hex); hf=Font(name="Arial",bold=True,color="FFFFFF",size=10)
    bd=Border(bottom=Side(style="thin",color="D8D8D8"))
    for c in ws[1]: c.fill=H; c.font=hf; c.alignment=Alignment(vertical="center",wrap_text=True)
    ws.row_dimensions[1].height=h
    for col,x in zip("ABCDEFGHIJK",w): ws.column_dimensions[col].width=x
    ws.freeze_panes="A2"
    for r in ws.iter_rows(min_row=2):
        for c in r: c.font=Font(name="Arial",size=10); c.border=bd; c.alignment=Alignment(vertical="top",wrap_text=True)

w0=wb.active; w0.title="DAILY PLAN"
w0.append(["Day","Date","Country","Working title (problem-shaped)","Focus keyword","Monthly searches","Difficulty","Topic","Course card CTA","Suggested URL"])
for r in sched:
    w0.append([r["day"],r["date"],r["c"],r["t"],r["kw"],r["v"],r["kd"],r["topic"],r["cta"],r["url"]])
    cell=w0.cell(w0.max_row,3); cell.fill=PatternFill("solid",fgColor={"UK":"DCE3F0","Ireland":"EAE3F2","Canada":"DCE4F5"}[r["c"]])
    if isinstance(r["v"],int) and r["v"]>=5000: w0.cell(w0.max_row,6).font=Font(name="Arial",size=10,bold=True,color="1F6B3A")
sty(w0,[5,11,9,58,32,13,10,28,30,54])
w0.auto_filter.ref="A1:J%d"%w0.max_row

w1=wb.create_sheet("MASTER merged 893")
w1.append(["#","Demand score","Competitor H1","Source sheet","Site","Country","Topic","Best keyword for this topic","Monthly searches","Difficulty","URL"])
for i,p in enumerate(posts,1):
    w1.append([i,p["score"],p["t"],p["src"],p["site"],p["c"],p["topic"],p["kw"],p["vol"],p["kd"],p["url"]])
    if p["score"]>=60: w1.cell(w1.max_row,2).fill=PatternFill("solid",fgColor="C6E0B4")
    elif p["score"]>=40: w1.cell(w1.max_row,2).fill=PatternFill("solid",fgColor="FFE699")
sty(w1,[5,10,64,17,24,9,28,28,11,9,50])
w1.auto_filter.ref="A1:K%d"%w1.max_row

w2=wb.create_sheet("How to use this")
for r in [["Step","What to do"],
 ["1","Work the DAILY PLAN tab top to bottom. Three posts a day, one per country, weekdays only. 90 posts over 30 working days."],
 ["2","Canada comes first every day on purpose. Those keywords carry the biggest volume at the lowest difficulty, and the competitor network has only 68 Canadian posts."],
 ["3","Green numbers in the searches column are 5,000+ a month. Do not skip those rows."],
 ["4","Every post gets 1 hero image and 3 to 4 course cards. The course card column names the primary one; pick 2 or 3 more that fit the same situation."],
 ["5","Titles are already problem-shaped. Keep them that way. Change the wording, not the shape."],
 ["6","MASTER merged 893 is your reference, not your to-do list. It is every competitor post from both sheets, scored. Use it to check an angle has been proven before you write something off-plan."],
 ["",""],
 ["Honest limits",""],
 ["Volume data","Pulled 16 Dec 2026 from OpenSEO / DataForSEO. National monthly averages. It does not tell you how many of those searchers buy."],
 ["Not measured","Rows marked 'not measured' returned no volume. That is below the tool threshold, not proof of zero demand. Several are 2026 rule changes that may grow."],
 ["Navigational traffic","Some big numbers (cpso 60,500, gmc registration 110,000) are mostly people trying to reach the regulator's own site. Worth targeting, but expect lower conversion than the volume implies."],
 ["No Search Console","None of this is your own data. Connecting Search Console would show what you already rank for."],
 ["Day 31 onward","This plan covers 90 posts. The next 90 come from the MASTER tab, highest demand score first, filtered to gaps."],
 ]: w2.append(r)
sty(w2,[16,122])
wb.save("/home/claude/master/MASTER-merged-plus-DAILY-PLAN.xlsx")
print("rows in plan:",len(sched),"| days:",sched[-1]["day"])
for c in ("Canada","UK","Ireland"): print(" ",c,sum(1 for r in sched if r["c"]==c))
