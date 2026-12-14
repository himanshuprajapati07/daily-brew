# Daily Brew

Take-home assignment: **Part A** (JSON-driven product page) and **Part B** (Brew Buddy support assistant, mandatory). Part C is not built.

> Part B facts KB-001 to KB-005 are the mandatory facts from the brief. The other knowledge-base entries, the Hazelnut product, reviews and support email are **sample content** I wrote; the assignment PDF was not available when they were written. Compare them with the PDF before submitting.

## Setup (about 5 minutes)

Needs Node 20.19+ and Python 3.10+. Brew Buddy has no third-party Python packages.

```bash
cp .env.example .env            # PowerShell: copy .env.example .env
# edit .env and set GEMINI_API_KEY (free key from Google AI Studio)
cd product-page && npm install
```

## Run

```bash
# Part A (open the URL Vite prints; ?product=hazelnut, ?date=2027-01-01 previews the banner)
cd product-page
npm run dev
npm test

# Part B (use python3 if python is not found)
cd brew-buddy
python baseline.py "How long does cold brew last after opening?"    # whole KB sent
python optimized.py "How long does cold brew last after opening?"   # top 2-3 entries sent
python cli.py --mode optimized                                      # interactive chat
python -m unittest discover -s tests -t .                           # tests, stub LLM
python evaluate.py        # 30 real API calls; raw results in results/
python grade.py           # you mark each of the 30 answers GOOD or BAD
python compare.py         # writes results/comparison.md and .json
```

## Part B: Brew Buddy

| File | Purpose |
|---|---|
| `brew-buddy/kb/knowledge_base.json` | 18 entries: KB-001 to KB-005 (mandatory) plus 13 on brewing, storage, products, offers and orders |
| `brew-buddy/baseline.py` | Naive baseline: the whole knowledge base goes to the LLM with every question |
| `brew-buddy/optimized.py` + `brewbuddy/retrieval.py` | Keyword retrieval: at most 3 entries, weak matches dropped, none if nothing matches |
| `brew-buddy/eval/questions.txt`, `expected.md` | The same 15 questions and one good-answer criterion each |
| `brew-buddy/results/` | Raw per-question tokens, latency, answers and grades; older runs are archived in `results/raw/` |

Both modes use the same system prompt and model, so only the context differs. Medical questions, off-topic questions, angry customers and unknown questions are handled by prompt rules, which the evaluation checks.

Errors: a missing key, HTTP errors and network errors stop with a clear message and no key is printed. HTTP 429/500/503 are retried with exponential waits. `evaluate.py` saves after every question and stops if its estimated spend reaches Rs 200 (`--budget-inr`).

## Benchmark comparison

**Pending. No API key was available, so no real benchmark has been run and there are no measured results.** The stub-LLM tests check the plumbing only, not answer quality. After running `evaluate.py`, `grade.py` and `compare.py`, paste `brew-buddy/results/comparison.md` here. I will claim an improvement only if it shows one.

## Cost formula

```
cost per 1,000 questions (USD) =
  (avg_input_tokens x input_price_per_1M + avg_output_tokens x output_price_per_1M) / 1,000,000 x 1,000
cost per 1,000 questions (INR) = USD cost x 95
```

- Prices per 1M tokens are in `brew-buddy/data/pricing.json`. The default model's ($0.30 input, $2.50 output) comes from a third-party listing: confirm it on [Google's pricing page](https://ai.google.dev/gemini-api/docs/pricing) before submitting.
- Currency assumption: 1 USD = 95 INR, rounded from mid-market quotes of about 94.9 to 95.3 seen on 14 Dec 2026. Update `usd_to_inr` if the rate moves.
- Output tokens include thinking tokens. The figure is a paid-tier estimate even when running on the free tier.

## Part A: product page

One React template renders Classic (₹540, MRP ₹600, 200 ml × 6) and Hazelnut from separate files in `product-page/src/data/`: 3 benefits, ingredients, serving steps, 4 FAQs and reviews each. `offer.json` holds the banner text, `startDate` and `endDate`; the banner is not rendered outside those dates (inclusive, offer time zone Asia/Kolkata). Mobile-first CSS. Checked here: `npm install`, `npm test` (4 pass) and `npm run build`. The 375 px layout was checked in an earlier session; no browser was available in the last one, so re-check it with devtools.

## Safe release (optional question)

1. **Preview:** every change goes through a pull request with its own preview deployment (for example Vercel or Netlify) that the team can open on a phone.
2. **Testing:** `npm test` and `npm run build` run on each pull request; the 15-question evaluation runs before any change to the prompt, knowledge base or retrieval. Merge only when they pass.
3. **Rollback:** every deploy is an immutable build, so rolling back means promoting the previous one. Offers and content are JSON, so a bad offer is reverted by editing one file or setting `"enabled": false`.

## Dubai expansion

No second application. Add a market config (`ae`) beside the existing JSON: product and offer files with **AED prices** and UAE VAT (5%), offer `timeZone` set to `Asia/Dubai`, and a Dubai knowledge base with its own **delivery times** and shipping rules (country-specific, replacing KB-004). Text is stored per language (**English and Arabic**) with right-to-left layout for Arabic. Retrieval needs work first: the tokenizer reads only Latin letters, so Arabic and Hindi in Devanagari would not match. Confirm food labelling and import rules with a local expert.

## Known limitations

- Keyword retrieval misses unlisted synonyms and can fetch an irrelevant entry (for example, "store" in a question about a shop also matches the storage entry). The model is told to answer only from what it is given.
- The offer date uses the visitor's clock; a real store should check offers on the server.
- No cart or checkout.

## Next-week improvements

Embedding or hybrid retrieval, Arabic and Hindi tokenizing, a web chat UI, server-side offers, automated grading alongside manual grading, and CI running the tests and evaluation.
