# Étape 3 — Réalisez un premier modèle de classification

## Objectif
Entraîner 3 modèles de référence (Dummy, linéaire, non-linéaire) pour évaluer la difficulté du problème et établir une baseline de performance.

## Prérequis
- Avoir finalisé l'étape 2 (X et y prêts)

## Résultats attendus
- Jeux d'apprentissage et de test : `X_train, X_test, y_train, y_test`
- 3 modèles entraînés : Dummy, linéaire, non-linéaire
- Métriques d'évaluation calculées sur train ET test pour chaque modèle
- Interprétation des résultats

## Tâches

### 3.1 Séparation train/test
- [ ] Réaliser un `train_test_split` (80/20 recommandé)
- [ ] Utiliser `stratify=y` pour respecter la distribution de la cible (déséquilibre)
- [ ] Fixer un `random_state` pour la reproductibilité
- [ ] Vérifier la distribution de y dans train et test (proportions conservées)

### 3.2 Scaling des features (si nécessaire)
- [ ] Évaluer si un scaling est nécessaire (dépend des modèles utilisés)
  - Nécessaire pour : LogisticRegression, SVM
  - Pas nécessaire pour : arbres de décision, RandomForest, XGBoost
- [ ] Si oui, appliquer StandardScaler ou RobustScaler
- [ ] **Attention** : fit le scaler uniquement sur X_train, puis transform sur X_train et X_test

### 3.3 Modèle 1 — Dummy (baseline)
- [ ] Entraîner un `DummyClassifier` (strategy='most_frequent' ou 'stratified')
- [ ] Prédire sur X_train et X_test
- [ ] Calculer les métriques :
  - Matrice de confusion (`confusion_matrix`)
  - Rapport de classification (`classification_report`) : precision, recall, f1-score
  - Accuracy
- [ ] Ce modèle sert de **référence minimale** : tout modèle utile doit faire mieux

### 3.4 Modèle 2 — Linéaire
- [ ] Entraîner une `LogisticRegression`
- [ ] Prédire sur X_train et X_test
- [ ] Calculer les mêmes métriques que pour le Dummy
- [ ] Comparer avec le Dummy : est-ce que le modèle linéaire apporte un gain ?
- [ ] Analyser : y a-t-il de l'overfitting ? (comparer métriques train vs test)

### 3.5 Modèle 3 — Non-linéaire
- [ ] Entraîner un modèle à base d'arbres (choix recommandés) :
  - `RandomForestClassifier` (sklearn)
  - et/ou `XGBClassifier` (xgboost)
  - et/ou `CatBoostClassifier` (catboost)
- [ ] Prédire sur X_train et X_test
- [ ] Calculer les mêmes métriques
- [ ] Comparer avec les modèles précédents
- [ ] Analyser l'overfitting (écart train/test)

### 3.6 Tableau comparatif et interprétation
- [ ] Créer un tableau récapitulatif des métriques pour les 3 modèles :
  | Modèle | Accuracy Train | Accuracy Test | Recall Train | Recall Test | Precision Train | Precision Test | F1 Train | F1 Test |
- [ ] Interpréter les résultats :
  - Le modèle non-linéaire est-il meilleur que le linéaire ?
  - Y a-t-il de l'overfitting ?
  - Le rappel sur la classe "Oui" (démissionnaires) est-il satisfaisant ?
  - Le modèle arrive-t-il à détecter les démissionnaires ?
- [ ] Identifier les axes d'amélioration pour l'étape 4

## Points de vigilance
- **Calculer les métriques sur train ET test** : indispensable pour détecter l'overfitting
- **Ne pas confondre accuracy et precision** : l'accuracy est trompeuse avec des classes déséquilibrées
- **Rappel (recall)** : dans le contexte RH, le recall sur la classe "démission" est crucial
- **Scaling** : ne pas fit le scaler sur le test set (data leakage)
- **Stratification** : obligatoire vu le déséquilibre probable des classes

## Ressources
- Section "Rappel des bases de la classification" (Maîtrisez l'apprentissage supervisé)
- Chapitre "Commencez par un modèle étalon ou benchmark"
