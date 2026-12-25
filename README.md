
<!--                    PROJECT COVER                       -->

<div align="center">

<br>

<img src="https://img.shields.io/badge/FUDAN_UNIVERSITY-2026-6675D9?style=for-the-badge&labelColor=17213B" />
<img src="https://img.shields.io/badge/DATA_MINING-RESEARCH-9B8AE8?style=for-the-badge&labelColor=17213B" />
<img src="https://img.shields.io/badge/METHOD-LDA-6B9DD6?style=for-the-badge&labelColor=17213B" />

<br><br>

# How Robust Are<br> LDA Topic Models?

### AI Research Trends on arXiv

<br>

*Investigating topic stability, reproducibility, and the evolution of artificial intelligence research.*

<br>

**Hayam Moutaoukil (莫桃)**

Fudan University · Data Mining Course Project · 2026

<br>

</div>

---

<!--                    RESEARCH SNAPSHOT                   -->

<div align="center">

## THE PROJECT AT A GLANCE

</div>

<table>
<tr>
<td align="center" width="33%">

### 695,063

**AI-related papers**

</td>
<td align="center" width="33%">

### 50

**LDA topics**

</td>
<td align="center" width="33%">

### 16

**LDA models**

</td>
</tr>
<tr>
<td align="center" width="33%">

### 4

**Random seeds**

</td>
<td align="center" width="33%">

### 4

**Training designs**

</td>
<td align="center" width="33%">

### 1

**NMF comparison method**

</td>
</tr>
</table>

<br>
</div>
| Research specification | Details |
|:---|:---|
| Dataset | 695,063 AI-related arXiv papers |
| Source | arXiv metadata snapshot, November 2026 |
| Method | Latent Dirichlet Allocation (LDA) |
| Number of topics | 50 |
| Random seeds | 42, 43, 44, 45 |
| Comparison model | Non-negative Matrix Factorization (NMF) |
| Institution | Fudan University |
| Course | Data Mining |

The dataset represents approximately **21%** of the 3,252,452 records in the metadata snapshot used for this project.
<div align="center">
---

<!--                      CONTENTS                          -->

## Navigation
</div>
| | Section | Description |
|:---:|:---|:---|
| 01 | [Overview](#01--overview) | Research motivation and objectives |
| 02 | [Research Questions](#02--research-questions) | Six questions investigated |
| 03 | [Methodology](#03--methodology) | Data preparation, training, and evaluation |
| 04 | [Key Findings](#04--key-findings) | Experimental results and visualizations |
| 05 | [Dataset Overview](#05--dataset-overview) | Dataset distributions |
| 06 | [Repository Structure](#06--repository-structure) | Project organization |
| 07 | [Notebooks](#07--notebooks) | Experimental workflow |
| 08 | [Reproducibility](#08--reproducibility) | Dataset, environment, and execution |
| 09 | [Limitations](#09--limitations) | Experimental limitations |
| 10 | [Data and License](#10--data-and-license) | Data and licensing information |
| 11 | [Acknowledgements](#11--acknowledgements) | Academic acknowledgements |
<div align="center">
---

<!--                       OVERVIEW                         -->

# 01 · Overview

### Why study topic-model robustness?

Topic models are widely used to discover themes in large collections of scientific publications. However, the topics they produce can depend on random initialization, training data, vocabulary selection, and model choice.

This project investigates the robustness of **Latent Dirichlet Allocation (LDA)** topic models using a large collection of AI-related arXiv papers.

Using paper titles and abstracts, we explore research topics, examine how they change over time, and evaluate whether the discovered topics remain consistent under different experimental conditions.

The project brings together several complementary analyses:

- Topic stability across random seeds.
- Sensitivity to training data and vocabulary.
- Comparison between LDA and NMF.
- Temporal analysis of AI research trends.
- Prediction of arXiv research categories.
- Human evaluation of topic interpretability.

---

<!-- ====================================================== -->
<!--                   RESEARCH QUESTIONS                  -->
<!-- ====================================================== -->

# 02 · Research Questions

The investigation is organized around six research questions.

<table>
<tr>
<td width="65">

**RQ 01**

</td>
<td>

How consistent are LDA topics across different random seeds?

</td>
</tr>
<tr>
<td>

**RQ 02**

</td>
<td>

How much do topics change when the training data or vocabulary changes?

</td>
</tr>
<tr>
<td>

**RQ 03**

</td>
<td>

How does NMF compare with LDA in terms of topic stability?

</td>
</tr>
<tr>
<td>

**RQ 04**

</td>
<td>

Can topic models reveal meaningful changes in AI research trends over time?

</td>
</tr>
<tr>
<td>

**RQ 05**

</td>
<td>

How well do topic distributions represent arXiv research categories?

</td>
</tr>
<tr>
<td>

**RQ 06**

</td>
<td>

Are more stable topics easier for humans to interpret?

</td>
</tr>
</table>

---

<!--                      METHODOLOGY                       -->

# 03 · Methodology

The project follows a sequence of data preparation, model training, and evaluation experiments.

### Research workflow

```mermaid
flowchart TD
    A["arXiv Metadata Snapshot"] --> B["AI Paper Selection"]
    B --> C["Sampling and Bias Checks"]
    C --> D["Text Preprocessing"]
    D --> E["Dictionary and Corpus Construction"]
    E --> F["LDA Training"]
    F --> G["Topic Stability Analysis"]
    F --> H["Temporal Trend Analysis"]
    F --> I["Category Classification"]
    F --> J["Human Evaluation"]
    E --> K["NMF Comparison"]
    K --> G

    classDef source fill:#E9EDFF,stroke:#6675D9,color:#17213B
    classDef process fill:#F0EDFF,stroke:#927EE0,color:#30265C
    classDef result fill:#E6F4F1,stroke:#559C8D,color:#194A42

    class A,B source
    class C,D,E,F,K process
    class G,H,I,J result
```

### 01 — Dataset preparation

The project uses the public arXiv metadata snapshot and selects AI-related papers from nine categories.

The dataset is examined for sampling bias, and multiple sampling designs are defined for the experiments.

### 02 — Text preprocessing

Paper titles and abstracts are prepared for topic modeling.

The preprocessing pipeline is implemented in:

`src/arxiv_preprocess.py`

### 03 — LDA training

LDA models are trained using different experimental designs, vocabulary configurations, and random seeds.

The final model configuration uses:

| Parameter | Configuration |
|:---|:---|
| Number of topics | **50** |
| Passes | 10 |
| Iterations | 50 |
| Random seeds | 42, 43, 44, 45 |
| Training process | Single process |
| Document order | Shuffled |

### 04 — Evaluation

The experiments examine:

- Topic similarity.
- Topic coherence.
- Stability across training conditions.
- Temporal trends.
- Classification performance.
- Human interpretability.

---

<!--                      KEY FINDINGS                      -->

# 04 · Key Findings

The following results summarize the main experimental observations.

## 01 — LDA stability across random seeds

<div align="center">

![LDA topic stability across experimental designs](figures/fig3_stability_designs.png)

<sub><strong>Figure 1.</strong> LDA topic stability across experimental designs.</sub>

</div>

Across random seeds within the same training design, the average top-20 word overlap is approximately **0.30**, compared with a chance-level overlap of approximately **0.05**.

Depending on the training design, 10–18 of the 50 topics are consistently identified across all four seeds at an overlap threshold of 0.3.

---

## 02 — Stability across training designs and vocabularies

<div align="center">

![Topic coherence and stability across different topic counts](figures/fig2_k_sweep.png)

<sub><strong>Figure 2.</strong> Topic coherence and stability across different topic counts.</sub>

</div>

When comparing all 16 models (four training designs and four seeds), approximately 3.5 of the 50 topics are found consistently across every model, with a range of 2–6 topics.

No topic achieves an overlap threshold of 0.5 across all 16 models.

---

## 03 — LDA versus NMF

<div align="center">

![Comparison of NMF and LDA topic stability](figures/fig4_nmf_vs_lda.png)

<sub><strong>Figure 3.</strong> Comparison of NMF and LDA topic stability.</sub>

</div>

NMF demonstrates higher stability across random seeds, with an average similarity of approximately **0.63**.

However, its agreement with LDA is only approximately **0.27**, similar to the agreement between LDA models trained with different vocabularies.

This suggests that different topic-modeling methods can produce internally stable but substantially different topic representations.

---

## 04 — Changes in AI research trends

<div align="center">

![Changes in AI research topic shares over time](figures/fig5_trend_changes.png)

<sub><strong>Figure 4.</strong> Changes in AI research topic shares over time.</sub>

</div>

The temporal analysis compares topic shares between 2012–2016 and 2021–2025.

The strongest observed changes include:

<table>
<tr>
<td width="50%">

**Large Language Models**

# +7 pp

</td>
<td width="50%">

**Classical optimization**

# −7 pp

</td>
</tr>
</table>

The direction of change agrees across four random seeds for 13 of the 15 robust topics, although the magnitude varies.

<div align="center">

![Yearly topic shares in AI research](figures/fig6_yearly_shares.png)

<sub><strong>Figure 5.</strong> Yearly topic shares in AI research.</sub>

</div>

---

## 05 — Predicting arXiv categories

<div align="center">

![Classification performance using topic distributions and TF-IDF](figures/fig9_classification.png)

<sub><strong>Figure 6.</strong> Classification performance using topic distributions and TF-IDF.</sub>

</div>

Topic distributions contain useful information about the primary arXiv category of a paper.

### Classification results

| Features | Macro-F1 |
|:---|---:|
| 15 robust topic shares | **0.341** |
| Full TF-IDF | **0.616** |
| Majority-class baseline | **0.044** |

The results suggest that topic distributions capture meaningful category information, although they are less predictive than the full TF-IDF representation.

---

## 06 — Human evaluation

<div align="center">

![Human evaluation of topic interpretability](figures/fig10_human_rating.png)

<sub><strong>Figure 7.</strong> Human evaluation of topic interpretability.</sub>

</div>

Two blind raters evaluated 30 topics using a three-point scale.

### Mean coherence ratings

| Topic group | Mean coherence rating |
|:---|---:|
| Robust topics | **2.70** |
| Non-robust topics | **2.33** |

The difference has a p-value of **0.067**, which does not reach the conventional 0.05 significance threshold.

---

<!--                    DATASET OVERVIEW                    -->

# 05 · Dataset Overview

The project examines the distribution of papers across categories and years.

<div align="center">

| Dataset visualization | Resource |
|:---|:---|
| Papers per year | [View PDF ↗](figures/papers_per_year.pdf) |
| Papers per category | [View PDF ↗](figures/papers_per_category.pdf) |

</div>

---

<!--                  REPOSITORY STRUCTURE                  -->

# 06 · Repository Structure

The repository is organized around the experimental workflow, preprocessing utilities, visualizations, and supporting data.

<details>
<summary><strong>View complete repository structure</strong></summary>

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

</details>

---
<!--                       NOTEBOOKS                        -->

# 07 · Notebooks

The notebooks are numbered in the order of the project workflow.

| Notebooks | Experimental stage |
|:---|:---|
| **01–03** | Dataset loading, bias checks, and sampling designs |
| **04–06** | Preprocessing, dictionary construction, and LDA timing |
| **07–13** | Initial LDA experiments, convergence, reproducibility, and training settings |
| **14–18** | Topic-count sweep and full-data training experiments |
| **19–21** | Final preprocessing, corpus construction, and document-order experiment |
| **22–26** | Final LDA training grid and stability analysis |
| **27** | NMF comparison |
| **28** | Temporal trend analysis |
| **29** | Clustering, association rules, and classification |
| **30** | Human evaluation rating sheet |
| **31–32** | Dataset statistics, final numbers, and figures |

---

<!-- ====================================================== -->
<!--                    REPRODUCIBILITY                     -->
<!-- ====================================================== -->

# 08 · Reproducibility

### Dataset

The project uses the public arXiv metadata dataset available through Kaggle.

**Dataset file:**

`arxiv-metadata-oai-snapshot.json`

See [DATA.md](DATA.md) for dataset information and access details.

Because the public snapshot is regularly updated, the number of available records may differ when reproducing the project.

### Environment setup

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
|:---|:---|
| Number of topics (K) | 50 |
| Passes | 10 |
| Iterations | 50 |
| Random seeds | 42, 43, 44, 45 |
| Training process | Single process |
| Document order | Shuffled |
| Mini-batch size | ceil(N/3) |

> **Computational note:** Training can take several hours on Kaggle CPUs. Individual notebooks provide runtime information.

---

<!--                       LIMITATIONS                      -->

# 09 · Limitations

Several limitations should be considered when interpreting the results.

1. **Temporal analysis:** The temporal trend analysis uses LDA and is anchored on one seed (42). Trend directions are checked across four seeds, but not across all training designs.

2. **Topic-count selection:** K=50 was selected through a sweep on a 60,000-paper subsample. K=35 and K=75 were not rerun under the final training protocol.

3. **Classification:** The topic classifier uses 15 robust topics. The TF-IDF classifier reached its 200-iteration limit, so its reported score may be slightly higher if training is continued. Neither classifier was tuned.

4. **NMF convergence:** NMF did not fully converge for two of the four seeds because of the 300-iteration limit.

5. **Exploratory experiments:** Clustering and association-rule experiments are exploratory. Only two association rules passed the selected thresholds.

6. **Human evaluation:** Human evaluation is limited to 30 topics and two raters.

7. **Topic proportions:** Topic shares represent proportions of papers rather than raw paper counts.

8. **Temporal coverage:** The partial year 2026 is excluded from the temporal comparison windows.

---

<!--                     DATA AND LICENSE                   -->

# 10 · Data and License

### Dataset

The arXiv metadata dataset is distributed under CC0 according to its Kaggle dataset information. Individual arXiv papers retain their own licenses.

This repository does not include the full raw metadata dataset or paper abstracts.

### Project license

The project code is released under the MIT License.

See [LICENSE](LICENSE).

---

<!--                    ACKNOWLEDGEMENTS                    -->

# 11 · Acknowledgements

This project was completed as part of the **Data Mining course at Fudan University**.

Special thanks to **Professor Dou Dejing** for the course guidance.

Dataset source: Cornell University, arXiv Dataset, available through Kaggle.

---

<div align="center">

<br>

**HAYAM MOUTAOUKIL · 莫桃**

*Fudan University · 2026*

<br>

<sub>Researching, experimenting, and learning through data.</sub>

<br>

</div>
