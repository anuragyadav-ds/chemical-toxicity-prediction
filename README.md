# Chemical Safety Intelligence: QSAR Aquatic Toxicity Regression

## Project Overview

An end-to-end machine learning project investigating the relationship between molecular descriptors and aquatic toxicity using Quantitative Structure–Activity Relationship (QSAR) modelling.

This project combines cheminformatics, exploratory data analysis, statistical evaluation, machine learning and model interpretability to address an environmental and pharmaceutical research problem.

## Problem Statement

Environmental and pharmaceutical R&D teams require early-stage chemical toxicity screening because experimental toxicity testing can be expensive and time-consuming.

Can machine learning predict aquatic toxicity using eight molecular descriptors?

## Why It Matters

Computational toxicity prediction can potentially support:

- Early-stage chemical screening
- Environmental risk assessment research
- Prioritization of experimental testing
- Cheminformatics and computational toxicology research
- Data-driven chemical research

These predictions are intended to support research and cannot independently establish chemical safety.

## Research Questions

- Which molecular descriptors are associated with aquatic toxicity?
- Can nonlinear machine learning models outperform a simple baseline?
- Which molecular descriptors contribute most to model predictions?
- How accurately does the selected model generalize to unseen test samples?
- What are the limitations of the predictive approach?

## Dataset

**Source:** UCI Machine Learning Repository — QSAR Aquatic Toxicity Dataset.

**Authors:** Ballabio, Cassotti, Consonni and Todeschini.

**Input:** Eight molecular descriptors.

**Target:** Aquatic toxicity expressed as −log10(LC50 in mol/L).

**License:** CC BY 4.0.

- Dataset: https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity
- DOI: https://doi.org/10.24432/C5SG7H

## Methodology

1. Data acquisition and validation
2. Exploratory data analysis
3. Molecular descriptor analysis
4. Training and test dataset separation
5. Baseline model development
6. Machine learning model comparison
7. Cross-validation and model selection
8. Held-out test evaluation
9. Permutation feature importance
10. Bootstrap evaluation and residual analysis

## Machine Learning Models

- Median baseline
- Ridge regression
- Random forest regression
- Gradient boosting regression

## Results

Gradient boosting was selected through cross-validation.

| Evaluation metric | Result |
|---|---:|
| Baseline MAE | 1.334 |
| Gradient Boosting MAE | 0.968 |
| MAE reduction | 27.4% |
| Test R² | 0.349 |
| Bootstrap MAE interval | 0.800–1.135 |
| Most important descriptor | MLOGP |

The selected model reduced prediction error by approximately 27.4% compared with the median baseline.

Permutation importance identified MLOGP as the most influential descriptor in this model. This indicates model reliance rather than a causal relationship.

The modest R² indicates that substantial variation in aquatic toxicity remains unexplained.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Jupyter Notebook
- Google Colab
- Machine Learning
- QSAR Modelling

## Run the Project Using Google Colab

The primary analysis was executed using Google Colab.

1. Download `Chemical Safety Intelligence_analysis.ipynb` from this repository.
2. Open https://colab.research.google.com/
3. Select **File → Upload notebook**.
4. Upload the downloaded notebook.
5. Select **Runtime → Run all**.
6. Review the generated tables, visualizations and model evaluation results.

The notebook is designed to retrieve the public dataset automatically. If the download fails, obtain the dataset directly from the UCI Machine Learning Repository.

## Run Locally (Alternative)

Python 3.10 or later is recommended.

```bash
python -m pip install -r requirements.txt
python run.py
python -m unittest discover -s tests
```

If automatic dataset retrieval fails:

```bash
python run.py --data PATH
```

## Repository Structure

```text
chemical-toxicity-prediction/
├── Chemical Safety Intelligence_analysis.ipynb
├── README.md
├── run.py
├── requirements.txt
├── tests/
├── reference_results/
└── .github/
    └── workflows/
        └── check.yml
```

## Project Outputs

- Exploratory data analysis
- Molecular descriptor visualizations
- Machine learning performance comparisons
- Predicted versus observed toxicity
- Residual analysis
- Permutation feature importance
- CSV analytical results
- JSON evaluation metrics

## Limitations

- Limited dataset size.
- No SMILES or chemical scaffold information is available.
- Structurally similar compounds may appear in both training and test datasets.
- External dataset validation is required to assess broader generalizability.
- Bootstrap MAE intervals describe uncertainty in aggregate model performance, not individual chemical predictions.
- Aquatic toxicity predictions cannot be directly extrapolated to human toxicity or pharmaceutical safety.

## Future Improvements

- External dataset validation
- Molecular fingerprint integration
- Scaffold-based dataset splitting
- Applicability domain assessment
- Prediction uncertainty estimation
- Advanced QSAR model development

## Responsible Use

This independent educational portfolio project uses publicly available experimental data. It is intended for computational research and demonstration of machine learning skills, not regulatory, clinical or chemical safety decisions.

## Author

**Anurag Yadav**

M.Tech Bioinformatics | University of Hyderabad

Research interests: Data Science, Machine Learning, Bioinformatics, Cheminformatics and Computational Biology.
