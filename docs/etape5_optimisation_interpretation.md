# Étape 5 — Optimisez et interprétez le comportement du modèle

## Objectif
Fine-tuner les hyperparamètres du modèle sélectionné, puis utiliser **SHAP** pour comprendre l'impact des features sur les prédictions (global et local).

## Prérequis
- Avoir finalisé l'étape 4 (modèle sélectionné, approche de classification validée)

## Résultats attendus
- Modèle non-linéaire optimisé via recherche d'hyperparamètres
- Feature importance globale (plusieurs méthodes comparées)
- Feature importance locale (exemples individuels via SHAP waterfall)

## Tâches

### 5.1 Fine-tuning des hyperparamètres
- [ ] **Définir la grille de recherche** :
  - Inclure au minimum 3 hyperparamètres (ex: pour RandomForest → `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, `class_weight`)
  - Viser 100-500 combinaisons pour une exploration suffisante
- [ ] **Lancer la recherche** :
  - Utiliser `GridSearchCV` ou `RandomizedSearchCV`
  - Avec `StratifiedKFold` comme stratégie de CV
  - Choisir le scoring adapté au contexte métier (`recall`, `f1`, ou `average_precision`)
- [ ] **Analyser les résultats** :
  - Meilleure combinaison d'hyperparamètres
  - Score moyen et écart-type de la meilleure combinaison
  - Comparer avec le modèle pré-optimisation
- [ ] **Évaluer le modèle optimisé** :
  - Recalculer toutes les métriques sur train et test
  - Vérifier que l'optimisation n'a pas augmenté l'overfitting
  - Comparer avec les résultats de l'étape 4

### 5.2 Feature Importance Globale
Comparer **au minimum 2 méthodes** (3 recommandées pour les modèles à base d'arbres) :

- [ ] **Méthode 1 — Feature importance native** (si modèle arbre) :
  - `model.feature_importances_`
  - Barplot horizontal trié par importance
  - Interpréter : quelles features influencent le plus le modèle ?

- [ ] **Méthode 2 — Permutation Importance** (sklearn) :
  - `permutation_importance(model, X_test, y_test)`
  - Barplot avec intervalles de confiance
  - Comparer avec la méthode native : convergences et divergences

- [ ] **Méthode 3 — SHAP Beeswarm Plot** (global) :
  - Créer un `shap.TreeExplainer(model)` (si modèle arbre) ou `shap.KernelExplainer` (sinon)
  - Calculer les SHAP values : `explainer.shap_values(X_test)` ou `explainer(X_test)`
  - Afficher le **beeswarm plot** : `shap.plots.beeswarm(shap_values)`
  - Ce plot montre à la fois l'importance ET la direction d'impact de chaque feature

- [ ] **Comparaison des 3 méthodes** :
  - Tableau ou graphique comparatif du classement des features
  - Points de convergence : features systématiquement en tête
  - Points de divergence : features classées différemment selon la méthode → analyser pourquoi

### 5.3 Compréhension des SHAP values
- [ ] **shap.plots.scatter()** :
  - Pour chaque feature importante, tracer le scatter plot avec l'argument `color` pour voir les interactions
  - Comprendre la relation entre la valeur de la feature et son impact SHAP
  - Ex : "Plus le revenu est bas, plus la SHAP value est positive (pousse vers la démission)"
- [ ] Documenter l'interprétation de chaque feature importante

### 5.4 Feature Importance Locale (SHAP Waterfall)
- [ ] **Choisir des exemples représentatifs** :
  - Un employé qui a démissionné (y=1) et que le modèle prédit correctement (vrai positif)
  - Un employé qui n'a pas démissionné (y=0) et que le modèle prédit correctement (vrai négatif)
  - Optionnel : un faux positif et un faux négatif pour analyser les erreurs
- [ ] **Tracer les waterfall plots** :
  - `shap.plots.waterfall(shap_values[i])` pour chaque exemple
  - Interpréter : quelles features poussent la prédiction vers la démission ou la rétention ?
  - Traduire en langage métier : "Cet employé a un risque élevé de démission principalement parce que..."
- [ ] **Optionnel : force plots** :
  - `shap.plots.force(shap_values[i])` pour une vue compacte

### 5.5 Synthèse de l'interprétation
- [ ] Lister les **causes principales d'attrition** identifiées par SHAP (globalement)
- [ ] Pour chaque cause, décrire :
  - La direction de l'effet (ex : satisfaction basse → augmente le risque)
  - La magnitude de l'effet
  - Les interactions éventuelles avec d'autres features
- [ ] Formuler des **recommandations actionnables** pour les RH
- [ ] Préparer des exemples concrets (waterfall) pour illustrer lors de la présentation

## Points de vigilance
- **Ordre des tâches** : fine-tuning AVANT interprétation (interpréter un modèle non optimisé serait prématuré)
- **TreeExplainer vs KernelExplainer** : TreeExplainer est BEAUCOUP plus rapide pour les modèles à base d'arbres. Ne pas utiliser KernelExplainer si un TreeExplainer est disponible.
- **Comprendre les SHAP values** : une SHAP value positive pousse la prédiction vers la classe positive (démission). Ne pas confondre avec la valeur de la feature elle-même.
- **Éviter LIME** : fiabilité inférieure à SHAP (recommandation du sujet)
- **shap.plots.scatter avec color** : indispensable pour comprendre les interactions entre features

## Ressources
- Chapitre "Donnez de la transparence à votre modèle supervisé" (Maîtrisez l'apprentissage supervisé)
- Documentation SHAP : https://shap.readthedocs.io/
