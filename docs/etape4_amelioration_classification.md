# Étape 4 — Améliorez l'approche de classification

## Objectif
Améliorer la modélisation en tenant compte du **déséquilibre des classes** et du **contexte métier RH**.

## Prérequis
- Avoir finalisé l'étape 3 (baseline établie, axes d'amélioration identifiés)
- Variables disponibles : `X`, `y`, `X_train`, `X_test`, `y_train`, `y_test`, `X_train_scaled`, `X_test_scaled`, `scaler`, `df_resultats`
- Modèles de référence : `dummy`, `lr`, `rf`
- Fonctions existantes : `prepare_features()`, `encode_features()`

## Résultats attendus
- Des jeux train/test issus d'une stratification, avec des features supplémentaires par rapport aux données d'origine
- Un modèle non-linéaire entraîné et testé
- Des métriques et graphiques d'évaluation calculés en **validation croisée** et interprétés dans le **contexte métier**
- Un seuil de classification optimisé

## Tâches

### 4.1 Planification de l'approche (avant de coder)
**Contexte métier :**
- L'objectif est de détecter les employés susceptibles de quitter l'entreprise
- Un **faux négatif** (employé qui part sans être détecté) est coûteux : perte de compétences, coût de recrutement et de formation du remplaçant
- Un **faux positif** (fausse alerte sur un employé stable) est moins grave : une conversation préventive avec un employé satisfait n'a pas de conséquence négative

**Métriques d'évaluation prioritaires :**
- **Recall sur la classe "Oui"** : métrique principale — maximiser la détection des départs
- **F1-score sur la classe "Oui"** : compromis entre recall et precision, pour éviter un modèle qui prédit "Oui" à tout le monde
- **AUC Precision-Recall** : évaluation globale de la qualité du modèle sur la classe minoritaire (plus pertinente que l'AUC-ROC avec des classes déséquilibrées)
- **Accuracy** : indicateur secondaire, trompeur avec des classes déséquilibrées (baseline Dummy = 84%)

**Méthodologie de découpage :**
- Split train/test 80/20 stratifié déjà en place (étape 3)
- **Validation croisée stratifiée** (StratifiedKFold, 5 folds) pour une estimation robuste des performances et la détection d'overfitting

**Stratégie pour le déséquilibre des classes (par ordre de priorité) :**
1. `class_weight='balanced'` dans les modèles — approche la plus simple, à tester en premier
2. Feature engineering complémentaire — seulement si les performances restent insuffisantes
3. Resampling (SMOTE / undersampling via imblearn) — dernier recours si les approches précédentes ne suffisent pas

**Modèles à tester :**
- RandomForestClassifier (avec `class_weight='balanced'`)
- XGBClassifier (avec `scale_pos_weight`)
- CatBoostClassifier (avec `auto_class_weights='Balanced'`)

**Seuil de classification :**
- Le seuil par défaut (0.5) n'est pas optimal pour des classes déséquilibrées
- Utiliser la courbe Precision-Recall pour identifier le seuil qui maximise le recall tout en maintenant une precision acceptable

- [x] Mettre sur papier l'approche de modélisation :
  - Méthodologie de découpage train/test (déjà fait en 3.1 : split 80/20 stratifié)
  - Métriques d'évaluation prioritaires (recall ? f1 ? precision-recall AUC ?)
  - Stratégie pour gérer le déséquilibre des classes
- [x] Justifier les choix en fonction du contexte métier :
  - Faux négatif = manquer un employé qui va démissionner → **coûteux**
  - Faux positif = alerter à tort sur un employé stable → **moins grave**
  - → Privilégier le **recall** sur la classe "démission"

### 4.2 Fonctions utilitaires (avant la modélisation)
> Créer les fonctions réutilisables AVANT de lancer les expérimentations, pour éviter la duplication de code constatée en étape 3.

- [x] `evaluate_model(model, X_train, X_test, y_train, y_test)` → affiche matrice de confusion, classification report, et retourne un dict de métriques
- [ ] `cross_validate_model(model, X, y, cv)` → exécute une validation croisée stratifiée et retourne les métriques moyennes + écart-type
- [ ] `plot_pr_curve(model, X_test, y_test)` → trace la courbe precision-recall et retourne le seuil optimal
- [x] Utiliser `zero_division=0` dans tous les appels de métriques

### 4.3 Modèles non-linéaires avec gestion du déséquilibre
> Utiliser des modèles où l'on peut pondérer l'importance des classes via `class_weight`.

- [x] `RandomForestClassifier` avec `class_weight='balanced'`
- [x] `XGBClassifier` avec `scale_pos_weight`
- [x] `CatBoostClassifier` avec `auto_class_weights='Balanced'`
- [x] Comparer les performances avec les modèles de l'étape 3 (sans pondération)
- [x] Évaluer l'impact de `class_weight` sur le recall de la classe "Oui"

### 4.4 Validation croisée stratifiée
- [ ] Utiliser `StratifiedKFold` (5 folds)
- [ ] Pour chaque fold, stocker les métriques dans une liste : recall, precision, f1-score, accuracy, AUC-PR
- [ ] Calculer la **moyenne** et l'**écart-type** de chaque métrique sur les folds
  - Moyenne → performance attendue
  - Écart-type → stabilité du modèle (capacité à généraliser)
- [ ] Interpréter : un écart-type élevé indique un modèle instable / overfitting
- [ ] Sélectionner le meilleur modèle → **CatBoost**

### 4.5 Optimisation du seuil de classification
- [ ] Tracer la **courbe Precision-Recall** :
  - Utiliser `precision_recall_curve` de sklearn
  - Identifier le seuil optimal selon le contexte métier (privilégier le recall)
- [ ] Comparer avec le seuil par défaut (0.5)
- [ ] Appliquer le seuil optimal et recalculer les métriques
- [ ] Optionnel : tracer la courbe ROC (mais attention à son interprétation avec des classes déséquilibrées)

### 4.6 Feature Engineering complémentaire (si besoin d'améliorer)
> **"Une fois les étapes précédentes sécurisées"** — ne passer au feature engineering que si les performances restent insuffisantes.
>
> **Rappel** : les features suivantes sont déjà créées dans `prepare_features()` (étape 2) :
> `ratio_anciennete_experience`, `satisfaction_moyenne`, `ecart_evaluation`, `anciennete_sans_promotion`

- [ ] Créer de nouvelles features complémentaires :
  - `revenu_par_annee_experience` : adéquation salaire/expérience → **dégradation**, feature écartée
  - Autres features métier pertinentes si identifiées
- [ ] Intégrer dans `prepare_features()` pour garder le code centralisé
- [ ] Ré-exécuter le pipeline (prepare → encode → split → scale) avec les nouvelles features
- [ ] Évaluer l'impact sur la performance du meilleur modèle

### 4.7 Resampling (si les efforts précédents ne suffisent pas)
> Dernier recours si `class_weight` + feature engineering n'apportent pas une performance suffisante.

- [ ] **Oversampling** : SMOTE via `imblearn` (augmenter la classe minoritaire)
- [ ] **Undersampling** : RandomUnderSampler (réduire la classe majoritaire)
- [ ] **Combinaison** : SMOTETomek
- [ ] **Attention** : resampling appliqué UNIQUEMENT sur le train set
- [ ] Comparer avec les résultats obtenus avec `class_weight` → **class_weight reste supérieur**

### 4.8 Évaluation finale et interprétation
- [ ] Entraîner le meilleur modèle sur tout le train set (avec le meilleur paramétrage trouvé)
- [ ] Évaluer sur le test set avec le seuil optimal
- [ ] Calculer et afficher :
  - Matrice de confusion (avec labels métier)
  - Classification report
  - Courbe Precision-Recall avec AUC
- [ ] Interpréter dans le contexte métier :
  - Combien de démissionnaires le modèle détecte-t-il ? (recall)
  - Parmi les alertes, combien sont de vrais démissionnaires ? (precision)
  - Le modèle est-il utile par rapport au baseline Dummy ?

## Points de vigilance
- **Pas de duplication** : les features de l'étape 2 sont déjà dans `prepare_features()`, ne pas les recréer
- **Fonctions d'abord** : créer les fonctions utilitaires (4.2) AVANT les expérimentations (4.3-4.7)
- **class_weight d'abord, resampling ensuite** : le resampling n'est à tester que si `class_weight` ne suffit pas
- **Feature engineering après** : seulement une fois le pipeline de modélisation sécurisé
- **Resampling uniquement sur le train** : ne JAMAIS appliquer SMOTE/undersampling sur le test set
- **Courbe ROC trompeuse** : avec des classes déséquilibrées, la courbe Precision-Recall est plus informative
- **Accuracy trompeuse** : un modèle qui prédit toujours "Non" aura une haute accuracy mais sera inutile
- **Split existant** : réutiliser `X_train`, `X_test`, `y_train`, `y_test` de l'étape 3 (sauf si features changent en 4.6)
- **Contexte métier** : faux négatif plus grave que faux positif en RH
- **Code organisé** : séparer chaque expérimentation en sections claires dans le notebook
- **Optionnel** : utiliser les pipelines sklearn pour mieux organiser les modélisations

## Ressources
- Chapitre "Préparez vos données pour un modèle supervisé" (feature engineering)
- Chapitre "Evaluez de manière plus poussée vos modèles de classification"
- Tutoriels undersampling et oversampling (imblearn)
- Documentation sklearn : StratifiedKFold, precision_recall_curve
