
# How Robust Are LDA Topic Models?
### AI Research Trends on arXiv

A Data Mining Course Project at **Fudan University · 2026**

**Hayam Moutaoukil (莫桃)**

---

## Overview

Topic models are widely used to discover themes in large collections of scientific publications. However, the topics they produce can depend on random initialization, training data, vocabulary selection, and model choice.

This project investigates the robustness of Latent Dirichlet Allocation (LDA) topic models using a large collection of AI-related arXiv papers.

Using paper titles and abstracts, we explore research topics, examine how they change over time, and evaluate whether the discovered topics remain consistent under different experimental conditions.

### Project at a glance

| | |
|---|---|
| **Dataset** | 695,063 AI-related arXiv papers |
| **Source** | arXiv metadata snapshot, November 2026 |
| **Method** | Latent Dirichlet Allocation (LDA) |
| **Topics** | 50 |
| **Random seeds** | 42, 43, 44, 45 |
| **Comparison model** | Non-negative Matrix Factorization (NMF) |
| **Institution** | Fudan University |
| **Course** | Data Mining |

The dataset represents approximately 21% of the 3,252,452 records in the metadata snapshot used for this project.

---

## Research Questions

This project investigates the following questions:

1. How consistent are LDA topics across different random seeds?
2. How much do topics change when the training data or vocabulary changes?
3. How does NMF compare with LDA in terms of topic stability?
4. Can topic models reveal meaningful changes in AI research trends over time?
5. How well do topic distributions represent arXiv research categories?
6. Are more stable topics easier for humans to interpret?

---

## Methodology

The project follows a sequence of data preparation, model training, and evaluation experiments.

```mermaid
flowchart TD
    A[arXiv Metadata Snapshot] --> B[AI Paper Selection]
    B --> C[Sampling and Bias Checks]
    C --> D[Text Preprocessing]
    D --> E[Dictionary and Corpus Construction]
    E --> F[LDA Training]
    F --> G[Topic Stability Analysis]
    F --> H[Temporal Trend Analysis]
    F --> I[Category Classification]
    F --> J[Human Evaluation]
    E --> K[NMF Comparison]
    K --> G
```

### 1. Dataset preparation

The project uses the public arXiv metadata snapshot and selects AI-related papers from nine categories.

The dataset is examined for sampling bias, and multiple sampling designs are defined for the experiments.

### 2. Text preprocessing

Paper titles and abstracts are prepared for topic modeling. The preprocessing pipeline is implemented in `src/arxiv_preprocess.py`.

### 3. LDA training

LDA models are trained using different experimental designs, vocabulary configurations, and random seeds.

The final model configuration uses:

- 50 topics
- 10 passes
- 50 iterations
- Four random seeds: 42–45
- Single-process training
- Shuffled document order

### 4. Evaluation

The experiments examine topic similarity, coherence, stability across training conditions, temporal trends, classification performance, and human interpretability.

---

## Key Findings

### 1. LDA stability across random seeds

<figure>
  <img src="figures/fig3_stability_designs.png" alt="LDA topic stability across experimental designs">
</figure>

Across random seeds within the same training design, the average top-20 word overlap is approximately **0.30**, compared with a chance-level overlap of approximately **0.05**.

Depending on the training design, 10–18 of the 50 topics are consistently identified across all four seeds at an overlap threshold of 0.3.

### 2. Stability across training designs and vocabularies

<figure>
  <img src="figures/fig2_k_sweep.png" alt="Topic coherence and stability across different topic counts">
</figure>

When comparing all 16 models (four training designs and four seeds), approximately 3.5 of the 50 topics are found consistently across every model, with a range of 2–6 topics.

No topic achieves an overlap threshold of 0.5 across all 16 models.

### 3. LDA versus NMF

<figure>
  <img src="figures/fig4_nmf_vs_lda.png" alt="Comparison of NMF and LDA topic stability">
</figure>

NMF demonstrates higher stability across random seeds, with an average similarity of approximately **0.63**.

However, its agreement with LDA is only approximately **0.27**, similar to the agreement between LDA models trained with different vocabularies.

This suggests that different topic-modeling methods can produce internally stable but substantially different topic representations.

### 4. Changes in AI research trends

<figure>
  <img src="figures/fig5_trend_changes.png" alt="Changes in AI research topic shares over time">
</figure>

The temporal analysis compares topic shares between 2012–2016 and 2021–2025.

The strongest observed changes include:

- **Large Language Models (LLMs):** approximately +7 percentage points.
- **Classical optimization:** approximately −7 percentage points.

The direction of change agrees across four random seeds for 13 of the 15 robust topics, although the magnitude varies.

<figure>
  <img src="figures/fig6_yearly_shares.png" alt="Yearly topic shares in AI research">
</figure>

### 5. Predicting arXiv categories

<figure>
  <img src="figures/fig9_classification.png" alt="Classification performance using topic distributions and TF-IDF">
</figure>

Topic distributions contain useful information about the primary arXiv category of a paper.

The classification results are:

| Features | Macro-F1 |
|---|---:|
| 15 robust topic shares | 0.341 |
| Full TF-IDF | 0.616 |
| Majority-class baseline | 0.044 |

The results suggest that topic distributions capture meaningful category information, although they are less predictive than the full TF-IDF representation.

### 6. Human evaluation

<figure>
  <img src="figures/fig10_human_rating.png" alt="Human evaluation of topic interpretability">
</figure>

Two blind raters evaluated 30 topics using a three-point scale.

| Topic group | Mean coherence rating |
|---|---:|
| Robust topics | 2.70 |
| Non-robust topics | 2.33 |

The difference has a p-value of **0.067**, which does not reach the conventional 0.05 significance threshold.

---

## Dataset Overview

The project examines the distribution of papers across categories and years.

**Papers per year**

[View the papers-per-year figure (PDF)](figures/papers_per_year.pdf)

**Papers per category**

[View the papers-per-category figure (PDF)](figures/papers_per_category.pdf)

---

## Repository Structure

```text
.
├── notebooks/
│   ├── 01-load-and-check.ipynb
│   ├── 02-bias-check.ipynb
│   ├── 03-sampling-designs.ipynb
│   ├── 04-preprocessing.ipynb
│   ├── 05-preprocess-d1.ipynb
│   ├── 06-dictionary-lda-timing.ipynb
│   ├── 07-lda-first-run.ipynb
│   ├── 08-convergence.ipynb
│   ├── 09-chunksize-test.ipynb
│   ├── 10-determinism-test.ipynb
│   ├── 11-parallel-seeds.ipynb
│   ├── 12-seed-similarity.ipynb
│   ├── 13-passes-and-data.ipynb
│   ├── 14-k-sweep-train.ipynb
│   ├── 15-k-sweep-analysis.ipynb
│   ├── 16-full-data-check.ipynb
│   ├── 17-updates-test.ipynb
│   ├── 18-full-data-seeds.ipynb
│   ├── 19-preprocess-all.ipynb
│   ├── 20-build-corpora.ipynb
│   ├── 21-order-test.ipynb
│   ├── 22-grid-d1.ipynb
│   ├── 23-grid-d2.ipynb
│   ├── 24-grid-d3.ipynb
│   ├── 25-grid-d1-m2.ipynb
│   ├── 26-grid-analysis.ipynb
│   ├── 27-nmf.ipynb
│   ├── 28-trends.ipynb
│   ├── 29-cluster-rules-classify.ipynb
│   ├── 30-rating-sheet.ipynb
│   ├── 31-numbers.ipynb
│   └── 32-figures.ipynb
│
├── src/
│   └── arxiv_preprocess.py
│
├── figures/
│   ├── fig2_k_sweep.pdf
│   ├── fig2_k_sweep.png
│   ├── fig3_stability_designs.pdf
│   ├── fig3_stability_designs.png
│   ├── fig4_nmf_vs_lda.pdf
│   ├── fig4_nmf_vs_lda.png
│   ├── fig5_trend_changes.pdf
│   ├── fig5_trend_changes.png
│   ├── fig6_yearly_shares.pdf
│   ├── fig6_yearly_shares.png
│   ├── fig9_classification.pdf
│   ├── fig9_classification.png
│   ├── fig10_human_rating.pdf
│   ├── fig10_human_rating.png
│   ├── fig_design_coherence.pdf
│   ├── fig_design_coherence.png
│   ├── papers_per_category.pdf
│   └── papers_per_year.pdf
│
├── tables/
│   └── robust_topics_table.csv
│
├── DATA.md
├── requirements.txt
└── README.md
```

---

## Notebooks

The notebooks are numbered in the order of the project workflow.

| Notebooks | Description |
|---|---|
| 01–03 | Dataset loading, bias checks, and sampling designs |
| 04–06 | Preprocessing, dictionary construction, and LDA timing |
| 07–13 | Initial LDA experiments, convergence, reproducibility, and training settings |
| 14–18 | Topic-count sweep and full-data training experiments |
| 19–21 | Final preprocessing, corpus construction, and document-order experiment |
| 22–26 | Final LDA training grid and stability analysis |
| 27 | NMF comparison |
| 28 | Temporal trend analysis |
| 29 | Clustering, association rules, and classification |
| 30 | Human evaluation rating sheet |
| 31–32 | Dataset statistics, final numbers, and figures |

---

## Reproducibility

### Dataset

The project uses the public arXiv metadata dataset available through Kaggle.

The dataset file is:

`arxiv-metadata-oai-snapshot.json`

See [DATA.md](DATA.md) for dataset information and access details.

Because the public snapshot is regularly updated, the number of available records may differ when reproducing the project.

### Environment

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### Running the experiments

The notebooks should be executed in numerical order.

The general workflow is:

1. Load and filter the arXiv metadata.
2. Examine sampling bias and define the sampling designs.
3. Preprocess the paper titles and abstracts.
4. Construct dictionaries and corpora.
5. Run the preliminary LDA experiments.
6. Train the final LDA models across the four experimental designs and four seeds.
7. Train the NMF comparison models.
8. Analyze topic stability, coherence, and temporal trends.
9. Run classification, clustering, and association-rule experiments.
10. Generate figures and evaluation results.

### Final LDA configuration

| Parameter | Value |
|---|---|
| Number of topics (K) | 50 |
| Passes | 10 |
| Iterations | 50 |
| Random seeds | 42, 43, 44, 45 |
| Training process | Single process |
| Document order | Shuffled |
| Mini-batch size | ceil(N/3) |

Training can take several hours on Kaggle CPUs. Individual notebooks provide runtime information.

---

## Limitations

Several limitations should be considered when interpreting the results:

- The temporal trend analysis uses LDA and is anchored on one seed (42). Trend directions are checked across four seeds, but not across all training designs.
- K=50 was selected through a sweep on a 60,000-paper subsample. K=35 and K=75 were not rerun under the final training protocol.
- The topic classifier uses 15 robust topics. The TF-IDF classifier reached its 200-iteration limit, so its reported score may be slightly higher if training is continued. Neither classifier was tuned.
- NMF did not fully converge for two of the four seeds because of the 300-iteration limit.
- Clustering and association-rule experiments are exploratory. Only two association rules passed the selected thresholds.
- Human evaluation is limited to 30 topics and two raters.
- Topic shares represent proportions of papers rather than raw paper counts.
- The partial year 2026 is excluded from the temporal comparison windows.

---

## Data and License

The arXiv metadata dataset is distributed under CC0 according to its Kaggle dataset information. Individual arXiv papers retain their own licenses.

This repository does not include the full raw metadata dataset or paper abstracts.

The project code is released under the MIT License. See [LICENSE](LICENSE).

---

## Acknowledgements

This project was completed as part of the Data Mining course at **Fudan University**.

Special thanks to **Professor Dou Dejing** for the course guidance.

Dataset source: Cornell University, arXiv Dataset, available through Kaggle.
