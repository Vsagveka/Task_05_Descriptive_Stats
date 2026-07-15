# Task_05_Descriptive_Stats

Task 5 tests whether a large language model can be trusted to reason about a real
dataset. I use the Goodreads `books.csv` dataset as my own choice (the assignment
lets you pick any small public table). My own scripts compute trustworthy ground
truth; I then interrogate LLMs in plain English and check every answer against it.

Two phases:
- **Phase A** — factual questions with one checkable answer.
- **Phase B** — judgment questions where I define the metric first (e.g., "most
  acclaimed author"), building to an advisory "which book should I stock" question.

## Dataset
- Goodreads books export: ~11,127 rows, 12 columns (title, authors,
  average_rating, num_pages, ratings_count, language_code, publisher, etc.).
- Two real quirks worth noting: the `num_pages` header has stray leading spaces,
  and 4 rows are malformed (an extra field from a stray comma). My ground-truth
  script strips the header and excludes the bad rows, and reports doing so.
- **Not committed** (see `.gitignore`). Place `books.csv` in this folder to run.

## How to reproduce the ground truth
```bash
python books_ground_truth.py books.csv     # -> ground_truth.txt (Phase A)
python phase_b_metrics.py   books.csv       # -> phase_b_ground_truth.txt (Phase B)
```

## Files
- `books_ground_truth.py` — Phase A descriptive stats + factual answers (stdlib)
- `phase_b_metrics.py` — explicit metric definitions + Phase B ground truth (stdlib)
- `ground_truth.txt`, `phase_b_ground_truth.txt` — generated answer keys
- `prompt_log.md` — the prompt-and-response log (the core deliverable)
- `.gitignore`

## How I ran the experiment
See `prompt_log.md` for the full log. Briefly: I uploaded the CSV to each model
in a fresh chat, asked the Phase A and Phase B questions, recorded the exact
responses, and marked each Right / Partial / Wrong against my ground truth.

## What I learned
> Write this yourself after your runs — where the models were reliable, where they
> broke, whether code execution helped, and which prompt changes mattered.
