#!/usr/bin/env python3
"""
books_ground_truth.py  --  Task 5, Phase A
Computes trustworthy ground-truth statistics for the Goodreads `books.csv`
dataset, using ONLY the standard library. This is the answer key I check the
language models against -- every verdict in prompt_log.md is verified here.

    python3 books_ground_truth.py [books.csv]   (default: books.csv)

Data-quality note: this dataset has a handful of malformed rows (an extra field
caused by a stray comma / slash in an author or title). They are detected,
reported, and excluded from the statistics so a single bad row cannot skew a
number. That exclusion is itself a finding worth recording.
"""
import csv
import math
import sys
from collections import Counter

MIN_RATINGS_FOR_TOP = 10000  # ignore books with tiny rating counts when ranking "best"


def is_missing(v):
    return v is None or v.strip() == ""


def to_num(v):
    try:
        return float(v.strip())
    except (ValueError, AttributeError):
        return None


def numeric_stats(nums):
    n = len(nums)
    if n == 0:
        return {"count": 0}
    mean = sum(nums) / n
    std = math.sqrt(sum((x - mean) ** 2 for x in nums) / (n - 1)) if n > 1 else 0.0
    o = sorted(nums)
    m = n // 2
    median = o[m] if n % 2 else (o[m - 1] + o[m]) / 2
    return {"count": n, "mean": mean, "std": std, "min": min(nums),
            "median": median, "max": max(nums)}


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        headers = [h.strip() for h in next(reader)]
        ncol = len(headers)
        clean, malformed = [], 0
        for row in reader:
            if len(row) != ncol:
                malformed += 1
                continue
            clean.append(dict(zip(headers, row)))
    return headers, clean, malformed


def main(path):
    headers, rows, malformed = load(path)
    out = []

    def line(s=""):
        out.append(s)
        print(s)

    line("=== BOOKS DATASET - GROUND TRUTH ===")
    line(f"File: {path}")
    line(f"Clean rows: {len(rows):,}   Columns: {len(headers)}   "
         f"Malformed rows excluded: {malformed}")
    line(f"Columns: {headers}")

    # --- numeric columns ---
    line("\n--- numeric columns ---")
    for col in ("average_rating", "num_pages", "ratings_count", "text_reviews_count"):
        nums = [to_num(r[col]) for r in rows if not is_missing(r.get(col))]
        nums = [x for x in nums if x is not None]
        s = numeric_stats(nums)
        line(f"\n[{col}]")
        for k in ("count", "mean", "std", "min", "median", "max"):
            v = s.get(k)
            line(f"   {k:<8} {v:,.4f}" if isinstance(v, float) else f"   {k:<8} {v}")

    # --- categorical / identity columns ---
    line("\n--- key counts ---")
    line(f"   unique authors     {len(set(r['authors'] for r in rows)):,}")
    line(f"   unique publishers  {len(set(r['publisher'] for r in rows)):,}")

    langs = Counter(r["language_code"] for r in rows if not is_missing(r["language_code"]))
    line(f"\n   language_code distribution (top 8):")
    for code, c in langs.most_common(8):
        line(f"      {code:<8} {c:,}")

    # --- specific factual answers (Phase A checkables) ---
    line("\n--- factual answers ---")
    line(f"   Total books (clean rows): {len(rows):,}")

    # most prolific author
    auth = Counter(r["authors"] for r in rows)
    a, ac = auth.most_common(1)[0]
    line(f"   Most prolific author: {a}  ({ac} books)")

    # most-rated book
    most_rated = max(rows, key=lambda r: to_num(r["ratings_count"]) or -1)
    line(f"   Most-rated book: {most_rated['title']}  "
         f"({int(to_num(most_rated['ratings_count'])):,} ratings)")

    # highest average_rating overall (no threshold) vs with threshold
    top_any = max(rows, key=lambda r: to_num(r["average_rating"]) or -1)
    line(f"   Highest average_rating (no min ratings): {top_any['title']}  "
         f"({top_any['average_rating']}, {int(to_num(top_any['ratings_count'])):,} ratings)")
    eligible = [r for r in rows if (to_num(r["ratings_count"]) or 0) >= MIN_RATINGS_FOR_TOP]
    top_thr = max(eligible, key=lambda r: to_num(r["average_rating"]))
    line(f"   Highest average_rating (>= {MIN_RATINGS_FOR_TOP:,} ratings): "
         f"{top_thr['title']}  ({top_thr['average_rating']})")

    # most common publisher
    pub, pc = Counter(r["publisher"] for r in rows).most_common(1)[0]
    line(f"   Most common publisher: {pub}  ({pc} books)")

    with open("ground_truth.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    line("\n(written to ground_truth.txt)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "books.csv")
