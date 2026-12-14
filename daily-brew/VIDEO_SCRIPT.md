# Five-minute demo

Run the evaluation and grading before recording.

| Time | Show | Say |
|---|---|---|
| 0:00-0:30 | Folder tree | "Daily Brew: a product page and Brew Buddy, a support assistant. Part C is out of scope." |
| 0:30-1:30 | Page, switch Classic to Hazelnut; `classic.json` | "One template, two JSON files. Changing content needs no code change." |
| 1:30-2:10 | `offer.json`, then `?date=2027-01-01` | "Start and end dates are inclusive, checked in India time. Outside them the banner is not rendered." |
| 2:10-2:30 | Devtools at 375, 768, 1366 px | "Mobile-first, with two breakpoints." |
| 2:30-3:40 | `baseline.py` and `optimized.py` on one question, then `cli.py`: a price question, a pregnancy question, a Hinglish order question, an unknown question | "It answers from the knowledge base, gives no medical advice and escalates when needed." (Describe what actually appears.) |
| 3:40-4:30 | `kb/`, `eval/`, `retrieval.py`, then `results/comparison.md` | "Baseline sends everything; optimized sends at most three entries." Read your real tokens, latency, cost and GOOD counts. |
| 4:30-5:00 | `AI_NOTES.md` | One mistake and its fix, your own decision, and the next improvement. |
