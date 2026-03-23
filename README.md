# IA for HumanForYou - CESI A4

Projet de Machine Learning pour analyser et predire l'attrition des employes (turnover) dans l'entreprise HumanForYou.

## Objectif metier

1. Identifier les facteurs influencant le plus l'attrition.
2. Construire des modeles de classification pour predire les departs.
3. Proposer des recommandations RH argumentees et prudentes.

## Structure du depot

- `data/raw/` : donnees brutes (CSV + ZIP)
- `data/processed/` : donnees preparees pour modelisation
- `notebooks/` :
  - `01_eda_attrition.ipynb` : exploration et hypotheses
  - `02_modelisation_attrition.ipynb` : modeles, tuning, interpretation
- `src/` :
  - `data_loading.py` : chargement/fusion et audit qualite
  - `feature_engineering.py` : features horaires depuis `in_out_time.zip`
  - `preprocessing.py` : nettoyage cible, split, preprocessing anti-fuite
  - `modeling.py` : modeles de classification + espaces de tuning
  - `evaluation.py` : metriques et matrice de confusion
  - `train_classification.py` : pipeline complet entrainement + export
- `models/` : modele final sauvegarde (`joblib`)
- `reports/` :
  - `ethique_projet_ia.md`
  - `bibliographie.md`
  - exports de metriques

## Jeux de donnees utilises

Les fichiers attendus dans `data/raw/` :

- `general_data.csv`
- `manager_survey_data.csv`
- `employee_survey_data.csv`
- `in_out_time.zip` (contient `in_time.csv` et `out_time.csv`)

Ces fichiers ont ete copies depuis `/Users/my/Documents/data`.

## Workflow du projet

1. Chargement et fusion des 3 tables RH sur `EmployeeID`
2. Extraction de features horaires employees (moyennes, variabilite, retards, duree, etc.)
3. Nettoyage de la cible `Attrition` en binaire (0/1)
4. Split train/test (stratifie), imputation, encodage, scaling conditionnel
5. Comparaison de plusieurs modeles (LogReg, Tree, RF, KNN, GB)
6. Tuning du meilleur baseline selon le besoin metier (focus recall attrition)
7. Interpretation des facteurs et recommandations prudentes

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execution

### Lancer le pipeline complet de classification

```bash
python -m src.train_classification
```

Fichiers generes automatiquement :

- `data/processed/dataset_modeling.csv`
- `reports/baseline_metrics.csv`
- `reports/tuned_metrics.csv`
- `reports/gridsearch_best_params.json`
- `models/attrition_model.joblib`

## Modeles testes

- Logistic Regression
- Decision Tree
- Random Forest
- KNN
- Gradient Boosting

## Livrables produits

- Notebook EDA : `notebooks/01_eda_attrition.ipynb`
- Notebook modelisation : `notebooks/02_modelisation_attrition.ipynb`
- Livrable ethique : `reports/ethique_projet_ia.md`
- Bibliographie annotee : `reports/bibliographie.md`

## Vigilance methodologique

- Pas de fuite de donnees : split avant apprentissage statistique.
- Focus metier : recall/F1 pour ne pas rater les profils a risque.
- Les conclusions restent correlatives, pas causales.
