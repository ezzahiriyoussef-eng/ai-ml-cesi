# Script oral resume (notes presentateur)

## 1) Ouverture (1 min)
- "Nous avons traite un probleme RH concret : predire le risque de depart des employes."
- "L'objectif n'est pas de remplacer la decision RH, mais de mieux prioriser les actions de retention."

## 2) Donnees et methode (3 min)
- "Nous avons fusionne 4 sources : RH, enquete employe, enquete manager, et horaires 2015."
- "Nous avons nettoye les NA, controle les doublons et retire les colonnes constantes."
- "Nous avons ajoute des variables horaires interpretable : regularite, retards, duree moyenne."

## 3) EDA (3 min)
- "L'EDA montre des associations entre attrition et certaines dimensions RH/satisfaction."
- "Nous insistons : ce sont des correlations, pas des preuves causales."

## 4) Modelisation (5 min)
- "Nous avons compare 5 modeles : logistic regression, decision tree, random forest, gradient boosting, KNN."
- "Le decision_tree baseline ressort comme meilleur compromis global."
- "Le tuning augmente legerement le recall, mais degrade precision, F1 et accuracy."

## 5) Lecture metier RH (4 min)
- "Faux negatif : employe a risque non detecte -> cout metier potentiellement eleve."
- "Faux positif : alerte non pertinente -> cout RH et surcharge de suivi."
- "Notre arbitrage retient le baseline pour conserver un bon equilibre detection/fiabilite."

## 6) Ethique et gouvernance (3 min)
- "Le modele est une aide a la decision, jamais une decision automatique."
- "Nous proposons un suivi regulier des metriques et de l'equite."
- "Nous avons identifie des variables sensibles/indirectement sensibles a surveiller."

## 7) Cloture (1 min)
- "Le projet est techniquement reproductible, pedagogiquement explicable et defendable en soutenance."
- "Prochaine etape : pilotage en conditions reelles avec audit periodique et ajustements."
