# Development reference: Visa revenue growth

## Question
What was Visa's net revenue in fiscal year 2025 and fiscal year 2024, and what was the percentage increase?

## Source
- Document: visa_2025_annual_report.pdf
- Printed page: 60
- PDF viewer page position: Not yet verified
- Evidence: Net revenue row and corresponding column headings
- Reporting periods: Years ended September 30, 2025 and 2024
- Units: USD millions

## Verified inputs
- Fiscal 2025 net revenue: 40000
- Fiscal 2024 net revenue: 35926

## Calculation
- Absolute increase: 40000 - 35926 = 4074 million USD
- Percentage increase: (4074 / 35926) * 100
- Rounded percentage increase: 11.34%

## Expected result
Visa's net revenue increased from $35,926 million in FY 2024 to $40,000 in FY 2025, an increase of $4,074 million or aprrox 11.34% of growth

## Evaluation role
Manually checked development example
Do not count this example as an unseen final test question

## Extraction observations
- physical page 75 corresponds to printed page 60.
- pypdf preserved the relevant years, units and revenue figures.
- Other pages contain valid supporting evidence too.
- Year columns appear in different orders across tables. (like in page 4 vs page 75)
- Calculated growth from displayed figures is approx 11.34% whereas the report present growth rounded to 11%.

## Exact-phrase retrieval baseline
- Query: NET REVENUE
- Result: 22 matching pages, including verified PDF page 75.
- Query: How much did Visa's net revenue grow in 2025?
- Result: 0 matching pages.
- Limitation: exact-phrase matching misses relevant evidence when the question's wording does not appear verbatim in the document.


## Word-overlap ranking baseline(based on rank_pages.py)
- Query: How much did Visa's net revenue grow in 2025? (my question for all testing)
- Top 5 PDF pages(high scored) : Page 21, 43, 4, 6, 7
- Pages 21 and 43 scored 5 but did not contain the required revenue figures or actual year-over-year increase.
- Page 4 ranked third and contained both required revenue figures.
- Verified statement i.e. Page 75 scored 4 and was outside the top five.
- our current methosd is unique-word overlapping scoring(jaccard index)


## Observed Limitation
Matching all query words does not establish that a page answers the question. Words can occur in unrelated contexts on the same page. Equal scores are resolved by page number, not evidence quality.
- RAG needs evidence that supports the answer, not just matching words.

## BM25 baseline
- Same question and 136-page collection.
- Top five PDF pages: 21, 44, 22, 60, 61.
- Pages 21, 44, and 22 discuss related topics but do not answer the question about actual 2025 revenue growth.
- Pages 60 and 61 contain the required revenue figures.
- First supporting result: rank 4, versus rank 3 for word overlap.
- BM25 did not improve first-supporting-result rank on this example.

## Additional failure observations
- Related financial language is not sufficient evidence.
- Market opportunity figures must not be mistaken for company revenue.
- BM25 does not require every query word to match.
- One development question cannot establish overall retrieval quality.

## BM25 wording-sensitivity check
- Original question: first supporting evidence at rank 4.
- Rephrased question naming both years: supporting evidence at rank 1.
- Keywords "Visa net revenue 2024 2025": supporting evidence at rank 1.
- The same underlying information need produced different rankings.
- Several query terms changed, so no single cause was isolated.
- These are variations of one development example, not three independent test questions. Keep all results, including the weaker original resul

## Question 2: Net income

Question: What was Visa's net income in fiscal 2025?

Expected answer: $20,058 million.
Source: visa_2025_annual_report.pdf
Evidence: PDF page 75, printed page 60.
Table: Consolidated Statements of Operations.
Row: Net income. Column: 2025.

BM25 top 5 pages: Not tested yet.

Rank 2 check — PDF page 103 (printed page 88):
Mentions consolidated net income but does not give its value.
The $2,424 million table total refers to assets, not net income.
Neither of the first two results supports the answer.
Ranks 3–5 have not been checked yet.

Rank 3 check — PDF page 63:
Reports non-operating income and effective income tax rates.
The $200 million figure is not total net income.
No supporting answer found in the first three results.

Rank 4 — PDF page 102: Derivatives and hedging figures; no total net income.
Rank 5 — PDF page 30: Business overview and workforce; no total net income.

Result: No supporting evidence in the top five retrieved pages.
Hit@5 = 0 for this question.
Verified evidence exists on PDF page 75: $20,058 million.

Limitation: This result concerns one question, not overall BM25 performance.


Verified evidence page 75 ranked 33rd out of 136 pages.
It's BM25 score was approx 4.995
no supporting evidence was found in the top five results (Hit@5 = 0)
Other supporting pages may exist outside the inspected results.


## Initial automatic chunking

- Prepared 136 PDF pages and created 304 chunks.
- Grouped complete lines within each page, up to 400 text tokens.
- Counted tokens using the BGE small English v1.5 tokenizer.
- PDF page 75 produced chunk 169 (385 tokens) and chunk 170 (162 tokens).
- Chunk 169 keeps net income together with the years and units.
- Chunk 170 starts midway through a table section and lacks its year, unitand section headings.
- These observations cover page 75; other chunks still need inspection.
- Individual lines exceeding 400 tokens currently stop the script.

## Initial embedding test

- Tested the embedding model using two sentences about Visa's financial data.
- Stored both sentences in a Python list called texts.
- Used model.encode() to generate an embedding for each sentence.
- Enabled normalize_embeddings=True to normalize the generated embedding vectors.
- Confirmed that the model produces two embeddings, one for each input sentence.
- The resulting embedding array has a shape of (2, 384), representing two sentences with 384 dimensions each.
- The original sentence order is preserved in the resulting embeddings.
- This was a small test to verify embedding generation before processing all 304 chunks.

## Initial semantic search result

- Question: What was Visa's net income in fiscal 2025?
- Method: BGE small English v1.5, normalized embeddings,
  query retrieval instruction, cosine similarity over 304 chunks.
- Verified evidence retrieved at rank 1: chunk 169, PDF page 75.
- Supported answer: GAAP net income of $20,058 million.
- PDF pages 80 and 4 also support this value.
- Results also include related passages that do not answer the question.
- Page 4 contains both GAAP and non-GAAP figures, requiring careful labeling.
- This is one development question, not evidence of overall performance.
- Earlier BM25 used whole pages, so this is not a controlled comparison.

## BM25 vs. semantic search on the same chunks

**Question:** What was Visa's net income in fiscal 2025?  
**Verified answer:** $20,058 million, from the Consolidated Statements of Operations on PDF page 75.

Both methods searched the same 304 chunks and returned five results.

| Method | First supporting result | Hit@5 |
|---|---|---:|
| BM25 | No supporting passage in the top five | 0 |
| BGE semantic search | Rank 1, chunk 169, PDF page 75 | 1 |

BM25 ranked PDF page 103 second. The passage mentions consolidated net income, but its table reports assets by region. A system that copied a nearby dollar figure could answer with the wrong metric.

This comparison covers one development question. The next evaluation should check several questions with verified answers and source pages.