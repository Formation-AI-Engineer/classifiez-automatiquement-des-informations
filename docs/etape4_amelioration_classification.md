# Étape 4 — Améliorez l'approche de classification

## Objectif
Améliorer la modélisation en tenant compte du **déséquilibre des classes** et du **contexte métier RH**. Affiner le feature engineering, la validation croisée et le choix du seuil de classification.

## Prérequis
- Avoir finalisé l'étape 3 (baseline établie, axes d'amélioration identifiés)

## Résultats attendus
- Jeux train/test issus d'une **stratification**
- Features enrichies par feature engineering
- Modèle non-linéaire entraîné et évalué en **validation croisée**
- Métriques et graphiques d'évaluation interprétés dans le **contexte métier**
- Seuil de classification optimisé

## Tâches

### 4.1 Planification de l'approche (avant de coder)
- [ ] Mettre sur papier l'approche de modélisation :
  - Méthodologie de découpage train/test
  - Métriques d'évaluation prioritaires (recall ? f1 ? precision-recall AUC ?)
  - Stratégie pour gérer le déséquilibre des classes
- [ ] Justifier les choix en fonction du contexte métier :
  - Faux négatif = manquer un employé qui va démissionner → **coûteux**
  - Faux positif = alerter à tort sur un employé stable → **moins grave**
  - → Privilégier le **recall** sur la classe "démission"

### 4.2 Feature Engineering avancé
- [ ] Créer de nouvelles features dérivées :
  - `ratio_anciennete_experience` : loyauté relative
  - `satisfaction_moyenne` : indicateur global de satisfaction
  - `ecart_evaluation` : progression ou régression de performance
  - `anciennete_sans_promotion` : frustration potentielle
  - `revenu_par_annee_experience` : adéquation salaire/expérience
  - Autres features métier pertinentes
- [ ] Évaluer l'impact de chaque nouvelle feature sur la performance
- [ ] Garder le code organisé : fonctions pour le feature engineering

### 4.3 Gestion du déséquilibre des classes
- [ ] **Approche 1 — class_weight** :
  - Utiliser `class_weight='balanced'` dans le modèle
  - Ou spécifier manuellement les poids
- [ ] **Approche 2 — Resampling** (si class_weight insuffisant) :
  - **Oversampling** : SMOTE via `imblearn` (augmenter la classe minoritaire)
  - **Undersampling** : RandomUnderSampler (réduire la classe majoritaire)
  - **Combinaison** : SMOTETomek ou SMOTEENN
  - **Attention** : appliquer le resampling UNIQUEMENT sur le train set
- [ ] Comparer les résultats des différentes approches

### 4.4 Validation croisée stratifiée
- [ ] Utiliser `StratifiedKFold` (5 ou 10 folds)
- [ ] Pour chaque fold, stocker les métriques dans une liste :
  - recall, precision, f1-score, accuracy, AUC-PR
- [ ] Calculer la **moyenne** et l'**écart-type** de chaque métrique sur les folds
  - Moyenne → performance attendue
  - Écart-type → stabilité du modèle (capacité à généraliser)
- [ ] Interpréter : un écart-type élevé indique un modèle instable

### 4.5 Comparaison de modèles non-linéaires
- [ ] Tester plusieurs modèles avec la même validation croisée :
  - `RandomForestClassifier` (avec class_weight='balanced')
  - `XGBClassifier` (avec scale_pos_weight)
  - `CatBoostClassifier` (avec auto_class_weights='Balanced')
- [ ] Comparer les performances moyennes en validation croisée
- [ ] Sélectionner le meilleur modèle

### 4.6 Optimisation du seuil de classification
- [ ] Tracer la **courbe Precision-Recall** :
  - Utiliser `precision_recall_curve` de sklearn
  - Identifier le seuil optimal selon le contexte métier
- [ ] Comparer avec le seuil par défaut (0.5)
- [ ] Appliquer le seuil optimal et recalculer les métriques
- [ ] Optionnel : tracer la courbe ROC (mais attention à son interprétation avec des classes déséquilibrées)

### 4.7 Évaluation finale
- [ ] Entraîner le modèle sélectionné sur tout le train set
- [ ] Évaluer sur le test set avec le seuil optimal
- [ ] Calculer et afficher :
  - Matrice de confusion (avec labels métier)
  - Classification report
  - Courbe Precision-Recall avec AUC
- [ ] Interpréter dans le contexte métier :
  - Combien de démissionnaires le modèle détecte-t-il ? (recall)
  - Parmi les alertes, combien sont de vrais démissionnaires ? (precision)
  - Le modèle est-il utile par rapport au baseline Dummy ?

### 4.8 Organisation du code
- [ ] Créer des fonctions réutilisables :
  - `evaluate_model(model, X_train, X_test, y_train, y_test)` → métriques
  - `cross_validate_model(model, X, y, cv)` → résultats CV
  - `plot_precision_recall_curve(model, X_test, y_test)` → graphique
- [ ] Organiser le notebook en sections claires (une par expérimentation)
- [ ] Documenter les résultats intermédiaires dans des cellules markdown

## Points de vigilance
- **Resampling uniquement sur le train** : ne JAMAIS appliquer SMOTE/undersampling sur le test set
- **Courbe ROC trompeuse** : avec des classes déséquilibrées, la courbe Precision-Recall est plus informative que la ROC
- **Accuracy trompeuse** : un modèle qui prédit toujours "Non" aura une haute accuracy mais sera inutile
- **Phase itérative** : garder le code organisé, utiliser des fonctions pour ne pas dupliquer le code
- **Contexte métier** : nuancer l'interprétation (faux négatif plus grave que faux positif en RH)

## Ressources
- Chapitre "Préparez vos données pour un modèle supervisé" (feature engineering)
- Chapitre "Evaluez de manière plus poussée vos modèles de classification"
- Tutoriels undersampling et oversampling (imblearn)
- Documentation sklearn : StratifiedKFold, precision_recall_curve
