# How robust are LDA topic models? AI research trends on arXiv

Data Mining course project (Fudan University, 2026). Author: Hayam (莫桃).

This project mines the titles and abstracts of **695,063 AI-related arXiv papers** (about 21% of the 3,252,452 records in the public arXiv metadata snapshot, accessed November 2026) to find research topics, follow how they rise and fall over time, and, above all, to test **how much of this can be trusted**. Topic models are random and sensitive to their settings, so a topic or a trend is reported as a finding only if it survives changes of random seed, training sample, vocabulary and model family.

> Status: course project. All numbers below come from the notebooks in this repository.

## Main results

| Question | Result |
|---|---|
| Are LDA topics stable across seeds? | Top-20 word overlap between seeds is about 0.30, against a chance level of about 0.05. Within one training design, 10 to 18 of 50 topics are found in all four seeds (overlap >= 0.3). |
| ...across designs and vocabularies? | Across all 16 models (4 designs x 4 seeds) only about 3.5 of 50 topics (range 2 to 6) are found everywhere, and none at overlap >= 0.5. |
| Does the model family matter? | NMF is more stable between seeds (0.63) but agrees with LDA only about as much as two LDA models with different vocabularies (0.27). |
| Which trends are robust? | Direction agrees across four seeds for 13 of the 15 robust topics. Strongest: large language models up (about +7 percentage points of share, 2012-16 vs 2021-25), classical optimization down (about -7). Sizes vary between seeds. |
| Do topics keep category information? | Macro-F1 for predicting the primary arXiv category on 2023-2025 papers: 0.341 from 15 topic shares, 0.616 from full TF-IDF, 0.044 for always predicting the most common class. |
| Do humans find robust topics clearer? | Mean coherence 2.70 (robust) vs 2.33 (not robust) on a 1-3 scale, two blind raters, 30 topics, p = 0.067 (not significant). |

## Limits (please read)

- The trend analysis uses LDA only and is anchored on one seed (seed 42); its direction is checked across four seeds, not across all designs.
- K = 50 was chosen in a sweep on a 60,000-paper subsample; K = 35 and 75 were not rerun under the final training protocol.
- The topic classifier uses only the 15 robust topics. The TF-IDF classifier stopped at its 200-iteration limit, so its score may be slightly higher. Neither classifier was tuned.
- NMF is not fully converged for two of four seeds (300-iteration limit).
- Clustering and association rules are exploratory. Only two association rules passed the thresholds.
- The human rating is small (30 topics, 2 raters).
- Topic shares are shares of papers, not paper counts. 2026 is a partial year and is excluded from the trend windows.

## Repository layout

```
notebooks/    Kaggle notebooks, numbered in the order they were run
src/          reusable Python modules (preprocessing)
figures/      figures used in the presentation and report (PDF and PNG)
tables/       small result tables (CSV)
DATA.md       where the data comes from and how to rebuild it
requirements.txt
```

## How to reproduce

1. Get the data: the public **arXiv Dataset** on Kaggle (Cornell University), file `arxiv-metadata-oai-snapshot.json`. See `DATA.md`. The snapshot is updated regularly, so numbers can differ slightly with a newer snapshot.
2. Run the notebooks in numeric order on Kaggle (CPU). The order is: load and filter the data, define the sampling designs, preprocess, build dictionaries and corpora, train the LDA grid, train NMF, then the analyses (trends, clustering, rules, classification, rating sheet) and the figures.
3. The final training protocol is: shuffled documents, gensim `LdaModel` (single process, fixed seed), mini-batches of ceil(N/3) documents, 10 passes, 50 inner iterations, K = 50, seeds 42 to 45.

Training takes hours in total on Kaggle CPUs; each notebook states its own running time.

## Data and licence

- The arXiv metadata is distributed as CC0 on the dataset card; individual papers keep their own licences. **No abstracts or other raw data are stored in this repository.**
- Code: MIT licence (see `LICENSE`).

## Acknowledgements

Course instructor: Prof. Dou. Dejing
Data: Cornell University, *arXiv Dataset*, Kaggle.
