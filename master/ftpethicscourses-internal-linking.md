# ftpethicscourses.co.uk — internal linking map

Fetched live from the site on 18 December 2026. Every path below was checked and
resolves. Courses are WooCommerce products served at `/cpd-courses/<slug>/`;
regulator hubs sit at the top level.

**Brand:** FTP Ethics Courses. This is a separate business from Healthcare
Practises. No article here mentions or links to healthcarepractises.com, and no
article there links here. Cross-linking would tie the two networks together in
search, which is the one thing you do not want.

---

## Which regulators this site blogs about

`uk.healthcarepractises.com` already targets **GMC, NMC and HCPC**. Two UK sites
chasing the same regulator keywords would compete with each other, so this site
takes the eight regulators that plan leaves alone.

| Regulator | Who it covers | Nation the rules apply in | Hub page |
|---|---|---|---|
| GDC | Dentists, dental team | UK-wide | `/gdc-remediation-courses/` |
| GPhC | Pharmacists, pharmacy technicians | Great Britain | `/gphc-remediation-courses/` |
| GOC | Optometrists, opticians | UK-wide | `/goc-remediation-courses/` |
| GOsC | Osteopaths | UK-wide | `/gosc-remediation-courses/` |
| GCC | Chiropractors | UK-wide | `/gcc-remediation-courses/` |
| PSNI | Pharmacists | Northern Ireland | `/psni-remediation-courses/` |
| Social Work England | Social workers | England only | `/social-work-england-remediation-courses/` |
| SSSC | Social service workers | Scotland only | `/sssc-remediation-courses/` |

The GMC, NMC and HCPC hubs and courses exist on this site and still sell. They
are simply off the blog plan.

**Nation matters for the content.** An SSSC article is for Scotland and a Social
Work England article is for England — they are different regulators with
different rules, and treating them as one is the mistake readers will spot
first. The same applies to GPhC and PSNI.

---

## The link shape for one article

Each post carries:

1. **One regulator hub link** — the reader's home base for that regulator.
2. **Three to five course cards**, in this order:
   - the two profession-specific courses for that regulator (standards, then ethics)
   - then the courses that match the article's actual topic
3. **One programme bundle** as the upsell. Three exist per regulator:
   - `<reg>-essentials-programme-5-courses`
   - `<reg>-remediation-programme-8-courses` — use this one after a complaint
   - `<reg>-complete-programme-13-courses`
4. **`/contact/`** in the ask block. Never prose in the href.
5. **`/cpd-requirements-by-regulator/`** whenever the article compares CPD rules.

### Profession pair per regulator

| Regulator | Card 1 | Card 2 |
|---|---|---|
| GDC | Professionalism and Professional Standards for Dentists and Dental Professionals | Ethics and Ethical Standards for Dentists and Dental Professionals |
| GPhC / PSNI | Professionalism and Professional Standards for Pharmacy Professionals | Ethics and Ethical Standards for Pharmacists |
| GOC | Professionalism and Professional Standards for Optometrists and Opticians | Ethics and Ethical Standards for Optometrists and Opticians |
| GOsC | Professionalism and Professional Standards for Osteopaths | Ethics and Ethical Standards for Osteopaths |
| GCC | Professionalism and Professional Standards for Chiropractors | Ethics and Ethical Standards for Chiropractors |
| SWE / SSSC | Professionalism and the Professional Standards for Social Workers | Ethics and Ethical Standards for Social Workers |

### Topic-matched courses

Pick by what the article is actually about:

| Article topic | Course to link |
|---|---|
| CPD, hours, evidence | Reflection for Healthcare Professionals |
| Reflective account, portfolio | Reflection for Healthcare Professionals |
| Complaint or investigation letter | How to Deal with a Complaint or Investigation |
| Avoiding a complaint | How to Avoid a Complaint or Investigation |
| Fitness to practise process | Fitness to Practise for Healthcare Professionals |
| Remediation, putting it right | Remediation for Healthcare Professionals |
| Repeat misconduct | How to Ensure a Similar Mistake or Misconduct Will Not Be Repeated in Future |
| Insight | Module on Insight for Healthcare Professionals |
| Record keeping, notes | Professionalism in Documentation for Healthcare Professionals |
| Confidentiality, data | Ensuring Confidentiality in Healthcare Practice |
| Consent, chaperone | Privacy, Consent, and Chaperone in Healthcare Practice |
| Boundaries | Professional Boundaries for Clinicians · Ethical Boundaries with Patients and Colleagues |
| Social media | Professionalism and Boundaries in Use of Social Media |
| Candour, open disclosure | Duty of Candour in Healthcare Practice |
| Honesty, money, probity | Probity for Healthcare Professionals · Financial Integrity for Healthcare Professionals |
| Prescribing, medicines | Prescribing Guidance and Standards for Healthcare Professionals |
| Competence, patient safety | Ensuring Clinical Competence and Patient Safety for Healthcare Professionals |
| Communication | Ensuring Effective Communication as Healthcare Professionals |
| Teamwork, raising concerns | Ensuring Teamwork and Collaboration for Healthcare Professionals |
| Dignity, discrimination | Ensuring Dignity and Non-Discrimination as Healthcare Professionals |
| After a sanction, rebuilding | Rebuilding Trust of Patients, Public, and Healthcare Regulators |

---

## Supporting pages

| Purpose | Path |
|---|---|
| Ask block / enquiry | `/contact/` |
| How the courses work | `/how-it-works/` |
| Certificate check | `/verify/` |
| Common questions | `/faq/` |
| About the provider | `/about/` |
| Blog index | `/blog/` |
| All courses | `/cpd-courses/` |
| All programmes | `/programmes/` |
| Remediation overview | `/remediation-courses/` |
| CPD rules compared | `/cpd-requirements-by-regulator/` |

---

## Link-audit note

`/blog/` and `/cpd-courses/` both report as broken in the WordPress link audit
because `url_to_postid` returns 0 for a posts page and a shop archive. Both
return HTTP 200. Treat them as expected false positives, the same way `/guides/`
behaves on uk.healthcarepractises.com.

---

## Keyword demand behind the plan

Real UK figures, pulled 18 December 2026. Two warnings worth keeping in mind:

- **`social work england registration` (6,600/month) and `sssc registration`
  (5,400/month) are navigational.** People typing those want the regulator's own
  login page. You will not outrank the regulator for its own front door, and the
  traffic would not convert anyway. The plan targets the problem-shaped variants
  instead — renewal due, CPD not logged, codes of practice.
- **`gdc registration` (1,600/month) has a keyword difficulty of 42** and is also
  mostly navigational, so it sits in the bottom tier rather than the top.

The topics that do carry real, winnable demand:

| Keyword | Monthly searches | Difficulty |
|---|---|---|
| sssc codes of practice | 2,900 | 2 |
| gphc revalidation | 1,600 | 13 |
| dental cpd | 1,300 | 13 |
| gphc standards for pharmacy professionals | 1,000 | 22 |
| pharmacy cpd | 590 | 2 |
| social work england standards | 320 | 24 |
| goc standards of practice | 260 | 8 |
| goc cpd | 260 | 1 |
| social work england cpd | 260 | 0 |
| gdc cpd requirements | 260 | 10 |
| gdc complaint | 170 | 41 |
| sssc cpl | 170 | 0 |
