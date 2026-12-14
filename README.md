# ☕ Daily Brew – Product Website & AI Customer Support Assistant

Daily Brew is a take-home software engineering assignment that combines a dynamic e-commerce product page with an optimized AI-powered customer support assistant.

The project focuses on reusable frontend components, configuration-driven content, AI cost optimization and measurable chatbot performance.

**Developed by:** Himanshu Prajapati

**GitHub:** https://github.com/himanshuprajapati07/daily-brew

## 1. Assignment Scope

| Part | Description | Status |
|---|---|---|
| Part A | Product Page and Dynamic Offer Banner | Implemented |
| Part B | Brew Buddy AI Assistant Optimization | Implemented |
| Part C | Order Management Tool | Not selected |

Part B is mandatory, and Part A has been selected as the additional assignment.

## 2. Key Features

### Part A – Product Website

- Responsive, mobile-first product page.
- Reusable React components.
- Dynamic product content loaded from JSON files.
- Classic and Hazelnut Cold Brew product variants.
- Product pricing, benefits, ingredients, FAQs and reviews.
- Configuration-driven promotional banner.
- Automatic offer visibility based on start and end dates.
- Product switching without creating separate page templates.

### Part B – Brew Buddy AI Assistant

- Google Gemini API integration.
- Knowledge base containing 18 entries.
- Baseline and optimized chatbot implementations.
- Keyword-based knowledge retrieval.
- Selection of up to three relevant knowledge-base entries.
- Support for English and Hinglish questions.
- Medical safety instructions.
- Customer support escalation instructions.
- Token consumption and response latency tracking.
- Manual answer-quality evaluation.
- Automated benchmark comparison reports.

## 3. Technology Stack

| Category | Technology |
|---|---|
| Frontend | React.js |
| Build Tool | Vite |
| Styling | CSS |
| Backend | Python |
| AI Provider | Google Gemini API |
| Knowledge Base | JSON |
| Retrieval | Keyword-based search |
| Testing | Python unittest and Node.js |
| Version Control | Git and GitHub |

## 4. Project Structure

```text
daily-brew/
├── product-page/
│   ├── src/
│   │   ├── components/
│   │   ├── data/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── styles.css
│   ├── tests/
│   └── package.json
│
├── brew-buddy/
│   ├── brewbuddy/
│   ├── kb/
│   ├── eval/
│   ├── data/
│   ├── results/
│   ├── tests/
│   ├── baseline.py
│   ├── optimized.py
│   ├── cli.py
│   ├── evaluate.py
│   ├── grade.py
│   └── compare.py
│
├── ai-logs/
├── .env.example
├── .gitignore
├── AGENTS.md
├── AI_NOTES.md
├── PROJECT_PROGRESS.md
├── VIDEO_SCRIPT.md
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Node.js 20.19 or above
- Python 3.10 or above
- Git
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/himanshuprajapati07/daily-brew.git
cd daily-brew
```

### Step 2: Configure the Environment

Create a Gemini API key from:

https://aistudio.google.com/apikey

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
notepad .env
```

For Linux or macOS:

```bash
cp .env.example .env
```

Update the `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-3.5-flash-lite
```

Use a Gemini model available to your API account. If changing the model, update the corresponding pricing configuration before benchmarking.

The actual API key must never be committed to GitHub.

## 6. Running the Frontend

Open a terminal from the project root:

```bash
cd product-page
npm install
npm run dev
```

Open the local URL displayed in the terminal, normally:

http://localhost:5173/

### Available Product Pages

| Page | URL |
|---|---|
| Classic Cold Brew | http://localhost:5173/ |
| Hazelnut Cold Brew | http://localhost:5173/?product=hazelnut |
| Expired Offer Preview | http://localhost:5173/?date=2027-01-01 |

The same React template renders different products using separate JSON configuration files.

## 7. Running the Backend

Open a separate terminal from the project root:

```bash
cd brew-buddy
```

The backend uses Python standard libraries and does not require additional pip packages.

### Run Baseline Assistant

```bash
python cli.py --mode baseline
```

### Run Optimized Assistant

```bash
python cli.py --mode optimized
```

Example questions:

- How do I make cold brew at home?
- How long does cold brew last after opening?
- What is the caffeine content of cold brew?
- Cold brew kitne din chalega?
- My order has not arrived.
- Is coffee safe during pregnancy?

Type `exit` to close the assistant.

The product website and chatbot are independent applications. The chatbot currently operates through a command-line interface.

## 8. System Architecture

### Frontend Architecture

```text
Product JSON + Offer JSON
            |
            v
     React Components
            |
            v
    Dynamic Product Page
            |
            v
       User Interface
```

### Baseline AI Architecture

```text
Customer Question
        |
        v
Entire Knowledge Base
        |
        v
    Gemini API
        |
        v
Customer Response
```

### Optimized AI Architecture

```text
Customer Question
        |
        v
Keyword-based Retrieval
        |
        v
Up to 3 Relevant KB Entries
        |
        v
    Gemini API
        |
        v
Customer Response
```

## 9. AI Optimization Strategy

The baseline assistant sends the entire knowledge base to the AI model for every customer question.

This can increase input token consumption and API costs, particularly as the knowledge base grows.

The optimized assistant uses keyword-based retrieval to identify relevant knowledge-base entries before calling the Gemini API.

### Why Keyword-Based Retrieval?

- Simple to implement and maintain.
- Does not require an external vector database.
- Does not require an additional embedding API.
- Suitable for a small knowledge base.
- Reduces unnecessary context sent to the model.
- Provides an understandable retrieval mechanism.

Both implementations use the same AI model and system prompt to support a fair comparison.

## 10. Knowledge Base

The knowledge base contains 18 entries covering:

- Coffee brewing methods
- Product storage
- Caffeine information
- Health and safety
- Order and delivery policies
- Product information
- Offers and promotions

The first five entries follow the mandatory assignment requirements. The remaining entries contain fictional sample business information created for the Daily Brew brand.

## 11. Evaluation Methodology

Both assistants are evaluated using the same set of 15 customer questions.

The evaluation includes:

- General product questions
- Brewing and storage questions
- Medical and pregnancy-related questions
- Angry customer queries
- Hinglish questions
- Off-topic questions
- Questions not covered by the knowledge base

The following metrics are recorded:

- Input tokens
- Output tokens
- Response latency
- Estimated API cost
- Answer quality

### Run the Evaluation

From the `brew-buddy` folder:

```bash
python evaluate.py
```

This executes 30 API requests across the baseline and optimized implementations.

### Grade the Answers

```bash
python grade.py
```

Each response is manually evaluated as GOOD or BAD against predefined expected answers.

### Generate the Comparison Report

```bash
python compare.py
```

Reports are generated in:

```text
brew-buddy/results/comparison.md
brew-buddy/results/comparison.json
```

## 12. Benchmark Results

| Version | Avg. Input Tokens | Avg. Output Tokens | Est. Cost per 1,000 Questions (₹) | Avg. Latency (s) | Good Answers |
|---|---:|---:|---:|---:|---:|
| Baseline | Pending | Pending | Pending | Pending | Pending / 15 |
| Optimized | Pending | Pending | Pending | Pending | Pending / 15 |

**Evaluation status:** Real API benchmark results are pending.

The objective is to reduce input token consumption and estimated API costs while maintaining answer quality. No measured improvement is claimed until the evaluation has been completed.

## 13. API Cost Calculation

The estimated cost is calculated using the model's input and output token pricing.

```text
Cost per question (USD) =

(Avg. input tokens × Input price per million
+ Avg. output tokens × Output price per million)
÷ 1,000,000
```

```text
Cost per 1,000 questions (INR) =

Cost per question (USD) × 1,000 × USD-to-INR rate
```

Model pricing and currency conversion assumptions are maintained in:

```text
brew-buddy/data/pricing.json
```

The configured exchange-rate assumption is ₹95 per USD.

Model pricing must be verified against Google's official Gemini API pricing before reporting final results.

https://ai.google.dev/gemini-api/docs/pricing

Estimated paid-tier costs may differ from actual charges when using a free-tier API account.

## 14. Testing

### Frontend Tests

```bash
cd product-page
npm test
npm run build
```

Frontend tests cover promotional banner date and visibility logic.

### Backend Tests

```bash
cd brew-buddy
python -m unittest discover -s tests -t .
```

Backend tests use a stub LLM to test application logic without requiring live API requests.

Live answer quality must be verified separately through the evaluation process.

## 15. Dynamic Offer Banner

Promotional offers are controlled through:

```text
product-page/src/data/offer.json
```

The configuration includes:

- Offer title
- Offer message
- Start date
- End date
- Enabled status
- Time zone

The banner automatically becomes hidden outside the configured offer period.

## 16. Security and Safety

- API keys are stored in environment variables.
- The `.env` file is excluded through `.gitignore`.
- The chatbot is instructed not to provide medical advice.
- Unsupported questions are directed towards customer support.
- API errors are handled with appropriate error messages.
- Selected temporary API errors are retried.
- Evaluation includes an estimated spending limit.

## 17. Safe Production Deployment

For deployment to a live e-commerce store:

1. Create a separate development branch.
2. Review changes through pull requests.
3. Deploy a preview version.
4. Test functionality and mobile responsiveness.
5. Run automated tests before deployment.
6. Monitor application performance.
7. Roll back to the previous stable version if required.

The JSON-based configuration also allows product and promotional content to be updated without redesigning the application.

## 18. International Expansion – Dubai

The application can be extended to support Dubai without creating a separate codebase.

A country-specific configuration can manage:

- AED product pricing
- UAE delivery timelines
- Country-specific offers
- Local shipping policies
- English and Arabic content
- Asia/Dubai time zone
- Right-to-left Arabic layout

The retrieval system would also require multilingual improvements to support Arabic questions effectively.

## 19. AI-Assisted Development

AI coding tools were used during the development process.

The repository includes the following documentation:

| File | Purpose |
|---|---|
| AGENTS.md | Project context and AI development instructions |
| AI_NOTES.md | AI mistakes, corrections and development decisions |
| ai-logs/ | Location for actual AI session transcripts |
| PROJECT_PROGRESS.md | Development progress |
| VIDEO_SCRIPT.md | Demonstration walkthrough |

Actual AI session transcripts and personal development decisions must be documented before final submission.

## 20. Current Limitations

- Keyword-based retrieval may miss synonyms and complex questions.
- The chatbot is currently command-line based.
- The frontend and backend are not directly integrated.
- The website does not include cart or checkout functionality.
- Offer visibility depends on the visitor's device clock.
- Real API benchmark results are pending.
- Multilingual retrieval requires further improvement.

## 21. Future Improvements

With one additional week of development, the following improvements would be prioritized:

- Integrate Brew Buddy into the React website.
- Develop a REST API using FastAPI.
- Implement hybrid or embedding-based retrieval.
- Add response caching for repeated questions.
- Improve multilingual support.
- Implement server-side promotional offer validation.
- Add automated answer-quality evaluation.
- Configure GitHub Actions for continuous integration.
- Deploy the application to a cloud platform.

## 22. Conclusion

Daily Brew demonstrates a reusable product-page architecture and a lightweight approach to optimizing AI customer support.

The project separates product content from application logic and uses selective knowledge retrieval to reduce unnecessary AI context.

The final effectiveness of the optimization will be determined through measured token consumption, API costs, response latency and answer-quality evaluation.

## Author

**Himanshu Prajapati**

GitHub: https://github.com/himanshuprajapati07

Developed as part of a Software Engineering Take-Home Assignment.