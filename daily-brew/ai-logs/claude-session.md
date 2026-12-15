# DAILY BREW – AUTONOMOUS ASSIGNMENT BUILDER

Act as a senior software engineer and build my complete Associate Software Engineer placement assignment.

IMPORTANT: Work efficiently. Minimize Claude usage, unnecessary explanations, repeated file reading, and large chat outputs.

## 1. SOURCE OF TRUTH

Inspect the assignment PDF in the project directory before coding.

My selected scope:
- Part B: Brew Buddy AI assistant (MANDATORY).
- Part A: Product page and offer banner.
- Do NOT implement Part C.

Follow the PDF requirements exactly.

## 2. TECHNOLOGY

Part A:
- React
- Vite
- JavaScript
- CSS
- JSON

Part B:
- Python
- LLM API (prefer an appropriate low-cost/free-tier Gemini model)
- Keyword-based retrieval
- JSON evaluation results

Keep everything simple, modular and interview-friendly.

## 3. PROJECT REQUIREMENTS

### PART A – PRODUCT PAGE

Build a professional, responsive coffee ecommerce product page.

Product 1:
Daily Brew Classic Cold Brew, 200 ml × 6 pack.
Price ₹540, MRP ₹600.

Product 2:
Daily Brew Hazelnut Cold Brew.

Requirements:
- Product data must come from separate JSON files.
- Both products must use the same reusable React template.
- Include 3 benefits, ingredients, serving instructions, 4 FAQs and customer reviews.
- Display price and discount.
- Create a configurable offer banner using JSON.
- Offer must automatically hide before its start date and after its end date.
- Mobile-first design.
- Test at 375px, 768px and 1366px.

Design should look like a premium modern coffee ecommerce website, not a generic dashboard.

### PART B – BREW BUDDY AI

Implement the original baseline and optimized assistant.

Knowledge base:
- Include all five entries supplied in the PDF.
- Add 10–15 realistic entries.
- Cover brewing, storage, caffeine, products, offers and orders.

Baseline:
- Load the entire knowledge base.
- Send it to the LLM.
- Record actual input tokens, output tokens and latency.

Evaluation:
- Create exactly 15 questions.
- Include medical, off-topic, angry customer, Hinglish and unknown questions.
- Create expected answers for all questions.

Optimization:
- Implement keyword-based retrieval.
- Retrieve only the top 2–3 relevant entries.
- Send selected entries to the LLM.
- Handle unknown questions without hallucination.
- Never provide medical advice.
- Escalate appropriate questions to customer support.

Measurement:
- Run both versions on identical questions.
- Record actual token usage and latency.
- Calculate estimated cost per 1,000 questions using actual model pricing.
- Manually mark answers GOOD or BAD.
- Save both result sets and comparison results.
- Never fabricate benchmark results.

Keep API integration separate and use environment variables.

## 4. REQUIRED DOCUMENTATION

Create:

1. README.md
   - Overview
   - Installation
   - Run instructions
   - Features
   - Architecture
   - Benchmark comparison
   - Cost formula
   - Dubai expansion approach
   - Future improvements

2. AGENTS.md
   - Project instructions
   - Architecture
   - Coding conventions
   - Commands
   - Security rules

3. AI_NOTES.md
   - Three real AI mistakes and their corrections.
   - One actual independent technical decision.
   - Never invent mistakes or corrections.

4. ai-logs/
   - Preserve actual Claude session logs or provide export instructions.
   - Never generate fake logs.

5. VIDEO_SCRIPT.md
   - Five-minute demonstration script.

6. .env.example and .gitignore.

## 5. TOKEN AND USAGE OPTIMIZATION

This section is extremely important.

- Write code directly into files.
- Do not print complete source files in chat.
- Do not repeat the assignment requirements.
- Do not provide lengthy tutorials.
- Do not explain every line unless I request it.
- Avoid unnecessary dependencies.
- Avoid rebuilding working components.
- Never reread files unnecessarily.
- Use existing project files instead of recreating them.
- Run focused tests rather than repeatedly running the entire test suite.
- Do not generate unnecessary screenshots or reports.
- Use concise progress summaries.
- Prefer simple solutions over complicated architectures.

## 6. AUTONOMOUS EXECUTION

Work through these phases:

PHASE 1: Inspect PDF and workspace; create project structure.

PHASE 2: Implement knowledge base, baseline and LLM integration.

PHASE 3: Implement retrieval and optimized assistant.

PHASE 4: Implement evaluation, token measurement and cost comparison.

PHASE 5: Build React product page and JSON-driven products.

PHASE 6: Implement date-based offer banner and responsive UI.

PHASE 7: Create documentation and submission materials.

PHASE 8: Run tests, fix errors and verify final project.

Do not stop after creating the folder structure.

Complete as much as possible without asking unnecessary questions.

If API credentials are unavailable, continue all other implementation and mark API-dependent tasks as pending.

Never invent successful test results.

Never publish to GitHub without my approval.

## 7. CONTEXT MANAGEMENT

Create a file named PROJECT_PROGRESS.md.

After completing each phase, update it with:
- Completed tasks.
- Files created or modified.
- Tests performed and results.
- Remaining tasks.
- Next exact implementation step.
- Important technical decisions.

If context becomes limited or a new session is needed, stop at a safe checkpoint and instruct me to start a new session.

When continuing in a new session:
1. Read PROJECT_PROGRESS.md.
2. Inspect only the relevant existing files.
3. Continue from the last incomplete task.
4. Do not restart completed work.

Keep chat updates to a maximum of 5–10 concise bullet points.

## 8. FINAL VERIFICATION

Before declaring completion, verify:

- Part A works with both products.
- JSON-driven rendering works.
- Offer date conditions work.
- Mobile responsiveness works.
- Part B baseline works.
- Retrieval works.
- Optimized assistant works.
- All 15 evaluation questions are tested.
- Actual metrics are saved or clearly marked pending.
- README, AGENTS and AI_NOTES exist.
- Actual AI logs are preserved or export instructions are provided.
- No API secrets are committed.
- GitHub repository is ready for submission.

## 9. FINAL RESPONSE

Give me only:
- Completed features.
- Important files.
- Commands to run both applications.
- Actual test results.
- Pending tasks.
- Final submission checklist.

Start immediately by inspecting the assignment PDF and existing workspace.




Output :

Your objective is to deliver a complete, reliable, professional assignment while using as little unnecessary AI context and output as possible.



I'll start by finding the assignment PDF and checking what's already in the workspace.

The assignment PDF isn't here, only your written brief. I'll build from the brief now and won't invent the five knowledge-base entries or any other PDF-only detail. Please attach the PDF when you can so I can align everything to it.

Checking current Gemini model IDs and prices from Google's own pages, so the cost numbers are real. Then I'll write the code.

Both apps are written; retrieval, offer-date and layout checks pass. Now looking at the screenshots, then writing the docs.



Act as a senior full-stack developer. Complete my Daily Brew take-home assignment using the existing daily-brew project ZIP.

IMPORTANT: Follow the original assignment PDF exactly. Part B is mandatory. I have selected Part A, so complete Part A + Part B. Do NOT build Part C.

## RULES
- Inspect the PDF, existing project, AGENTS.md, README.md and PROJECT_PROGRESS.md first.
- Reuse existing code. Do not rebuild working features.
- Edit files directly; never dump entire source files into chat.
- Keep explanations and progress reports short to conserve tokens.
- Work independently and complete all possible tasks.
- Do not invent test results, API measurements, AI logs or benchmark numbers.
- Keep total API spending below ₹200.
- Never expose or commit API keys.

## PART B — BREW BUDDY (MANDATORY)

1. Create/use a `/kb` folder.
2. Include these exact mandatory knowledge-base facts:
   - KB-001: Cold brew refrigerated at 2–6°C; after opening finish within 7 days. Beans airtight, away from sunlight, use within 4 weeks of opening.
   - KB-002: 1 part coarse-ground coffee + 8 parts cold water; steep in fridge 12–16 hours; strain.
   - KB-003: Never give medical advice. Pregnancy, heart conditions and medication questions must be referred to a doctor.
   - KB-004: Orders ship in 1–2 business days; delivery 3–7 business days depending on pin code. Ask for order number and hand over to support.
   - KB-005: 200 ml cold brew ≈150 mg caffeine; one cup instant coffee ≈60 mg.
3. Add 10–15 additional realistic KB entries about brewing, storage, caffeine, products, offers and orders.
4. Preserve/build `baseline.py` using the assignment's naive approach: send the WHOLE KB to the LLM for every question. Do not replace this baseline.
5. Implement optimized retrieval: select only the 2–3 most relevant KB entries per question.
6. Create `eval/questions.txt` with exactly 15 questions, including:
   - 1–2 medical questions.
   - One off-topic IPL question.
   - One angry customer.
   - Two Hinglish questions.
   - One question the KB cannot answer.
7. Create `eval/expected.md` with one good-answer criterion per question.
8. Run baseline and optimized versions on the SAME 15 questions.
9. Capture actual input tokens, output tokens and latency.
10. Manually grade every answer GOOD/BAD against expected.md.
11. Calculate and report:
    - Average input tokens.
    - Average output tokens.
    - Estimated cost per 1,000 questions in INR.
    - Average latency in seconds.
    - Good answers out of 15.
12. Show the cost formula using model price per million tokens × token usage. State pricing assumptions and currency conversion.
13. Preserve raw benchmark results and generate a comparison table for README.
14. Handle missing API keys, API errors and rate limits safely.

Choose retrieval as the primary optimization. Do not claim improvement unless actual measurements support it.

## PART A — PRODUCT PAGE

Verify and complete the existing React implementation.

1. Product: Daily Brew Classic Cold Brew, 200 ml × 6 pack.
2. Price ₹540; MRP ₹600.
3. Include 3 benefits, ingredients, serving instructions, 4 FAQs and customer reviews.
4. All product content must come from JSON, not hardcoded template content.
5. Render a second product from a separate JSON file, e.g. Daily Brew Hazelnut Cold Brew.
6. Create a config-driven offer banner with offer text, start date and end date.
7. Automatically hide the banner outside the configured dates.
8. Make it mobile-first and verify at 375px width.
9. Preserve existing design and functionality where already correct.
10. Run available frontend tests.

Also include the optional safe-release explanation: preview, testing and rollback.

## DOCUMENTATION AND AI WORK

Ensure the repository contains:

- Root `AGENTS.md` or `CLAUDE.md`: project context, conventions, commands and restrictions.
- `/ai-logs/`: actual exported AI session transcripts/logs.
- `AI_NOTES.md`: 3 real AI mistakes caught and fixed; 1 real decision against AI advice with reason.
- `README.md`: setup and run instructions under 5 minutes, actual benchmark table, cost formula, and next-week improvements.
- `PROJECT_PROGRESS.md`: completed and pending work.
- `VIDEO_SCRIPT.md`: maximum 5-minute demo plan.
- `.env.example`: required environment variables, without secrets.
- `.gitignore`: exclude `.env`, secrets, unnecessary generated files.

Include the Dubai expansion requirement: a short paragraph or config explaining country-specific delivery times, AED prices, and English/Arabic support without duplicating the application.

Do not fabricate AI mistakes, rejected suggestions or session logs. Record actual work and decisions.

## FINAL TESTING

- Verify frontend and backend start successfully.
- Run all existing frontend and backend tests.
- Verify baseline and optimized modes.
- Run the 15-question evaluation.
- Verify benchmark output and comparison table.
- Check mobile layout at 375px.
- Check Git status for secrets and unnecessary files.
- Fix actual errors where possible.

## WORK ORDER

1. Inspect existing project and create a concise gap list.
2. Complete Part B and preserve baseline.
3. Verify and finish Part A.
4. Run tests and actual benchmark.
5. Complete documentation and AI logs.
6. Perform final submission audit.

Do not stop after inspection. Continue until all requirements are completed or an external dependency prevents progress.

## FINAL RESPONSE — SHORT

Report only:
1. Completed requirements.
2. Files created/modified.
3. Exact frontend and backend run commands.
4. Tests passed/failed.
5. Actual baseline vs optimized results.
6. Missing tasks or credentials requiring my action.
7. Whether the project is genuinely submission-ready.

Prioritize correctness, working code, honest measurements and full assignment compliance over extra features.



output ;
Opening the Daily Brew assignment file from memory.

I'll start by checking where the project stands and unpacking your ZIP to inspect it.

The project is not submission-ready yet. I couldn't run the real benchmark because there is no Gemini API key and this environment can't reach Google. The updated project is in daily-brew-updated.zip.

1. Completed

Part B:
brew-buddy/kb/knowledge_base.json has 18 entries: KB-001 to KB-005 plus 13 extra on brewing, storage, products, offers and orders.
baseline.py sends the whole knowledge base with every question. optimized.py sends only the top 3 retrieved entries.
eval/questions.txt has exactly 15 questions: 2 medical, 1 IPL, 1 angry, 2 Hinglish, 1 not answerable from the KB.
eval/expected.md has one criterion per question.
evaluate.py archives older runs in results/raw/ and stops if estimated spend reaches Rs 200.
compare.py now reports cost per 1,000 questions in USD and INR.
Missing keys, API errors and rate limits fail cleanly with no key printed.
Part A: I changed the storage FAQ in both product JSON files from 24 hours to 7 days to match KB-001. npm install, npm test and npm run build all succeed.
Docs: README (setup, cost formula, safe release, Dubai plan, next-week list), AGENTS, PROJECT_PROGRESS, AI_NOTES, VIDEO_SCRIPT and .gitignore are updated. A scan for API-key patterns found nothing.

2. Files: kb/knowledge_base.json, baseline.py, optimized.py, brewbuddy/evalset.py and the eval/ files are new. I also changed brewbuddy/assistant.py, brewbuddy/config.py, evaluate.py, compare.py, data/pricing.json, tests/test_brewbuddy.py, classic.json, hazelnut.json, the docs, .gitignore and VIDEO_SCRIPT.md. I deleted data/knowledge_base.json and data/evaluation_questions.json; their content moved into kb/ and eval/.

3. Run commands (PowerShell, from the repo root)

Setup: copy .env.example .env, put your key in .env, then cd product-page; npm install.
Frontend: cd product-page; npm run dev
Backend (Brew Buddy has no server): cd brew-buddy; python cli.py

4. Tests

Python: 7 passed, using a stub LLM. These check plumbing and retrieval, not answer quality.
Node: 4 passed. The Vite build succeeded.
The 375px layout was not re-checked because no browser was available here.

5. Baseline vs optimized: there are no real numbers. The README says "Pending", and no tokens, latency, cost or GOOD/BAD results are invented.

6. Needs your action

Add a Gemini key to .env, then run python evaluate.py, python grade.py and python compare.py. Paste results/comparison.md into the README. If it doesn't show an improvement, don't claim one.
Compare the data with the assignment PDF, which I never saw. Beyond your five facts, the KB, Hazelnut data, reviews and support email are sample content.
Confirm the model price. The USD/INR rate of 95 is my assumption from quotes I saw today.
Export real AI logs into ai-logs/. I can't fabricate them.
Add your own decision against AI advice to AI_NOTES.md. I added only one real mistake from this session; the other three come from the earlier build.
Check 375px in a browser. Publish to GitHub only when you approve.

One retrieval weakness is documented: "Do you have a store in Mumbai?" also pulls the storage entry because of the word "store".



