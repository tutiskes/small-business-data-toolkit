# Kestrel Desk – free small-business data & web resources

Practical, no-signup resources for people who run small online businesses or work with spreadsheets every day.
Everything here uses invented demo data. MIT licence for code, CC BY 4.0 for checklists.

| Resource | What it's for |
|---|---|
| [`tools/csv_merge_clean.py`](tools/csv_merge_clean.py) | Merge many CSV exports into one file, trim spaces, lower-case e-mails, remove blank and duplicate rows, and print a change log |
| [`templates/Monthly_Sales_Summary_Template.xlsx`](templates/Monthly_Sales_Summary_Template.xlsx) | Monthly totals, order counts and per-product sales with SUMIFS/EDATE: paste your rows and it updates |
| [`checklists/data-cleanup-checklist.md`](checklists/data-cleanup-checklist.md) | Step-by-step Excel/CSV cleanup before imports and reports |
| [`checklists/technical-seo-audit-checklist.md`](checklists/technical-seo-audit-checklist.md) | 30-minute technical SEO self-check for small sites |
| [`checklists/website-prelaunch-qa-checklist.md`](checklists/website-prelaunch-qa-checklist.md) | Pre-launch website QA plus a bug report template |
| [`checklists/ats-resume-checklist.md`](checklists/ats-resume-checklist.md) | Make a resume readable by applicant tracking systems |

## Quick start (CSV tool)
```bash
pip install pandas openpyxl
python tools/csv_merge_clean.py exports/ -o merged.xlsx --key Email
```

## About
Kestrel Desk is one person doing AI-assisted, checked digital desk work: data cleanup, formulas, Python scripts,
PDF conversion, SEO audits, product descriptions, proofreading, CVs, website QA and EN↔LT translation.
If you'd rather have it done for you, the services are on Kwork (from $10): https://kwork.com/user/tutiskes
