# How Robust Are LDA Topic Models?

### A Stability Analysis of AI Research Trends on arXiv

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/RESEARCH-DATA%20MINING-6366f1?style=for-the-badge](https://img.shields.io/badge/RESEARCH-DATA%20MINING-6366f1?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/UNIVERSITY-FUDAN-2563eb?style=for-the-badge](https://img.shields.io/badge/UNIVERSITY-FUDAN-2563eb?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/YEAR-2026-64748b?style=for-the-badge](https://img.shields.io/badge/YEAR-2026-64748b?style=for-the-badge)" />
\</p>

\<p align="center">
&#x20; \<strong>695,063 publications \&nbsp;·\&nbsp; 16 LDA models \&nbsp;·\&nbsp; 4 random seeds \&nbsp;·\&nbsp; 50 topics\</strong>
\</p>

\<p align="center">
&#x20; \<em>Can we trust the topics discovered by an unsupervised learning model?\</em>
\</p>

---

## Overview

Topic modeling is widely used to discover hidden themes in large collections of documents. However, the topics produced by these models are not necessarily reliable: changing a random seed, training sample, vocabulary, or model architecture can lead to substantially different results.

This project investigates the **robustness and reproducibility of topic modeling** through a large-scale analysis of AI-related research publications from arXiv.

Using approximately **695,063 AI-related papers**, this study examines whether discovered topics remain consistent under different experimental conditions, whether they reveal meaningful research trends, and whether their stability corresponds to human interpretability.

Rather than assuming that every generated topic represents a meaningful research area, the project treats stability as an essential part of evaluating topic-model quality.

### Research objectives

- **Stability:** Measure how consistently LDA discovers similar topics across random seeds.
- **Sensitivity:** Investigate the influence of training samples, vocabulary choices, and experimental configurations.
- **Model comparison:** Compare LDA with Non-negative Matrix Factorization (NMF).
- **Temporal analysis:** Identify emerging and declining AI research areas.
- **Semantic evaluation:** Examine whether stable topics are more interpretable to human evaluators.
- **Predictive usefulness:** Evaluate whether topic distributions retain information about arXiv research categories.

## At a glance

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Papers-695%2C063-6366f1?style=flat-square](https://img.shields.io/badge/Papers-695%2C063-6366f1?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/LDA%20models-16-2563eb?style=flat-square](https://img.shields.io/badge/LDA%20models-16-2563eb?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Random%20seeds-4-0891b2?style=flat-square](https://img.shields.io/badge/Random%20seeds-4-0891b2?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Topics-50-7c3aed?style=flat-square](https://img.shields.io/badge/Topics-50-7c3aed?style=flat-square)" />
\</p>

| Property                | Description                                 |
| :---------------------- | :------------------------------------------ |
| Dataset                 | Cornell University — arXiv Dataset (Kaggle) |
| Original records        | 3,252,452                                   |
| AI-related publications | 695,063                                     |
| Dataset proportion      | Approximately 21%                           |
| Text features           | Titles and abstracts                        |
| Research categories     | Nine selected AI-related categories         |
| Metadata snapshot       | November 2026                               |
| Main framework          | Gensim                                      |
| Main model              | Latent Dirichlet Allocation (LDA)           |
| Comparison model        | Non-negative Matrix Factorization (NMF)     |
| Execution environment   | Kaggle CPU                                  |

*The dataset consists of public arXiv metadata, not downloaded full-text papers.*

## Research questions

|  ID | Research question                                                                                            |
| :-: | :----------------------------------------------------------------------------------------------------------- |
| RQ1 | How stable are LDA topics across different random seeds?                                                     |
| RQ2 | How sensitive are discovered topics to changes in sampling designs and vocabulary?                           |
| RQ3 | Does an alternative topic-modeling approach, NMF, produce more consistent topics?                            |
| RQ4 | Which AI research topics exhibit robust temporal trends?                                                     |
| RQ5 | Do more stable topics correspond to greater human interpretability and preserve useful category information? |

---

# Results & findings

The experiments reveal an important distinction: a topic model can produce recognizable topics without necessarily producing reproducible ones.

## 01. Topic stability across random seeds

\<p align="center">
&#x20; \<img src="figures/fig3_stability_designs.png" width="100%" alt="LDA topic stability across experimental designs and random seeds" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig3_stability_designs.pdf">View full-resolution PDF\</a>\</sub>
\</p>

**Top-20 word overlap: approximately 0.30**, compared with an estimated chance-level overlap of approximately 0.05.

Within a single training design, 10–18 of the 50 topics are consistently recovered across all four seeds at an overlap threshold of 0.30.

However, consistency across random seeds does not necessarily imply consistency across experimental configurations.

## 02. Sensitivity to model selection and experimental design

\<p align="center">
&#x20; \<img src="figures/fig2_k_sweep.png" width="100%" alt="LDA topic number selection and K sweep results" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig2_k_sweep.pdf">View full-resolution PDF\</a>\</sub>
\</p>

The topic-number sweep evaluates K = 20, 35, 50, 75, 100 and 150 using a 60,000-paper subsample.

The final experiments use K = 50, selected through this preliminary evaluation.

Across all 16 LDA models, only approximately **3.5 of 50 topics** are recovered in every model on average (range: 2–6). No topic survives across all configurations at the stricter 0.50 overlap threshold.

\<p align="center">
&#x20; \<img src="figures/fig_design_coherence.png" width="100%" alt="Topic coherence across experimental designs" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig_design_coherence.pdf">View full-resolution PDF\</a>\</sub>
\</p>

## 03. LDA versus NMF

\<p align="center">
&#x20; \<img src="figures/fig4_nmf_vs_lda.png" width="100%" alt="Comparison of topic similarity between NMF and LDA" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig4_nmf_vs_lda.pdf">View full-resolution PDF\</a>\</sub>
\</p>

| Comparison              | Mean similarity |
| :---------------------- | --------------: |
| NMF across random seeds |            0.63 |
| LDA versus NMF          |            0.27 |

NMF demonstrates greater consistency between random seeds in the tested configurations. Nevertheless, its topics do not closely align with those produced by LDA.

A more stable model is not necessarily discovering the same underlying representation.

## 04. Emerging and declining AI research areas

\<p align="center">
&#x20; \<img src="figures/fig5_trend_changes.png" width="100%" alt="Changes in AI research topic shares between early and late periods" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig5_trend_changes.pdf">View full-resolution PDF\</a>\</sub>
\</p>

**13 of 15 robust topics** agree on their trend direction across four random seeds.

Two particularly notable trends emerge when comparing the 2012–2016 and 2021–2025 periods:

| Research area          |              Change in topic share |
| :--------------------- | ---------------------------------: |
| Large language models  | Approximately +7 percentage points |
| Classical optimization | Approximately -7 percentage points |

The direction of the trends is more consistent than their estimated magnitudes.

\<p align="center">
&#x20; \<img src="figures/fig6_yearly_shares.png" width="100%" alt="Yearly distribution of research topic shares" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig6_yearly_shares.pdf">View full-resolution PDF\</a>\</sub>
\</p>

## 05. Predictive usefulness of topic representations

\<p align="center">
&#x20; \<img src="figures/fig9_classification.png" width="100%" alt="Macro-F1 classification performance using topic shares and TF-IDF" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig9_classification.pdf">View full-resolution PDF\</a>\</sub>
\</p>

The discovered topics are also evaluated as features for predicting the primary arXiv category of papers published between 2023 and 2025.

| Approach                | Macro-F1 |
| :---------------------- | -------: |
| 15 robust topic shares  |    0.341 |
| Full TF-IDF features    |    0.616 |
| Majority-class baseline |    0.044 |

The topic distributions retain meaningful category information, although they are less predictive than the full TF-IDF representation.

## 06. Human interpretability

\<p align="center">
&#x20; \<img src="figures/fig10_human_rating.png" width="100%" alt="Human coherence ratings for robust and non-robust topics" />
\</p>

\<p align="center">
&#x20; \<sub>\<a href="figures/fig10_human_rating.pdf">View full-resolution PDF\</a>\</sub>
\</p>

| Topic group       | Mean coherence |
| :---------------- | -------------: |
| Robust topics     |           2.70 |
| Non-robust topics |           2.33 |

**Evaluation details:**

- Rating scale: 1–3
- Topics evaluated: 30
- Human evaluators: 2
- Statistical test: p = 0.067

Robust topics received higher average coherence ratings. However, the difference was not statistically significant at the conventional 0.05 level.

---

# Dataset exploration

The selected arXiv publications are examined across time and research categories before model training.

\<p align="center">
&#x20; \<img src="figures/papers_per_year.pdf" width="100%" alt="Number of selected arXiv papers per year" />
\</p>

\<p align="center">
&#x20; \<sub>Publication distribution over time\</sub>
\</p>

\<p align="center">
&#x20; \<img src="figures/papers_per_category.pdf" width="100%" alt="Number of selected arXiv papers by category" />
\</p>

\<p align="center">
&#x20; \<sub>Distribution of selected AI-related research categories\</sub>
\</p>

*These two dataset figures are available in PDF format.*

---

# Methodology

The experimental pipeline combines large-scale text preprocessing, unsupervised learning, robustness analysis, and downstream evaluation.

```mermaid
flowchart TD
    A["arXiv Metadata Snapshot"] --> B["AI Paper Selection"]
    B --> C["Bias Assessment"]
    C --> D["Text Preprocessing"]
    D --> E["Sampling Designs"]
    E --> F["Vocabulary & Corpus Construction"]
    F --> G["LDA Training Grid"]
    F --> H["NMF Training"]
    G --> I["Topic Stability Analysis"]
    H --> I
    I --> J["Temporal Trend Analysis"]
    I --> K["Clustering & Classification"]
    I --> L["Human Interpretability"]
    J --> M["Robustness Assessment"]
    K --> M
    L --> M
```

### 1. Data collection and selection

The study begins with the public arXiv metadata snapshot. Publications are filtered using nine selected AI-related categories.

Titles and abstracts are used as the primary textual input.

### 2. Text preprocessing

The preprocessing stage includes:

- Text normalization.
- Tokenization.
- Stop-word removal.
- Vocabulary construction.
- Dictionary and corpus generation.

The preprocessing pipeline is frozen before being applied to the full analysis window to maintain consistency.

The reusable implementation is available in [`src/arxiv_preprocess.py`](src/arxiv_preprocess.py).

### 3. Experimental sampling

Three primary training designs are used:

- **D1:** Year-balanced sampling.
- **D2:** AI-primary-category-only sampling.
- **D3:** Random sampling.

A second vocabulary configuration is also evaluated through D1 with M2, resulting in four experimental configurations overall.

### 4. Topic modeling

The main experiments use Gensim's `LdaModel`, with 50 topics per model.

The experimental grid includes:

- Four configurations.
- Four random seeds (42–45).
- 16 final LDA models.
- A separate NMF comparison.

### 5. Robustness evaluation

Topic similarity is evaluated using top-20 word overlap.

The analysis examines consistency:

- Between random seeds.
- Within individual training designs.
- Across sampling configurations.
- Across vocabulary configurations.
- Between LDA and NMF.

### 6. Downstream evaluation

The discovered topics are further investigated through:

- Temporal topic-share analysis.
- Early-versus-late research trend comparisons.
- Bootstrap analysis.
- Topic clustering.
- Association rule mining.
- Category classification.
- Human interpretability assessment.

---

# Experimental configuration

| Parameter                   | Final setting     |
| :-------------------------- | :---------------- |
| Main algorithm              | Gensim `LdaModel` |
| Number of topics (K)        | 50                |
| Sampling designs            | 3 primary designs |
| Experimental configurations | 4                 |
| Random seeds                | 42, 43, 44, 45    |
| Final LDA models            | 16                |
| Passes                      | 10                |
| Inner iterations            | 50                |
| Processes                   | Single process    |
| Document order              | Shuffled          |
| Mini-batch size             | `ceil(N / 3)`     |

The final training protocol uses fixed random seeds and consistent preprocessing to make comparisons between configurations meaningful.

---

# Repository structure

```text
.
├── notebooks/
│   ├── 01-load-and-check.ipynb
│   ├── 02-bias-check.ipynb
│   ├── 03-sampling-designs.ipynb
│   ├── ...
│   └── 32-figures.ipynb
│
├── src/
│   └── arxiv_preprocess.py
│
├── figures/
│   ├── fig2_k_sweep.png / .pdf
│   ├── fig3_stability_designs.png / .pdf
│   ├── fig4_nmf_vs_lda.png / .pdf
│   ├── fig5_trend_changes.png / .pdf
│   ├── fig6_yearly_shares.png / .pdf
│   ├── fig9_classification.png / .pdf
│   ├── fig10_human_rating.png / .pdf
│   ├── fig_design_coherence.png / .pdf
│   ├── papers_per_category.pdf
│   └── papers_per_year.pdf
│
├── tables/
│   └── robust_topics_table.csv
│
├── DATA.md
├── requirements.txt
├── LICENSE
└── README.md
```

# Notebook guide

The repository contains 32 notebooks, organized into six experimental stages.

\<details> \<summary>\<strong>01 — Data collection and preparation\</strong> · Notebooks 01–06\</summary>

| Notebook                                                             | Purpose                                        |
| :------------------------------------------------------------------- | :--------------------------------------------- |
| [01-load-and-check](notebooks/01-load-and-check.ipynb)               | Loads the arXiv snapshot and selects AI papers |
| [02-bias-check](notebooks/02-bias-check.ipynb)                       | Audits subset and sampling bias                |
| [03-sampling-designs](notebooks/03-sampling-designs.ipynb)           | Defines D1, D2 and D3                          |
| [04-preprocessing](notebooks/04-preprocessing.ipynb)                 | Preprocessing pilot                            |
| [05-preprocess-d1](notebooks/05-preprocess-d1.ipynb)                 | Final preprocessing pipeline                   |
| [06-dictionary-lda-timing](notebooks/06-dictionary-lda-timing.ipynb) | Builds vocabularies and evaluates LDA timing   |

\</details>

\<details> \<summary>\<strong>02 — Model exploration and preliminary experiments\</strong> · Notebooks 07–13\</summary>

| Notebook                                                   | Purpose                                  |
| :--------------------------------------------------------- | :--------------------------------------- |
| [07-lda-first-run](notebooks/07-lda-first-run.ipynb)       | Initial LDA training                     |
| [08-convergence](notebooks/08-convergence.ipynb)           | Convergence experiments                  |
| [09-chunksize-test](notebooks/09-chunksize-test.ipynb)     | Mini-batch size experiments              |
| [10-determinism-test](notebooks/10-determinism-test.ipynb) | LDA reproducibility tests                |
| [11-parallel-seeds](notebooks/11-parallel-seeds.ipynb)     | Multi-seed training experiments          |
| [12-seed-similarity](notebooks/12-seed-similarity.ipynb)   | Preliminary topic similarity analysis    |
| [13-passes-and-data](notebooks/13-passes-and-data.ipynb)   | Effects of passes and training data size |

\</details>

\<details>
\<summary>\<strong>03 — Hyperparameter selection and final training\</strong> · Notebooks 14–25\</summary>

| Notebook                                                   | Purpose                                             |
| :--------------------------------------------------------- | :-------------------------------------------------- |
| [14-k-sweep-train](notebooks/14-k-sweep-train.ipynb)       | Trains models for K = 20, 35, 50, 75, 100, 150      |
| [15-k-sweep-analysis](notebooks/15-k-sweep-analysis.ipynb) | Evaluates coherence and stability across K          |
| [16-full-data-check](notebooks/16-full-data-check.ipynb)   | Full training-set validation                        |
| [17-updates-test](notebooks/17-updates-test.ipynb)         | Investigates model update counts                    |
| [18-full-data-seeds](notebooks/18-full-data-seeds.ipynb)   | Full-data experiments across seeds                  |
| [19-preprocess-all](notebooks/19-preprocess-all.ipynb)     | Preprocesses the complete analysis window           |
| [20-build-corpora](notebooks/20-build-corpora.ipynb)       | Constructs training, held-out and coherence corpora |
| [21-order-test](notebooks/21-order-test.ipynb)             | Compares chronological and shuffled document order  |
| [22-grid-d1](notebooks/22-grid-d1.ipynb)                   | Final D1 training                                   |
| [23-grid-d2](notebooks/23-grid-d2.ipynb)                   | Final D2 training                                   |
| [24-grid-d3](notebooks/24-grid-d3.ipynb)                   | Final D3 training                                   |
| [25-grid-d1-m2](notebooks/25-grid-d1-m2.ipynb)             | Final D1 training with vocabulary M2                |

\</details>

\<details>
\<summary>\<strong>04 — Robustness and model comparison\</strong> · Notebooks 26–27\</summary>

| Notebook                                             | Purpose                                                                 |
| :--------------------------------------------------- | :---------------------------------------------------------------------- |
| [26-grid-analysis](notebooks/26-grid-analysis.ipynb) | Analyzes stability and coherence across seeds, designs and vocabularies |
| [27-nmf](notebooks/27-nmf.ipynb)                     | NMF comparison experiments                                              |

\</details>

\<details> \<summary>\<strong>05 — Research trends and downstream evaluation\</strong> · Notebooks 28–29\</summary>

| Notebook                                                               | Purpose                                                              |
| :--------------------------------------------------------------------- | :------------------------------------------------------------------- |
| [28-trends](notebooks/28-trends.ipynb)                                 | Topic shares, temporal trends, bootstrap analysis and seed agreement |
| [29-cluster-rules-classify](notebooks/29-cluster-rules-classify.ipynb) | Topic clustering, association rules and classification               |

\</details>

\<details> \<summary>\<strong>06 — Human evaluation and visualization\</strong> · Notebooks 30–32\</summary>

| Notebook                                           | Purpose                                                       |
| :------------------------------------------------- | :------------------------------------------------------------ |
| [30-rating-sheet](notebooks/30-rating-sheet.ipynb) | Generates the blind human-evaluation sheet                    |
| [31-numbers](notebooks/31-numbers.ipynb)           | Dataset statistics and proposal figures                       |
| [32-figures](notebooks/32-figures.ipynb)           | Generates research figures and TF-IDF classification baseline |

\</details>

---

# Robust topic results

The extracted robust-topic results are also available as a standalone CSV file:

[**View robust_topics_table.csv**](tables/robust_topics_table.csv)

This file contains the topic-level results used in the robustness and trend analyses.

---

# Limitations and considerations

The results should be interpreted in light of several experimental limitations.

1. **Trend analysis:** Uses LDA with seed 42 as the anchor. Trend directions are checked across four seeds, but not across all experimental configurations.
2. **Topic selection:** K = 50 was selected through a sweep on a 60,000-paper subsample. K = 35 and K = 75 were not rerun under the final training protocol.
3. **Classification:** The topic classifier uses only 15 robust topics. The TF-IDF classifier reached its 200-iteration limit, and neither classifier was tuned.
4. **NMF convergence:** Two of the four NMF runs did not fully converge within the 300-iteration limit.
5. **Association rules:** Only two rules passed the selected thresholds; the analysis is exploratory.
6. **Human evaluation:** The evaluation covers 30 topics and only two raters. The observed coherence difference was not statistically significant.
7. **Temporal coverage:** Topic shares represent the proportion of papers assigned to topics, not absolute publication counts. The 2026 data is partial and excluded from the trend windows.

These limitations are important when distinguishing exploratory observations from conclusions supported by consistent evidence.

---

# Reproducibility

## Requirements

- Python environment compatible with the dependencies in `requirements.txt`.
- Kaggle notebook environment.
- CPU runtime (GPU is not required for the documented experiments).
- Access to the public arXiv metadata snapshot.

## Installation

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_REPOSITORY_NAME>

pip install -r requirements.txt
```

## Dataset preparation

Download the public [arXiv Dataset from Kaggle](https://www.kaggle.com/datasets/Cornell-University/arxiv), provided by Cornell University.

The required metadata file is:

```text
arxiv-metadata-oai-snapshot.json
```

Refer to [`DATA.md`](DATA.md) for dataset access, filtering, and preparation details.

## Execution order

The notebooks are numbered according to their experimental dependencies. For a complete reproduction, execute them in numerical order.

The final training and analysis stages require substantial CPU time. Individual notebooks document their own runtime and generated outputs.

**Important:** The arXiv snapshot is updated periodically. Rebuilding the dataset using a newer snapshot may produce slightly different counts and experimental results.

---

# Data and licensing

- **Dataset:** [arXiv Dataset — Kaggle](https://www.kaggle.com/datasets/Cornell-University/arxiv)
- **Data description:** [`DATA.md`](DATA.md)
- **Code license:** MIT ([`LICENSE`](LICENSE))
- **Metadata license:** CC0 as indicated by the dataset card. Individual papers retain their respective licenses.

No raw abstracts or other original arXiv metadata records are redistributed in this repository.

---

# Acknowledgements

**Course instructor:** Prof. Dou Dejing (窦德静)
**Institution:** Fudan University
**Dataset:** Cornell University, arXiv Dataset (Kaggle)

---

\<p align="center">   \<strong>Exploring the reliability of unsupervised learning, one topic at a time.\</strong>   \<br/>   \<sub>Hayam Moutaoukil · 莫桃 · 2026\</sub> \</p>
