# Livrable Ethique - Projet IA for HumanForYou

## Contexte

Le projet vise a predire le risque d'attrition (depart volontaire) d'employes a partir de donnees RH anonymisees et de traces horaires 2015.
Ce document formalise les risques et garde-fous ethiques selon les 7 exigences recommandees par la Commission Europeenne.

## Decisions d'equipe retenues

- Nous avons choisi de privilegier un modele **interpretable** (`decision_tree` baseline) pour faciliter l'explication aux RH.
- Nous avons refuse de recommander une automatisation complete des decisions RH.
- Nous avons retenu une approche de **decision assistee** : le score est un signal de priorisation, pas un verdict.
- Nous avons identifie des variables sensibles ou indirectement sensibles a surveiller (genre, age, statut marital, distance domicile-travail, horaires).
- Nous avons acté que toute recommandation doit rester prudente : correlation ne signifie pas causalite.

## 1) Respect de l'autonomie humaine

- **Risque** : le score de risque peut etre utilise comme outil de controle ou de sanction.
- **Garde-fous avant deploiement** :
  - definir explicitement que le modele est une aide a la decision, pas un systeme de decision automatique ;
  - cadrer les usages autorises (accompagnement RH, prevention, pas de sanction individuelle).
- **Pendant exploitation** :
  - exiger une validation humaine RH/manager avant toute action ;
  - tracer les decisions prises et les justifications.
- **Apres exploitation** :
  - auditer les usages reels et corriger toute derive de type surveillance intrusive.

## 2) Robustesse technique et securite

- **Risque** : predictions instables, surapprentissage, donnees incoherentes ou attaquees.
- **Garde-fous avant deploiement** :
  - validation croisee, separation train/test stricte, surveillance de la derive ;
  - tests de qualite des donnees (doublons, colonnes constantes, valeurs aberrantes).
- **Pendant exploitation** :
  - monitorer les metriques (recall, precision, F1) dans le temps ;
  - verifier la qualite des flux de donnees en entree.
- **Apres exploitation** :
  - plan de reentrainement periodique ;
  - gestion de version du modele et rollback si degradation.

## 3) Confidentialite et gouvernance des donnees

- **Risque** : re-identification, fuite de donnees RH sensibles, usage non conforme.
- **Garde-fous avant deploiement** :
  - minimisation des donnees (ne conserver que les variables utiles) ;
  - controle d'acces par role, stockage securise, chiffrement au repos et en transit.
- **Pendant exploitation** :
  - journalisation des acces et des exports ;
  - procedure claire de gestion des incidents.
- **Apres exploitation** :
  - politique de retention/suppression des donnees ;
  - revue periodique de conformite RGPD/politique interne.

## 4) Transparence

- **Risque** : boite noire incomprise par les RH et les collaborateurs.
- **Garde-fous avant deploiement** :
  - documentation des variables, des transformations et des limites ;
  - justification du choix du modele et des metriques.
- **Pendant exploitation** :
  - restituer les principaux facteurs influents de maniere pedagogique ;
  - expliciter les marges d'incertitude.
- **Apres exploitation** :
  - mise a jour de la documentation si modele/variables evoluent.

## 5) Diversite, non-discrimination et equite

- **Risque** : reproduction/amplification de biais (genre, age, statut marital, etc.).
- **Garde-fous avant deploiement** :
  - analyser les performances par sous-groupes quand c'est legalement et ethiquement pertinent ;
  - discuter de la pertinence de certaines variables sensibles ;
  - tester des scenarios avec et sans certaines variables potentiellement discriminantes.
- **Pendant exploitation** :
  - surveiller les ecarts de faux positifs/faux negatifs entre sous-groupes ;
  - limiter les decisions automatisees individuelles.
- **Apres exploitation** :
  - audit d'equite regulier ;
  - ajustements du pipeline si biais detectes.

## 6) Bien-etre societal et environnemental

- **Risque** : climat social degrade si le modele est percu comme un outil de surveillance.
- **Garde-fous avant deploiement** :
  - communiquer l'objectif de prevention et d'amelioration des conditions de travail ;
  - co-construire des usages acceptables avec RH et representants du personnel.
- **Pendant exploitation** :
  - privilegier des actions positives (formation, mobilite interne, accompagnement managerial).
- **Apres exploitation** :
  - mesurer l'impact social des actions declenchees par le modele.

## 7) Responsabilite

- **Risque** : absence de responsable clair en cas d'erreur ou de decision contestee.
- **Garde-fous avant deploiement** :
  - definir les roles : proprietaire metier, responsable technique, referent ethique ;
  - definir un processus d'escalade et de recours.
- **Pendant exploitation** :
  - tracer les versions de donnees, de code et de modele ;
  - tracer les decisions humaines associees aux alertes.
- **Apres exploitation** :
  - revue post-mortem des incidents ;
  - mise a jour des procedures et de la gouvernance.

## Points de vigilance transverses

- Le modele detecte des **correlations**, pas des causalites.
- Les signaux horaires doivent etre utilises avec prudence (qualite de pointage, contextes differents selon metiers).
- Un score de risque ne doit jamais etre utilise seul pour penaliser un employe.
- Les faux positifs ont un cout RH (temps d'accompagnement inutile), les faux negatifs ont un cout metier (departs non anticipes).
- Un audit periodique est requis pour verifier la stabilite des metriques, l'equite entre groupes et l'absence de derive d'usage.
