# Instructions for coding agents

## Project
`product-page/` is React + Vite (JavaScript, plain CSS). `brew-buddy/` is Python, standard library only. Part C is out of scope.

## Architecture
- Product and offer content lives in `product-page/src/data/*.json`, never in components.
- Knowledge base: `brew-buddy/kb/knowledge_base.json`. KB-001 to KB-005 are mandatory facts from the brief; do not reword their facts.
- Only `brewbuddy/llm.py` calls the LLM API.
- `baseline.py` (whole KB) must stay naive; `optimized.py` uses retrieval. Both share prompts and model.
- Prices and offer dates in `offer.json`, the product JSON and the knowledge base must agree; change all.

## Conventions
- Small modules and functions; no new dependency without a reason. React: function components. Python: PEP 8.
- Run the focused tests for whatever you change.

## Commands
- `cd product-page && npm run dev | npm test | npm run build`
- `cd brew-buddy && python -m unittest discover -s tests -t .`
- `python evaluate.py && python grade.py && python compare.py`

## Restrictions
- Secrets only in `.env` (git-ignored). Never print or commit keys.
- Never fabricate benchmark results, grades, AI logs or AI notes.
- Keep API spending under Rs 200. Do not push to GitHub without the owner's approval.
