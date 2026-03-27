# Bilan du premier test des modèles (étape 3)

## Contexte

- **Jeu de données** : 1 470 lignes, 40 features numériques
- **Variable cible** : Attrition binaire (1 233 Non / 237 Oui → ~83.9% / ~16.1%)
- **Split** : 80/20 stratifié (X_train : 1 176 lignes, X_test : 294 lignes)
- **Scaling** : StandardScaler fit sur X_train uniquement (utilisé pour LogisticRegression)

---

## Résultats par modèle

### Modèle 1 — DummyClassifier (baseline)

| Métrique        | Train  | Test   |
|-----------------|--------|--------|
| Accuracy        | 0.8384 | 0.8401 |
| Precision Oui   | 0.00   | 0.00   |
| Recall Oui      | 0.00   | 0.00   |
| F1-score Oui    | 0.00   | 0.00   |
| Macro avg F1    | 0.46   | 0.46   |
| Weighted avg F1 | 0.76   | 0.77   |

### Modèle 2 — LogisticRegression

| Métrique        | Train  | Test   |
|-----------------|--------|--------|
| Accuracy        | 0.8954 | 0.8639 |
| Precision Oui   | 0.81   | 0.64   |
| Recall Oui      | 0.46   | 0.34   |
| F1-score Oui    | 0.59   | 0.44   |
| Macro avg F1    | 0.76   | 0.68   |
| Weighted avg F1 | 0.88   | 0.85   |

### Modèle 3 — RandomForestClassifier

| Métrique        | Train  | Test   |
|-----------------|--------|--------|
| Accuracy        | 1.0000 | 0.8435 |
| Precision Oui   | 1.00   | 0.54   |
| Recall Oui      | 1.00   | 0.15   |
| F1-score Oui    | 1.00   | 0.23   |
| Macro avg F1    | 1.00   | 0.57   |
| Weighted avg F1 | 1.00   | 0.80   |

---

## Problèmes identifiés

### 1. Déséquilibre des classes

Le jeu de données contient ~84% de "Non" contre ~16% de "Oui". Conséquences observées :

- Le DummyClassifier atteint 84% d'accuracy en prédisant uniquement "Non" — l'accuracy seule est un indicateur trompeur
- Les modèles entraînés sans gestion du déséquilibre tendent à privilégier la classe majoritaire
- Le warning `UndefinedMetricWarning: Precision is ill-defined` est déclenché parce que le DummyClassifier ne prédit jamais la classe "Oui" (0 prédictions → division par 0 pour la précision)

### 2. Recall insuffisant sur la classe "Oui"

C'est le problème central : les modèles ne détectent pas les départs.

- **DummyClassifier** : recall = 0.00 (aucun départ détecté)
- **LogisticRegression** : recall = 0.34 en test (seulement 16 départs détectés sur 47)
- **RandomForest** : recall = 0.15 en test (seulement 7 départs détectés sur 47)

Dans un contexte RH, manquer un employé sur le point de partir est plus coûteux qu'une fausse alerte. Le recall sur "Oui" est donc la métrique prioritaire à améliorer.

### 3. Overfitting du RandomForest

Le RandomForest avec paramètres par défaut montre un overfitting sévère :

- Accuracy train = 1.0000 vs accuracy test = 0.8435 (écart de 0.1565)
- Recall "Oui" train = 1.00 vs recall "Oui" test = 0.15

Le modèle mémorise les données d'entraînement au lieu de généraliser. Les paramètres par défaut (pas de limite de profondeur, arbres complets) permettent au modèle de surapprendre chaque exemple du train set.

### 4. LogisticRegression : gain modeste

- Gain d'accuracy vs Dummy : +0.0238 (0.8401 → 0.8639), marginal
- Recall "Oui" en test = 0.34 : le modèle linéaire détecte un tiers des départs, ce qui reste insuffisant
- Les métriques train/test sont relativement proches → pas d'overfitting, mais les performances plafonnent — signe que les relations dans les données sont probablement non-linéaires

---

## Axes d'amélioration (étape 4)

1. **Gestion du déséquilibre** : `class_weight='balanced'`, SMOTE, ou sous-échantillonnage
2. **Tuning des hyperparamètres** : limiter la profondeur du RandomForest (`max_depth`, `min_samples_leaf`) pour réduire l'overfitting
3. **Optimisation du seuil de décision** : ajuster le seuil de classification (au lieu de 0.5 par défaut) pour favoriser le recall
4. **Sélection de features** : réduire le nombre de variables pour limiter le bruit et le surapprentissage
5. **Validation croisée** : utiliser une cross-validation pour une estimation plus robuste des performances
