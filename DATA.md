# Data

## Source
Cornell University, **arXiv Dataset** (metadata snapshot), on Kaggle:
https://www.kaggle.com/datasets/Cornell-University/arxiv
File used: `arxiv-metadata-oai-snapshot.json` (accessed November 2026). The file is updated regularly.

The metadata is described as CC0 1.0 on the dataset card of a public mirror. The papers themselves keep their own licences. This repository therefore contains **no abstracts and no raw data**.

## What the code builds from it
1. **AI subset.** All papers with at least one of the categories `cs.AI, cs.LG, cs.CL, cs.CV, cs.NE, cs.MA, cs.IR, cs.RO, stat.ML`: 695,063 of 3,252,452 records. The date is that of the first version (v1). Columns: `id, year, month, date_source, categories, primary_category, title, abstract, n_words_abstract`.
2. **Analysis window.** 2010 to 2026: 689,191 papers.
3. **Training designs** (fixed seed, cap 15,000 papers per year for D1 and D2):
   - D1: year-balanced sample (186,155 papers)
   - D2: year-balanced, AI-primary papers only (177,977)
   - D3: random sample without balancing (186,155)
   - D1 + M2: D1 with a stricter vocabulary
   All models are evaluated on one common held-out set from D1.

## Files that are NOT in the repository (too large or raw text)
The subset CSV (about 323 MB), the tokenised texts, the corpora, the dictionaries and the trained models. They are recreated by the notebooks. Always read the `id` column as text (`dtype={'id': str}`).
