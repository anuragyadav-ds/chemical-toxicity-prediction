# Chemical Safety Intelligence: QSAR Aquatic Toxicity Regression

## Problem statement
Environmental and pharmaceutical R&D teams need early screening evidence for chemicals when experimental toxicity testing is expensive. Can eight molecular descriptors predict a measured aquatic toxicity endpoint?

## Why it matters
A carefully benchmarked QSAR model may help prioritize further testing and clarify descriptor associations, while recognizing that predictions alone cannot establish safety.

## Business / research questions
- Which molecular descriptors are associated with the measured endpoint?
- Can nonlinear models improve on a simple baseline?
- Where do predictions show uncertainty and error?

## Audience
Computational chemists, environmental toxicologists and pharma data scientists.

## Dataset and attribution
Ballabio, Cassotti, Consonni & Todeschini, QSAR aquatic toxicity, UCI: https://doi.org/10.24432/C5SG7H ; https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity (CC BY 4.0).

## Approach
Eight provided descriptors, target -log10(LC50 in mol/L); median baseline, Ridge, random forest and boosting; cross-validation, held-out evaluation, uncertainty and permutation importance.

## Scope and limitations
Limited dataset; no SMILES or chemical scaffolds available, so structural analogues may cross the random split. This is aquatic toxicity, not human toxicology or drug safety validation.

## Start here: read the executed notebook
Open **analysis.ipynb** directly on GitHub. It contains actual tables, plots, numbered code cells, step-by-step explanations and reference findings. The notebook is the primary workflow. The retained command-line pipeline reproduces the core analysis; the expanded notebook adds visualizations and diagnostics.

## Run locally
Python 3.10+ recommended. Run from this project directory.
```bash
python -m pip install -r requirements.txt
python run.py
python -m unittest discover -s tests
```
Or upload `analysis.ipynb` to Google Colab and run all cells (CPU). Four UCI notebooks download their datasets automatically; you can also set PORTFOLIO_DATA_FILE to a local source file before loading. The diabetes dataset is bundled with scikit-learn. If automatic download fails, download the UCI ZIP or qsar_aquatic_toxicity.csv and pass --data PATH.

## Outputs
CSV audit and analytical tables, PNG visualizations, JSON evaluation metrics, and a serialized model when applicable. Review the notebook for method choices and evidence. Do not unpickle files from untrusted sources.

## Repository organization
- `analysis.ipynb`: narrative, executable workflow
- `run.py`: reproducible command-line pipeline
- `requirements.txt`: dependencies
- `tests/`: basic regression/validation tests
- `reference_results/`: outputs from an actual run against public data
- `.github/workflows/check.yml`: offline syntax/unit check

## Reference results
The CV-selected **gradient_boosting** model had held-out MAE **0.968 negative log molar LC50 units** (median baseline 1.334; a 27.4% reduction). Test R² was 0.349; the simple case-bootstrap MAE interval was [0.800, 1.135]. The strongest permutation feature in this run was MLOGP; this reflects model reliance, not causality. The residual error and modest R² show that substantial variation remains unexplained.

Reference outputs were generated from the real public dataset.

## Responsible use
This independent educational portfolio project is not a production or clinical/financial decision system. Dataset owners retain their respective rights. Cite the data source above.


## Notebook execution evidence
### Reference findings

The training-CV-selected **gradient_boosting** had holdout MAE **0.968**, against 1.334 for the median baseline (27.4% lower). Holdout R² = 0.349; the MAE bootstrap interval was [0.800, 1.135]. The largest mean permutation impact came from MLOGP. This provides quantitative evidence that the model improves over a simple baseline, but leaves substantial unexplained variability.


The expanded notebook's outputs were captured from actual execution in Python. The included results are educational benchmark evidence, not products validated for deployment.
