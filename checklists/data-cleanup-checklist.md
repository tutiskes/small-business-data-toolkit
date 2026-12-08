# Excel / CSV data cleanup checklist (free)

Use this before you import a list into a CRM, build a pivot table or merge two exports.
**Rule zero:** work on a copy. Keep the original file untouched.

## 1. Structure
- [ ] One header row, one record per row, one type of information per column.
- [ ] No merged cells, subtotal rows or blank rows in the middle of the table.
- [ ] Column names are unique and plain ("Email", not "E-mail address (main!!)").

## 2. Text
- [ ] Trim leading/trailing spaces: `=TRIM(A2)`, which also collapses double spaces.
- [ ] Remove non-printing characters from copied web data: `=CLEAN(A2)`; non-breaking spaces: `=SUBSTITUTE(A2,CHAR(160)," ")`.
- [ ] Consistent case: names `=PROPER(A2)` (check "McDonald", "van der Berg" by hand), e-mails `=LOWER(A2)`.

## 3. Numbers and dates
- [ ] Numbers stored as text (left-aligned, green triangle): convert with `=VALUE(A2)` or Data → Text to Columns.
- [ ] One date format per column. Watch for 03/04 meaning 3 April vs March 4: check the source system's locale.
- [ ] Currency in its own column if amounts are mixed.
- [ ] Phone numbers stored as text in one format (e.g. +44 7700 900123) so leading zeros survive.

## 4. Duplicates
- [ ] Decide the **key** first: e-mail? customer ID? name + postcode?
- [ ] Normalise the key in a helper column: `=LOWER(TRIM(B2))`.
- [ ] Flag before deleting: `=COUNTIF($H$2:H2,H2)>1` marks the 2nd and later copies.
- [ ] Review the flagged rows, then remove them. Keep a "removed rows" sheet as a log.

## 5. Final checks
- [ ] Row count before vs after, with the difference explained.
- [ ] Totals of amount columns match the source (unless duplicates were removed on purpose).
- [ ] Spot-check 10 random rows against the original.
- [ ] Save as `.xlsx` for people, `.csv` (UTF-8) for imports.

Free script for merging and cleaning many CSV files: `tools/csv_merge_clean.py` in this pack.

---
Free resource by **Kestrel Desk**. Messy file and no time? Excel/CSV cleanup on Kwork, from $10:
https://kwork.com/databases/55735080/i-will-clean-dedupe-and-format-your-messy-excel-or-csv-data
