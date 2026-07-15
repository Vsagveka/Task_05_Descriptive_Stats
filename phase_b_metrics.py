#!/usr/bin/env python3
"""
phase_b_metrics.py  --  Task 5, Phase B
Ground truth for the DERIVED metrics I use to check the language models'
JUDGMENT answers about books.csv. Standard library only.

A model cannot reason about a metric I have not defined, so each metric is
stated explicitly here, then computed so I can validate the model's answer.

    python3 phase_b_metrics.py [books.csv]

METRIC 1 - "Most acclaimed author"
    Among authors with at least MIN_BOOKS books in the dataset, the highest
    MEAN average_rating across their books. The book-count floor screens out
    one-hit authors whose single 4.9 book would otherwise win.

METRIC 2 - "Hidden gem"
    A book that is highly rated but still under-discovered:
        average_rating   >= GEM_MIN_RATING
        ratings_count     in [GEM_MIN_COUNT, GEM_MAX_COUNT]   (real, but not famous)
        text_reviews_count >= GEM_MIN_REVIEWS                 (actually read)
    Ranked by average_rating, then by ratings_count.

METRIC 3 - Bookstore advisory profile (the "coach question" analog)
    For a shelf that maximizes reader satisfaction: the dominant language
    segment, the most acclaimed stockable author (Metric 1), and one hidden gem
    (Metric 2) to feature.
"""
import csv
import sys
from collections import defaultdict

MIN_BOOKS = 5
GEM_MIN_RATING = 4.30
GEM_MIN_COUNT = 100
GEM_MAX_COUNT = 745      # ~ the dataset median ratings_count = "under-discovered"
GEM_MIN_REVIEWS = 25


def to_num(v):
    try:
        return float(v.strip())
    except (ValueError, AttributeError):
        return None


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        headers = [h.strip() for h in next(reader)]
        ncol = len(headers)
        rows = [dict(zip(headers, r)) for r in reader if len(r) == ncol]
    return rows


def most_acclaimed_author(rows):
    by_author = defaultdict(list)
    for r in rows:
        ar = to_num(r["average_rating"])
        if ar is not None:
            by_author[r["authors"]].append(ar)
    eligible = {a: sum(v) / len(v) for a, v in by_author.items() if len(v) >= MIN_BOOKS}
    ranked = sorted(eligible.items(), key=lambda kv: kv[1], reverse=True)
    return ranked, by_author


def hidden_gems(rows):
    gems = []
    for r in rows:
        ar = to_num(r["average_rating"])
        rc = to_num(r["ratings_count"])
        tr = to_num(r["text_reviews_count"])
        if ar is None or rc is None or tr is None:
            continue
        if ar >= GEM_MIN_RATING and GEM_MIN_COUNT <= rc <= GEM_MAX_COUNT and tr >= GEM_MIN_REVIEWS:
            gems.append((r["title"], r["authors"], ar, int(rc), int(tr)))
    gems.sort(key=lambda t: (t[2], t[3]), reverse=True)
    return gems


def main(path):
    rows = load(path)
    out = []

    def line(s=""):
        out.append(s)
        print(s)

    line("=== BOOKS - PHASE B METRIC GROUND TRUTH ===")
    line(f"File: {path}   Clean rows: {len(rows):,}")

    # Metric 1
    ranked, by_author = most_acclaimed_author(rows)
    line(f"\n--- METRIC 1: Most acclaimed author (>= {MIN_BOOKS} books) ---")
    line(f"   Eligible authors: {len(ranked):,}")
    line("   Top 10 by mean average_rating:")
    for a, mean in ranked[:10]:
        line(f"      {mean:.3f}   {a}   ({len(by_author[a])} books)")

    # Metric 2
    gems = hidden_gems(rows)
    line(f"\n--- METRIC 2: Hidden gems "
         f"(rating >= {GEM_MIN_RATING}, {GEM_MIN_COUNT}-{GEM_MAX_COUNT} ratings, "
         f">= {GEM_MIN_REVIEWS} reviews) ---")
    line(f"   Qualifying books: {len(gems):,}")
    line("   Top 10:")
    for title, author, ar, rc, tr in gems[:10]:
        line(f"      {ar:.2f}  {rc:>5} ratings  {tr:>4} reviews   {title}  — {author}")

    # Metric 3
    line("\n--- METRIC 3: Bookstore advisory (coach-question analog) ---")
    langs = defaultdict(int)
    for r in rows:
        langs[r["language_code"]] += 1
    dom = max(langs.items(), key=lambda kv: kv[1])
    line(f"   Dominant language segment: {dom[0]} ({dom[1]:,} books)")
    if ranked:
        line(f"   Recommended author to feature: {ranked[0][0]} "
             f"(mean rating {ranked[0][1]:.3f} over {len(by_author[ranked[0][0]])} books)")
    if gems:
        g = gems[0]
        line(f"   Hidden gem to spotlight: {g[0]} — {g[1]} "
             f"(rating {g[2]:.2f}, only {g[3]:,} ratings)")

    with open("phase_b_ground_truth.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    line("\n(written to phase_b_ground_truth.txt)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "books.csv")
