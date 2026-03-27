# Note : PCA (Principal Component Analysis) — Pertinence pour le projet

## Qu'est-ce que le PCA ?

Le PCA (Principal Component Analysis) est une technique de **réduction de dimensionnalité**. Elle transforme un ensemble de variables corrélées en un nombre plus petit de variables non corrélées appelées **composantes principales**, en conservant le maximum de variance (d'information) possible.

### Fonctionnement

1. Centrer les données (soustraire la moyenne)
2. Calculer la matrice de covariance
3. Extraire les vecteurs propres (directions de variance maximale) et valeurs propres (quantité de variance expliquée)
4. Projeter les données sur les k premiers vecteurs propres

### Cas d'usage typiques

- Haute dimensionnalité (centaines/milliers de features)
- Features fortement corrélées entre elles
- Visualisation (réduire à 2-3 dimensions)
- Réduire le temps d'entraînement d'un modèle

### Limites

- Les composantes perdent en interprétabilité (ce ne sont plus des features "métier")
- Suppose des relations linéaires entre variables
- Sensible aux échelles → nécessite une standardisation préalable

---

## Pourquoi le PCA n'est pas retenu pour ce projet

### Contexte du projet

- **1 470 lignes, 40 features** (après encodage et feature engineering)
- Objectif : prédire le départ des employés (classification binaire)
- Les features incluent des variables numériques et des variables catégorielles encodées en one-hot

### Arguments contre l'utilisation du PCA

1. **Ratio features/observations acceptable** — 40 features pour 1 470 lignes ne pose pas de problème de dimensionnalité. La réduction n'est pas nécessaire pour les algorithmes classiques (Random Forest, Gradient Boosting, etc.).

2. **Perte d'interprétabilité** — Le projet porte sur la prédiction de départ des employés, un sujet RH où il est important de comprendre *quelles variables* influencent le départ (satisfaction, ancienneté, salaire...). Le PCA transformerait ces variables en composantes abstraites (PC1, PC2...) difficilement exploitables par les équipes métier.

3. **Variables one-hot encodées** — Une partie significative des 40 features provient du OneHotEncoding de variables catégorielles (statut marital, département, poste...). Le PCA sur des variables binaires est peu pertinent car il est conçu pour capturer la variance de variables continues.

4. **Pas de problème de performance** — Le temps d'entraînement n'est pas un enjeu avec 1 470 lignes et 40 features. La réduction de dimensionnalité n'apporterait pas de gain significatif.

### Alternative retenue

Plutôt que de réduire la dimensionnalité avec le PCA, l'approche privilégiée est la **sélection de features** (feature importance, permutation importance), qui permet de :
- Identifier les variables les plus influentes sur le départ
- Conserver l'interprétabilité métier
- Simplifier le modèle si nécessaire, sans perdre le lien avec les données d'origine
