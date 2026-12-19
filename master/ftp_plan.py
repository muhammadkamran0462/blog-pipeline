# -*- coding: utf-8 -*-
"""Plan rows for ftpethicscourses.co.uk (site code 'ftp').

Deliberately NO GMC / NMC / HCPC topics: uk.healthcarepractises.com already owns
those, and two UK sites chasing the same regulator keywords would cannibalise each
other. This site takes the regulators that plan leaves alone — GDC, GPhC, GOC,
GOsC, GCC, Social Work England and SSSC.

Volume and KD are real figures pulled from the keyword tool for the UK market
(location 2826) on 18 Dec 2026, not estimates. Where the tool reported no
measurable volume the row carries vol=0 and sits low on purpose.

Rows are numbered from 1000 so they can never collide with the xlsx DAILY PLAN
rows (0-89) in progress.json.

Courses are served at /cpd-courses/<slug>/ on this site.
"""

# row, tier, title, focus keyword, volume, KD, topic, course card
ROWS = [
 # ---- tier 1: the article IS a course we sell -------------------------------
 (1000, 1, "Which SSSC Code of Practice Does Your Case Engage?",
  "sssc codes of practice", 2900, 2, "Standards and codes",
  "Professionalism and the Professional Standards for Social Workers"),
 (1001, 1, "GPhC Revalidation Due and Short on Records? What Actually Counts",
  "gphc revalidation", 1600, 13, "CPD and competence",
  "Professionalism and Professional Standards for Pharmacy Professionals"),
 (1002, 1, "Dental CPD Hours Short Before Your Cycle Ends? What Counts",
  "dental cpd", 1300, 13, "CPD and competence",
  "Professionalism and Professional Standards for Dentists and Dental Professionals"),
 (1003, 1, "The GPhC Standards: Which One Is Your Concern Actually About?",
  "gphc standards for pharmacy professionals", 1000, 22, "Standards and codes",
  "Professionalism and Professional Standards for Pharmacy Professionals"),
 (1004, 1, "Pharmacy CPD That Survives a GPhC Record Review",
  "pharmacy cpd", 590, 2, "CPD and competence",
  "Reflection for Healthcare Professionals"),
 (1005, 1, "Social Work England Professional Standards: Which One Is in Question?",
  "social work england standards", 320, 24, "Standards and codes",
  "Professionalism and the Professional Standards for Social Workers"),
 (1006, 1, "GOC Standards of Practice: Where Optometrists Get Caught Out",
  "goc standards of practice", 260, 8, "Standards and codes",
  "Professionalism and Professional Standards for Optometrists and Opticians"),
 (1007, 1, "Social Work England CPD: How Much, and What They Accept",
  "social work england cpd", 260, 0, "CPD and competence",
  "Reflection for Healthcare Professionals"),
 (1008, 1, "GDC Enhanced CPD: Hours, Verifiable Evidence and the Deadline",
  "gdc cpd requirements", 260, 10, "CPD and competence",
  "Professionalism and Professional Standards for Dentists and Dental Professionals"),
 (1009, 1, "GOC CPD Cycle: What Counts, and What the GOC Rejects",
  "goc cpd", 260, 1, "CPD and competence",
  "Professionalism and Professional Standards for Optometrists and Opticians"),
 (1010, 1, "SSSC Post-Registration Learning: Hours, Proof and Deadlines",
  "sssc cpl", 170, 0, "CPD and competence",
  "Reflection for Healthcare Professionals"),
 (1011, 1, "Optometry CPD Short Before Renewal? What You Can Still Log",
  "optometry cpd", 140, 0, "CPD and competence",
  "Professionalism and Professional Standards for Optometrists and Opticians"),
 (1012, 1, "Social Work England Renewal Due and Your CPD Is Not Logged?",
  "social work england renewal", 140, 0, "Registration and scope",
  "Professionalism and the Professional Standards for Social Workers"),
 (1013, 1, "Pharmacy Professional Standards: The Ones Complaints Turn On",
  "pharmacy professional standards", 110, 10, "Standards and codes",
  "Ethics and Ethical Standards for Pharmacists"),
 (1014, 1, "Social Work CPD That Stands Up to Scrutiny",
  "social work cpd", 110, 0, "CPD and competence",
  "Reflection for Healthcare Professionals"),
 (1015, 1, "Standards for the Dental Team: The Nine Principles, Plainly",
  "standards for the dental team", 90, 6, "Standards and codes",
  "Ethics and Ethical Standards for Dentists and Dental Professionals"),
 (1016, 1, "Writing a Social Work Reflective Account a Panel Will Believe",
  "reflective practice social work", 90, 0, "Reflective statement",
  "Reflection for Healthcare Professionals"),
 (1017, 1, "Duty of Candour in Dentistry: What You Must Tell the Patient",
  "duty of candour dental", 40, 50, "Duty of candour",
  "Duty of Candour in Healthcare Practice"),
 (1018, 1, "Professional Boundaries in Social Work: Where the Line Sits",
  "professional boundaries social work", 40, 0, "Boundaries",
  "Professional Boundaries for Clinicians"),
 (1019, 1, "Chiropractic CPD and the GCC Code: What You Must Record",
  "chiropractor cpd", 30, 50, "CPD and competence",
  "Professionalism and Professional Standards for Chiropractors"),
 (1020, 1, "Pharmacist Revalidation: The Records and the Peer Discussion",
  "revalidation pharmacist", 30, 0, "CPD and competence",
  "Professionalism and Professional Standards for Pharmacy Professionals"),
 (1021, 1, "Dental Record Keeping Concern Raised? How to Put It Right",
  "record keeping dental", 20, 33, "Records and data",
  "Professionalism in Documentation for Healthcare Professionals"),
 (1022, 1, "The GCC Code of Practice: What Chiropractors Are Judged Against",
  "gcc code of practice", 10, 50, "Standards and codes",
  "Ethics and Ethical Standards for Chiropractors"),
 (1023, 1, "Osteopathic Practice Standards: The Four Themes Explained",
  "osteopathic practice standards", 0, 0, "Standards and codes",
  "Professionalism and Professional Standards for Osteopaths"),
 # ---- tier 2: the complaint / fitness-to-practise process -------------------
 (1024, 2, "GDC Complaint About Your Dentistry? Your First 28 Days",
  "gdc complaint", 170, 41, "Patient complaint",
  "How to Deal with a Complaint or Investigation"),
 (1025, 2, "GDC Fitness to Practise: The Stages, and What Ends Most Cases",
  "gdc fitness to practise", 110, 0, "Whole process",
  "Fitness to Practise for Healthcare Professionals"),
 (1026, 2, "GDC Investigation Opened? What the Case Examiners Decide",
  "gdc investigation", 40, 42, "Investigation letter",
  "How to Deal with a Complaint or Investigation"),
 (1027, 2, "Social Work England Fitness to Practise: What Happens Next",
  "social work england fitness to practise", 10, 39, "Whole process",
  "Fitness to Practise for Healthcare Professionals"),
 (1028, 2, "GPhC Fitness to Practise: From Concern to Committee",
  "gphc fitness to practise", 0, 0, "Whole process",
  "Fitness to Practise for Healthcare Professionals"),
 # ---- tier 3: top of funnel / mostly navigational demand -------------------
 (1029, 3, "GDC Registration Lapsed or at Risk? Restoration Explained",
  "gdc registration", 1600, 42, "Registration and scope",
  "Fitness to Practise for Healthcare Professionals"),
]


def load():
    """Return rows in the shape prio.load() produces, already ranked."""
    out = []
    for n, (row, tier, title, kw, vol, kd, topic, course) in enumerate(ROWS, 1):
        out.append({'row': row, 'day': None, 'country': 'ftp', 'title': title,
                    'kw': kw, 'vol': vol, 'kd': kd, 'topic': topic, 'cta': None,
                    'tier': tier, 'family': None, 'score': 1.0,
                    'match': course, 'prio': n})
    return out
