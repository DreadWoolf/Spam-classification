# Assignment 2 — Spam Classification (Spambase Dataset)

This repository contains the implementation and experimental results for **Assignment 2** in Machine Learning course DV2638.  
The goal of the assignment is to experimentally compare the **computational and predictive performance** of three supervised learning algorithms on a spam detection task.

---

## Assignment Overview

The task is to compare three classification algorithms with respect to:

1. **Computational performance** (training time)
2. **Predictive performance** measured by **accuracy**
3. **Predictive performance** measured by **F1-score**

The comparison follows the methodology described in:
> *Peter Flach – Machine Learning: The Art and Science of Algorithms That Make Sense of Data*,  
> Sections 12.1–12.3.

Statistical significance is evaluated using:
- **Friedman test**
- **Nemenyi post-hoc test**

Both tests are implemented **manually**, as required by the assignment.

---

## Dataset

The experiments use the **Spambase Dataset** from the UCI Machine Learning Repository:

https://archive.ics.uci.edu/ml/datasets/Spambase

The dataset contains 4,601 email instances with 58 numerical attributes describing word and character frequencies, as well as capitalization statistics.  
The target variable indicates whether an email is **spam** or **non-spam**.

---

## Algorithms

Three supervised classification algorithms from different model families were selected:

- **Logistic Regression** (linear model)
- **Gradient Boosted Trees** (non-linear ensemble model)
- **Naive Bayes** (probabilistic classifier)

All models are evaluated under identical conditions.

---

## Evaluation Procedure

For each evaluation measure (training time, accuracy, F1-score):

1. **Stratified 10-fold cross-validation** is performed
2. Algorithms are ranked per fold
3. Results are presented following the tables in the course literature
4. A **Friedman test** is conducted to test overall significance
5. If significant, a **Nemenyi test** is applied to determine pairwise differences

The significance level is set to **α = 0.05**.

---

## Repository Contents

```text
.
├── ML-assignment2.ipynb              # Main experiment notebook
├── Friedman_and_Nemenyi_tests.py     # Manual implementation of statistical tests
├── ML_Spam_classification___Assignment_2.pdf
├── requirements.txt
└── README.md
```


# How to Run
## 1. Create a Python environment (optional but recommended)
```bash
conda create -n spam_env python=3.11 -y
conda activate spam_env
```

## 2. Install dependencies
```text
pip install -r requirements.txt
```

## 3. Run the notebook
```text
jupyter notebook ML-assignment2.ipynb
```


## Notes

- The **Friedman and Nemenyi tests** are implemented manually in accordance with the assignment rules.
  No external libraries or APIs are used to compute these tests.

- 'random_state = 42` is used where applicable to ensure reproducibility.

- Additional visualizations such as PCA, t-SNE, and feature importance plots are included
  to support interpretation and further analysis.

- Training time for Gradient Boosted Trees is higher due to sequential tree construction.

## Academic Context

This project was completed as part of a Machine Learning course assignment.
The written report is submitted separately in PDF format following the IEEE conference template.

All code and analysis were produced in accordance with the assignment specifications.
