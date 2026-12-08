#!/usr/bin/env python3
"""csv_merge_clean.py - merge many CSV exports into one clean file.

Free utility by Kestrel Desk (MIT licence). Standard library + pandas only.

What it does
  * reads every *.csv in a folder (or the files you list)
  * trims spaces in headers and text cells, collapses double spaces
  * lower-cases e-mail columns (any column whose name contains "email")
  * removes exact duplicate rows, and optionally duplicates by key columns
  * writes the result plus a short change log

Usage
  python csv_merge_clean.py exports/ -o merged.csv
  python csv_merge_clean.py a.csv b.csv -o merged.csv --key email
  python csv_merge_clean.py exports/ -o merged.xlsx --key email --key phone

Always keep your original files; this script never modifies them.
"""
import argparse, glob, os, sys
import pandas as pd


def load(paths):
    frames = []
    for p in paths:
        df = pd.read_csv(p, dtype=str, keep_default_na=False, encoding_errors="replace")
        df.columns = [c.strip() for c in df.columns]
        df["source_file"] = os.path.basename(p)
        frames.append(df)
    if not frames:
        sys.exit("No CSV files found.")
    return pd.concat(frames, ignore_index=True, sort=False).fillna("")


def clean(df):
    log = {}
    text_cols = [c for c in df.columns if c != "source_file"]
    before = df[text_cols].copy()
    for c in text_cols:
        df[c] = df[c].astype(str).str.strip().str.replace(r"\s{2,}", " ", regex=True)
        if "email" in c.lower():
            df[c] = df[c].str.lower()
    log["cells_changed"] = int((before != df[text_cols]).sum().sum())
    return df, log


def dedupe(df, keys, log):
    cols = [c for c in df.columns if c != "source_file"]
    blank = ~df[cols].ne("").any(axis=1)
    log["blank_rows_removed"] = int(blank.sum())
    df = df[~blank]
    n0 = len(df)
    df = df.drop_duplicates(subset=cols)
    log["exact_duplicates_removed"] = n0 - len(df)
    if keys:
        missing = [k for k in keys if k not in df.columns]
        if missing:
            sys.exit(f"Key column(s) not found: {missing}. Columns: {list(df.columns)}")
        n1 = len(df)
        nonblank = df[keys].apply(lambda r: all(v != "" for v in r), axis=1)
        df = pd.concat([df[nonblank].drop_duplicates(subset=keys, keep="first"), df[~nonblank]])
        log[f"duplicates_by_{'+'.join(keys)}_removed"] = n1 - len(df)
    return df, log


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="folder(s) or CSV file(s)")
    ap.add_argument("-o", "--output", default="merged.csv", help=".csv or .xlsx")
    ap.add_argument("--key", action="append", default=[], help="column used to detect duplicates (repeatable)")
    a = ap.parse_args()
    paths = []
    for i in a.inputs:
        paths += sorted(glob.glob(os.path.join(i, "*.csv"))) if os.path.isdir(i) else [i]
    df = load(paths)
    rows_in = len(df)
    df, log = clean(df)
    df, log = dedupe(df, a.key, log)
    if a.output.lower().endswith(".xlsx"):
        df.to_excel(a.output, index=False)
    else:
        df.to_csv(a.output, index=False)
    print(f"files read: {len(paths)}  rows in: {rows_in}  rows out: {len(df)}")
    for k, v in log.items():
        print(f"  {k}: {v}")
    print(f"written: {a.output}")


if __name__ == "__main__":
    main()
