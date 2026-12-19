# blog-pipeline

Daily blog pipeline for the healthcare CPD / fitness-to-practise course sites.

Read `v3/PIPELINE.md` first — it is the operating manual.

## Layout

- `v3/tpl.py`, `v3/render1.py` — article renderer. `render1.build(module, out_html)`.
- `v3/qa1.php`, `v3/hpg/hpg-qa.php` — QA gate. Run: `php qa1.php <article>.html <meta>.json`
- `v3/<site><nn>.py` — one data module per published article (uk, ie, ca, ftp).
- `master/next.py` — picks the next rows per site. `python3 next.py 2`
- `master/prio.py`, `master/pickorder.py`, `master/courses.py`, `master/ftp_plan.py` — plan tooling.
- `master/links_ftp.py` — verified internal-link map for ftpethicscourses.co.uk.
- `master/queue.json`, `master/progress.json` — plan state. Updated after every run.

## Sites

| Code | Domain | Brand |
|---|---|---|
| uk | uk.healthcarepractises.com | Healthcare Practises |
| ie | ie.healthcarepractises.com | Healthcare Practises |
| ca | ca.healthcarepractises.com | Healthcare Practises |
| ftp | ftpethicscourses.co.uk | FTP Ethics Courses |

ftpethicscourses.co.uk is a separate business. Never name or link Healthcare Practises on it,
and never link the other three to it.

## Restoring in a fresh session

    git clone <this repo> ~/pipeline && cp -r ~/pipeline/v3 ~/pipeline/master /home/claude/

Then read `v3/PIPELINE.md`.

## State files

`master/queue.json` and `master/progress.json` change on every run. Commit them after each
day's batch, or the next session re-picks topics that are already published.
