# Plan de presentation (20 minutes) - Soutenance CESI

## Slide 1 - Titre et contexte (1 min)
- Projet : IA for HumanForYou
- Probleme metier : attrition ~15%
- Objectif : comprendre les facteurs et proposer une aide predictive aux RH

## Slide 2 - Donnees et perimetre (2 min)
- Sources : `general_data.csv`, `manager_survey_data.csv`, `employee_survey_data.csv`, `in_out_time.zip`
- Unite d'analyse : employe (EmployeeID)
- Limite importante : donnees observationnelles, pas d'experimentation causale

## Slide 3 - Methode globale (2 min)
- Workflow : chargement -> fusion -> nettoyage -> feature engineering -> modelisation -> recommandations
- Points de rigueur : gestion des NA, split train/test, prevention data leakage

## Slide 4 - Feature engineering horaires (2 min)
- Variables creees : moyenne/mediane arrivee/depart, variabilite, retards, duree moyenne, overtime estime
- Hypotheses explicites (seuils) et prudence sur interpretation

## Slide 5 - EDA : enseignements principaux (2 min)
- Repartition attrition et desequilibre de classes
- Variables RH et satisfaction associees a l'attrition
- Premiere lecture metier sans confusion correlation/causalite

## Slide 6 - Baseline modeles (3 min)
- Comparaison : Logistic Regression, Decision Tree, Random Forest, Gradient Boosting, KNN
- Resultat cle : `decision_tree baseline` = meilleur compromis global
- Metriques a montrer (tableau) : accuracy, precision, recall, F1, ROC-AUC

## Slide 7 - Tuning et arbitrage metier (2 min)
- Tuning du decision_tree (max_depth=None, min_samples_leaf=5)
- Recall legerement meilleur, mais precision/F1/accuracy en baisse
- Arbitrage : baseline retenu pour compromis performance + stabilite metier

## Slide 8 - Interpretablilite et facteurs influents (2 min)
- Top variables influentes (graphique importance)
- Traduction metier : profils a surveiller et leviers actionnables

## Slide 9 - Recommandations client (2 min)
- 5 a 7 actions RH concretes (equilibre vie pro/perso, management, trajectoire de carriere, etc.)
- Positionnement : outil d'aide a la decision, jamais decision automatique

## Slide 10 - Ethique, limites, suite (2 min)
- 7 exigences UE et garde-fous avant/pendant/apres
- Limites : correlations, qualite des donnees, generalisation
- Prochaines etapes : monitoring, audit equite, iteration trimestrielle
