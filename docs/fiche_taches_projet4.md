# Fiche de suivi des tâches — Projet 4

## Livrables

| Livrable | Statut |
|----------|--------|
| `pyproject.toml` + environnement virtuel | [x] |
| Notebook EDA (étape 1) | [ ] |
| Notebook préparation données (étape 2) | [ ] |
| Notebook modélisation baseline (étape 3) | [ ] |
| Notebook amélioration classification (étape 4) | [ ] |
| Notebook optimisation + interprétation SHAP (étape 5) | [ ] |
| Présentation PowerPoint (étape 6) | [ ] |

## Progression par étape

### Étape 0 — Environnement de travail
- [x] `uv init`
- [x] `pyproject.toml` configuré
- [x] Structure de dossiers créée
- [x] `.gitignore` configuré
- [x] `uv sync` exécuté
- [x] Premier commit

### Étape 1 — Analyse exploratoire
- [x] Chargement et inspection des 3 fichiers
- [ ] Compréhension et documentation des colonnes
- [ ] Nettoyage des données (formats, types, clés de jointure)
- [ ] Jointure des 3 fichiers → DataFrame central
- [ ] Statistiques descriptives par groupe
- [ ] Visualisations exploratoires
- [ ] Synthèse des insights

### Étape 2 — Préparation des données
- [ ] Séparation X / y
- [ ] Analyse des corrélations (Pearson, Spearman, pairplot)
- [ ] Encodage des variables qualitatives
- [ ] Feature engineering initial
- [ ] Vérification : X injectable dans sklearn
- [ ] Encapsulation en fonctions

### Étape 3 — Premier modèle de classification
- [ ] Séparation train/test stratifiée
- [ ] Modèle Dummy (baseline)
- [ ] Modèle linéaire (LogisticRegression)
- [ ] Modèle non-linéaire (RandomForest / XGBoost)
- [ ] Tableau comparatif des métriques
- [ ] Interprétation et identification des axes d'amélioration

### Étape 4 — Amélioration de la classification
- [ ] Feature engineering avancé
- [ ] Gestion du déséquilibre des classes (class_weight / SMOTE)
- [ ] Validation croisée stratifiée
- [ ] Comparaison de modèles non-linéaires
- [ ] Optimisation du seuil de classification (courbe PR)
- [ ] Évaluation finale + interprétation métier

### Étape 5 — Optimisation et interprétation
- [ ] Fine-tuning hyperparamètres (GridSearchCV / RandomizedSearchCV)
- [ ] Feature importance native (si arbre)
- [ ] Permutation importance
- [ ] SHAP : beeswarm plot (global)
- [ ] SHAP : scatter plots avec interactions
- [ ] SHAP : waterfall plots (local) — exemples des 2 classes
- [ ] Comparaison des méthodes de feature importance
- [ ] Synthèse des causes d'attrition

### Étape 6 — Formalisation des résultats
- [ ] Slide contexte et objectifs
- [ ] Slide données et jointure
- [ ] Slide hypothèses de préparation
- [ ] Slides insights EDA (5-8 insights clés)
- [ ] Slide méthodologie de modélisation
- [ ] Slide performance du modèle
- [ ] Slides causes d'attrition (SHAP global)
- [ ] Slide exemples individuels (SHAP local)
- [ ] Slide recommandations RH
- [ ] Slide limites et perspectives
