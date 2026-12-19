#!/usr/bin/env python3
"""Rebuild the PICK ORDER tab (first sheet) in the plan workbook from prio + progress."""
import json, os, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import prio

D  = os.path.dirname(os.path.abspath(__file__))
XL = os.path.join(D, 'MASTER-merged-plus-DAILY-PLAN.xlsx')
PR = os.path.join(D, 'progress.json')

TIER_FILL = {1: 'C6EFCE', 2: 'FFEB9C', 3: 'F2F2F2'}
HDR = ['Done', 'Site', 'Pick #', 'Tier', 'Working title', 'Focus keyword',
       'Searches', 'KD', 'Topic', 'Course card to use', 'Plan row']
W   = [7, 7, 8, 6, 58, 30, 10, 7, 24, 60, 10]

P    = prio.load()
done = (json.load(open(PR))['done'] if os.path.exists(PR) else {})

wb = openpyxl.load_workbook(XL)
if 'PICK ORDER' in wb.sheetnames:
    del wb['PICK ORDER']
ws = wb.create_sheet('PICK ORDER', 0)

ws.append(HDR)
for i, c in enumerate(ws[1], 1):
    c.font = Font(bold=True, color='FFFFFF')
    c.fill = PatternFill('solid', fgColor='1F4E5F')
    c.alignment = Alignment(vertical='center')
    ws.column_dimensions[get_column_letter(i)].width = W[i-1]
ws.freeze_panes = 'A2'

rows = sorted(P, key=lambda p: ({'uk': 0, 'ie': 1, 'ca': 2, 'ftp': 3}[p['country']], p['prio']))
for p in rows:
    d = str(p['row']) in done
    ws.append(['YES' if d else '', p['country'].upper(), p['prio'], p['tier'],
               p['title'], p['kw'], p['vol'], p['kd'], p['topic'], p['match'], p['row']])
    r = ws.max_row
    fill = PatternFill('solid', fgColor=TIER_FILL[p['tier']])
    for c in ws[r]:
        c.fill = fill
        c.alignment = Alignment(vertical='top', wrap_text=True)
        if d:
            c.font = Font(strike=True, color='808080')

wb.save(XL)
print(f"PICK ORDER rebuilt: {len(rows)} rows, {sum(1 for p in rows if str(p['row']) in done)} done")
