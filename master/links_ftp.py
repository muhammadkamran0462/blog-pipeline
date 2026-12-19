# -*- coding: utf-8 -*-
"""Internal linking map for ftpethicscourses.co.uk.

Fetched live from the site on 18 Dec 2026. Every path here is confirmed to exist.
Courses are products served at /cpd-courses/<slug>/; regulator hubs are top-level
pages. Never link from this site to the healthcarepractises.com network, or back:
they are separate brands.

Linking shape for one article:
  1 regulator hub  +  3-5 course cards  +  1 programme bundle (the upsell)
  + /contact/ for the ask block, and /cpd-requirements-by-regulator/ where CPD
    rules are being compared.
"""

HOME = "https://ftpethicscourses.co.uk"

# regulator -> (hub page, essentials bundle, remediation bundle, complete bundle)
REGULATOR = {
 'GDC':  ('/gdc-remediation-courses/',  'gdc-essentials-programme-5-courses',  'gdc-remediation-programme-8-courses',  'gdc-complete-programme-13-courses'),
 'GPhC': ('/gphc-remediation-courses/', 'gphc-essentials-programme-5-courses', 'gphc-remediation-programme-8-courses', 'gphc-complete-programme-13-courses'),
 'GOC':  ('/goc-remediation-courses/',  'goc-essentials-programme-5-courses',  'goc-remediation-programme-8-courses',  'goc-complete-programme-13-courses'),
 'GOsC': ('/gosc-remediation-courses/', 'gosc-essentials-programme-5-courses', 'gosc-remediation-programme-8-courses', 'gosc-complete-programme-13-courses'),
 'GCC':  ('/gcc-remediation-courses/',  'gcc-essentials-programme-5-courses',  'gcc-remediation-programme-8-courses',  'gcc-complete-programme-13-courses'),
 'PSNI': ('/psni-remediation-courses/', 'psni-essentials-programme-5-courses', 'psni-remediation-programme-8-courses', 'psni-complete-programme-13-courses'),
 'SWE':  ('/social-work-england-remediation-courses/', 'swe-essentials-programme-5-courses', 'swe-remediation-programme-8-courses', 'swe-complete-programme-13-courses'),
 'SSSC': ('/sssc-remediation-courses/', 'sssc-essentials-programme-5-courses', 'sssc-remediation-programme-8-courses', 'sssc-complete-programme-13-courses'),
 # present on the site but RESERVED for uk.healthcarepractises.com — do not blog about these here
 'GMC':  ('/gmc-remediation-courses/',  'gmc-essentials-programme-5-courses',  'gmc-remediation-programme-8-courses',  'gmc-complete-programme-13-courses'),
 'NMC':  ('/nmc-remediation-courses/',  'nmc-essentials-programme-5-courses',  'nmc-remediation-programme-8-courses',  'nmc-complete-programme-13-courses'),
 'HCPC': ('/hcpc-remediation-courses/', 'hcpc-essentials-programme-5-courses', 'hcpc-remediation-programme-8-courses', 'hcpc-complete-programme-13-courses'),
}

BLOG_REGULATORS = ['GDC', 'GPhC', 'GOC', 'GOsC', 'GCC', 'PSNI', 'SWE', 'SSSC']

SUPPORT = {
 'contact':   '/contact/',
 'how':       '/how-it-works/',
 'verify':    '/verify/',
 'faq':       '/faq/',
 'about':     '/about/',
 'blog':      '/blog/',
 'shop':      '/cpd-courses/',
 'programmes': '/programmes/',
 'remediation_hub': '/remediation-courses/',
 'cpd_by_regulator': '/cpd-requirements-by-regulator/',
}

# course slug -> title (all served at /cpd-courses/<slug>/)
COURSE = {
 'duty-of-candour-in-healthcare-practice': 'Duty of Candour in Healthcare Practice',
 'ensuring-clinical-competence-and-patient-safety-for-healthcare-professionals': 'Ensuring Clinical Competence and Patient Safety for Healthcare Professionals',
 'ensuring-confidentiality-in-healthcare-practice': 'Ensuring Confidentiality in Healthcare Practice',
 'ensuring-dignity-and-non-discrimination-as-healthcare-professionals': 'Ensuring Dignity and Non-Discrimination as Healthcare Professionals',
 'ensuring-effective-communication-as-healthcare-professionals': 'Ensuring Effective Communication as Healthcare Professionals',
 'ensuring-teamwork-and-collaboration-for-healthcare-professionals': 'Ensuring Teamwork and Collaboration for Healthcare Professionals',
 'ethical-boundaries-with-patients-and-colleagues': 'Ethical Boundaries with Patients and Colleagues',
 'ethics-and-ethical-standards-for-chiropractors': 'Ethics and Ethical Standards for Chiropractors',
 'ethics-and-ethical-standards-for-dentists-and-dental-professionals': 'Ethics and Ethical Standards for Dentists and Dental Professionals',
 'ethics-and-ethical-standards-for-doctors': 'Ethics and Ethical Standards for Doctors',
 'ethics-and-ethical-standards-for-hcpc-regulated-health-and-care-professionals': 'Ethics and Ethical Standards for HCPC Regulated Health and Care Professionals',
 'ethics-and-ethical-standards-for-nurses-and-midwives': 'Ethics and Ethical Standards for Nurses and Midwives',
 'ethics-and-ethical-standards-for-optometrists-and-opticians': 'Ethics and Ethical Standards for Optometrists and Opticians',
 'ethics-and-ethical-standards-for-osteopaths': 'Ethics and Ethical Standards for Osteopaths',
 'ethics-and-ethical-standards-for-pharmacists': 'Ethics and Ethical Standards for Pharmacists',
 'ethics-and-ethical-standards-for-social-workers': 'Ethics and Ethical Standards for Social Workers',
 'ethics-for-healthcare-professionals': 'Ethics for Healthcare Professionals',
 'financial-integrity-for-healthcare-professionals': 'Financial Integrity for Healthcare Professionals',
 'fitness-to-practise-for-healthcare-professionals': 'Fitness to Practise for Healthcare Professionals',
 'how-to-avoid-a-complaint-or-investigation': 'How to Avoid a Complaint or Investigation',
 'how-to-deal-with-a-complaint-or-investigation': 'How to Deal with a Complaint or Investigation',
 'how-to-ensure-a-similar-mistake-or-misconduct-will-not-be-repeated-in-future': 'How to Ensure a Similar Mistake or Misconduct Will Not Be Repeated in Future',
 'medical-ethics-for-healthcare-professionals': 'Medical Ethics for Healthcare Professionals',
 'module-on-insight-for-healthcare-professionals': 'Module on Insight for Healthcare Professionals',
 'prescribing-guidance-and-standards-for-healthcare-professionals': 'Prescribing Guidance and Standards for Healthcare Professionals',
 'privacy-consent-and-chaperone-in-healthcare-practice': 'Privacy, Consent, and Chaperone in Healthcare Practice',
 'probity-for-healthcare-professionals': 'Probity for Healthcare Professionals',
 'professional-boundaries-for-clinicians': 'Professional Boundaries for Clinicians',
 'professional-ethics-for-healthcare-professionals': 'Professional Ethics for Healthcare Professionals',
 'professionalism-and-boundaries-in-use-of-social-media': 'Professionalism and Boundaries in Use of Social Media',
 'professionalism-and-professional-standards-for-chiropractors': 'Professionalism and Professional Standards for Chiropractors',
 'professionalism-and-professional-standards-for-dentists-and-dental-professionals': 'Professionalism and Professional Standards for Dentists and Dental Professionals',
 'professionalism-and-professional-standards-for-doctors': 'Professionalism and Professional Standards for Doctors',
 'professionalism-and-professional-standards-for-hcpc-regulated-health-and-care-professionals': 'Professionalism and Professional Standards for HCPC Regulated Health and Care Professionals',
 'professionalism-and-professional-standards-for-nurses-and-midwives': 'Professionalism and Professional Standards for Nurses and Midwives',
 'professionalism-and-professional-standards-for-optometrists-and-opticians': 'Professionalism and Professional Standards for Optometrists and Opticians',
 'professionalism-and-professional-standards-for-osteopaths': 'Professionalism and Professional Standards for Osteopaths',
 'professionalism-and-professional-standards-for-pharmacy-professionals': 'Professionalism and Professional Standards for Pharmacy Professionals',
 'professionalism-and-the-professional-standards-for-social-workers': 'Professionalism and the Professional Standards for Social Workers',
 'professionalism-for-healthcare-professionals': 'Professionalism for Healthcare Professionals',
 'professionalism-in-documentation-for-healthcare-professionals': 'Professionalism in Documentation for Healthcare Professionals',
 'rebuilding-trust-of-patients-public-and-healthcare-regulators': 'Rebuilding Trust of Patients, Public, and Healthcare Regulators',
 'reflection-for-healthcare-professionals': 'Reflection for Healthcare Professionals',
 'remediation-for-healthcare-professionals': 'Remediation for Healthcare Professionals',
}

# the profession-specific course pair for each blogged regulator, in card order
PROFESSION_PAIR = {
 'GDC':  ['professionalism-and-professional-standards-for-dentists-and-dental-professionals',
          'ethics-and-ethical-standards-for-dentists-and-dental-professionals'],
 'GPhC': ['professionalism-and-professional-standards-for-pharmacy-professionals',
          'ethics-and-ethical-standards-for-pharmacists'],
 'GOC':  ['professionalism-and-professional-standards-for-optometrists-and-opticians',
          'ethics-and-ethical-standards-for-optometrists-and-opticians'],
 'GOsC': ['professionalism-and-professional-standards-for-osteopaths',
          'ethics-and-ethical-standards-for-osteopaths'],
 'GCC':  ['professionalism-and-professional-standards-for-chiropractors',
          'ethics-and-ethical-standards-for-chiropractors'],
 'PSNI': ['professionalism-and-professional-standards-for-pharmacy-professionals',
          'ethics-and-ethical-standards-for-pharmacists'],
 'SWE':  ['professionalism-and-the-professional-standards-for-social-workers',
          'ethics-and-ethical-standards-for-social-workers'],
 'SSSC': ['professionalism-and-the-professional-standards-for-social-workers',
          'ethics-and-ethical-standards-for-social-workers'],
}

# which nation's rules the article must speak to
NATION = {'GDC': 'UK-wide', 'GPhC': 'Great Britain (NI is PSNI)', 'GOC': 'UK-wide',
          'GOsC': 'UK-wide', 'GCC': 'UK-wide', 'PSNI': 'Northern Ireland',
          'SWE': 'England only', 'SSSC': 'Scotland only'}


def course_url(slug):
    return f"{HOME}/cpd-courses/{slug}/"


def cards_for(regulator, topic_slugs):
    """Profession pair first, then the topic-specific courses, then the bundle."""
    out = list(PROFESSION_PAIR.get(regulator, []))
    for s in topic_slugs:
        if s in COURSE and s not in out:
            out.append(s)
    return out[:5]
