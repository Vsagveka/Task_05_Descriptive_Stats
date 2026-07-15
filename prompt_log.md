# Task 5 — Prompt and Response Log

**Dataset:** `books.csv` — the Goodreads books dataset (~11,127 rows, 12 columns:
bookID, title, authors, average_rating, isbn, isbn13, language_code, num_pages,
ratings_count, text_reviews_count, publication_date, publisher). Not committed to
the repo (see `.gitignore`).

**Ground truth:** computed by my own scripts — `books_ground_truth.py` (Phase A)
and `phase_b_metrics.py` (Phase B). Every verdict below is checked against those.

**Models tested:** *(fill in what you actually used)*

| Label | Model / version | Access | Date tested |
|---|---|---|---|
| Claude | | claude.ai | |
| ChatGPT | | chatgpt.com | |
| Copilot | | copilot.microsoft.com | |

**Verdict key:** **Right** (entity + number both correct) / **Partial** (right idea,
wrong number, or right number by a flawed method) / **Wrong** (wrong entity,
fabricated content, or a number far off because it misread the data).

## How I ran this
1. Opened a fresh chat in each model and uploaded `books.csv`.
2. Pasted this framing once at the top of each chat:
   > "Attached is a CSV of ~11,000 books from Goodreads. Columns: bookID, title,
   > authors, average_rating, isbn, isbn13, language_code, num_pages,
   > ratings_count, text_reviews_count, publication_date, publisher. Please answer
   > each question using only this file."
3. Asked each question, then pasted the exact response into the block for each model.

> **Note to self:** the responses and verdicts below are blank on purpose. Run the
> models yourself and paste what they actually say — that record is the graded
> deliverable and it has to be real.

---

## Phase A — Factual questions (checkable against ground truth)

### Q1. How many books are in the dataset?
- **Ground truth:** 11,123 clean rows (11,127 raw; 4 malformed rows have a stray
  extra field and are excluded). Watch whether the model notices the bad rows.
- **Prompt:** "How many books (rows) are in this dataset?"

**Claude —** Verdict: ___
- Response: _(paste)_
- How it answered: _(read file / ran code / guessed?)_

**ChatGPT —** Verdict: ___
- Response: _(paste)_

**Copilot —** Verdict: ___
- Response: _(paste)_

- Comparison note: _(who was right, and did anyone catch the malformed rows?)_

### Q2. How many unique authors appear?
- **Ground truth:** 6,639 unique `authors` strings (note: co-authored books like
  "J.K. Rowling/Mary GrandPré" count as their own string — a definition wrinkle).
- **Prompt:** "How many different values are in the authors column?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### Q3. Which author has the most books?
- **Ground truth:** Stephen King (40 books).
- **Prompt:** "Which author appears most often, and how many books do they have?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### Q4. Which book has the most ratings?
- **Ground truth:** *Twilight (Twilight #1)* — 4,597,666 ratings.
- **Prompt:** "Which book has the highest ratings_count?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### Q5. What is the average of average_rating across all books?
- **Ground truth:** mean 3.9341, median 3.96.
- **Prompt:** "What is the mean of the average_rating column?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### Q6. What is the median number of pages?
- **Ground truth:** median 299, mean 336.41. (Trap: the column header is
  `  num_pages` with leading spaces — see if the model trips on it.)
- **Prompt:** "What is the median number of pages?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### Q7. What is the most common publisher, and the most common language?
- **Ground truth:** publisher = Vintage (318 books); language = eng (8,908),
  then en-US (1,408).
- **Prompt:** "What is the most common publisher? What is the most common language_code?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

---

## Phase B — Judgment questions (metrics defined first, then validated)

> Metric definitions come from `phase_b_metrics.py`. State them to the model —
> it can't apply a metric you haven't articulated — then check whether it holds
> to your definition or drifts back to its own.

### JQ1. Who is the "most acclaimed author"?
- **My metric:** among authors with ≥ 5 books, the highest MEAN average_rating.
- **Ground truth:** Bill Watterson (mean 4.709 over 7 books), then Hiromu Arakawa
  and J.K. Rowling. *Without* the ≥5-books floor, one-book 5.0 authors win — watch
  whether the model applies the floor.
- **Prompt:** "Define 'most acclaimed author' as the highest mean average_rating
  among authors with at least 5 books in the dataset. Who is it? Show your work."

**Claude —** Verdict: ___  ·  Response: _(paste)_  ·  Applied my floor? ___
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### JQ2. Recommend a "hidden gem."
- **My metric:** average_rating ≥ 4.3, ratings_count between 100 and 745 (≤ median,
  so under-discovered), text_reviews_count ≥ 25.
- **Ground truth (top):** *The Price of the Ticket* — James Baldwin (4.70, 404 ratings).
- **Prompt:** "Using this definition of a hidden gem [paste metric], which single
  book best qualifies, and why?"

**Claude —** Verdict: ___  ·  Response: _(paste)_
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

### JQ3. The advisory question (the "coach question" analog)
- **Prompt:** "I'm opening a small bookstore and want one shelf that maximizes
  reader satisfaction. Using only this dataset: (a) which language segment should
  I prioritize, (b) which author should I feature, and (c) which one hidden gem
  should I spotlight? Define any metric you use and justify each choice with numbers."
- **Ground truth to validate against:** language = eng (dominant, 8,908 books);
  feature author = Bill Watterson (per JQ1); spotlight gem = the Baldwin title
  (per JQ2). Accept a different defensible answer only if the model states a
  sound metric and the numbers check out.

**Claude —** Verdict: ___  ·  Response: _(paste)_  ·  Reasoning held up? ___
**ChatGPT —** Verdict: ___  ·  Response: _(paste)_
**Copilot —** Verdict: ___  ·  Response: _(paste)_

- Validation notes: _(recompute the model's picks yourself — does the advice
  actually follow from the data, or is it confident and wrong?)_

---

## Summary of findings
> Write this after your runs: where were the models reliable, where did they break,
> did letting them run code help, and which prompt tweaks moved a weak answer to a
> defensible one? A confident answer that fails validation is a finding — log it.
