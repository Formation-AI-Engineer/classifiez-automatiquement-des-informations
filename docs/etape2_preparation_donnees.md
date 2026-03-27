# Étape 2 — Préparez la donnée pour la modélisation

## Objectif
Transformer le DataFrame central en un jeu de données prêt pour l'entraînement d'un modèle de classification (matrices X et y compatibles avec `sklearn.fit()`).

## Prérequis
- Avoir finalisé l'étape 1 (DataFrame central nettoyé et exploré)

## Résultats attendus
- Un DataFrame `X` contenant les features prêtes pour la modélisation
- Un Series `y` contenant la variable cible encodée (0/1)
- Des **fonctions Python** encapsulant les transformations (réutilisabilité)

## Tâches

### 2.1 Définition de la cible et des features
- [x] Séparer la variable cible `a_quitte_l_entreprise` → `y`
- [x] Encoder `y` en numérique : Oui → 1, Non → 0
- [x] Supprimer les colonnes non pertinentes pour la modélisation :
  - Colonnes d'identifiants (`id_employee`, etc.)
  - Colonnes redondantes identifiées à l'étape 1
- [x] Lister les features retenues pour `X`

### 2.2 Feature Engineering
- [x] Créer des features dérivées potentiellement utiles :
  - `ratio_anciennete_experience` = `annees_dans_l_entreprise` / `annee_experience_totale`
  - `anciennete_sans_promotion` = `annees_dans_l_entreprise` - (ancienneté - `annees_depuis_la_derniere_promotion`)
  - `satisfaction_moyenne` = moyenne des 4 scores de satisfaction
  - `ecart_evaluation` = `note_evaluation_actuelle` - `note_evaluation_precedente`
  - Ou toute autre feature dérivée pertinente métier
- [x] Vérifier l'absence de valeurs aberrantes dans les features dérivées (ex: division par zéro pour le ratio)

> **Pourquoi ici ?** Les features dérivées sont numériques et doivent être incluses dans l'analyse de corrélation qui suit (tâche 2.3). Les créer après les corrélations obligerait à refaire l'analyse.

### 2.3 Analyse des corrélations
- [x] **Matrice de corrélation de Pearson** :
  - Calculer sur toutes les features numériques (y compris les features dérivées de 2.2)
  - Visualiser avec un heatmap (seaborn)
  - Identifier les paires avec |r| > 0.7 (forte corrélation linéaire)
  - Décider quelles features éliminer pour réduire la multicolinéarité (justifier)
- [x] **Matrice de corrélation de Spearman** (optionnel mais recommandé) :
  - Comparer avec Pearson pour détecter les relations non-linéaires monotones
- [x] **Pairplot** :
  - Tracer un pairplot sur les features numériques (coloré par la variable cible)
  - Identifier visuellement les corrélations non-linéaires
  - Si trop de features, sélectionner les plus pertinentes identifiées à l'étape 1

### 2.4 Encodage des variables catégorielles
- [x] Identifier toutes les features catégorielles restantes dans X
- [x] Choisir la méthode d'encodage adaptée pour chaque feature :
  - **Variables binaires** (`genre`, `heure_supplementaires`) : mapping simple (0/1)
  - **Variables ordinales** (`niveau_education`, `satisfaction_*`, `niveau_hierarchique`, `frequence_deplacement`) : OrdinalEncoder ou conserver les valeurs numériques existantes (1-4, 1-5)
  - **Variables nominales** (`departement`, `poste`, `statut_marital`, `domaine_etude`) : OneHotEncoder
    - OneHotEncoder si peu de modalités (< 5-6)
    - Pour les variables à nombreuses modalités : regrouper les modalités rares avant d'appliquer OneHotEncoder
- [x] Appliquer l'encodage et vérifier le résultat
- [x] Justifier chaque choix d'encodage dans le notebook

> **Note sur le TargetEncoder** : le TargetEncoder utilise la variable cible pour encoder, ce qui provoque du **data leakage** s'il est appliqué avant le split train/test. À ce stade (pas encore de split), privilégier le OneHotEncoder pour les variables nominales. Le TargetEncoder pourra être testé à l'étape 4 après le split.

### 2.5 Vérification finale
- [x] Vérifier que `X` ne contient que des valeurs numériques (`X.dtypes`)
- [x] Vérifier l'absence de valeurs manquantes dans X et y
- [x] Vérifier que `X.shape[0] == y.shape[0]`
- [x] Tester que `X` peut être injecté dans `sklearn` sans erreur : `DummyClassifier().fit(X, y)`
- [x] Afficher les types et dimensions finales de X et y
- [x] Résumer les transformations appliquées (nombre de features avant/après)

### 2.6 Encapsulation en fonctions
- [x] Créer une fonction `prepare_features(df)` → retourne X, y
  - Inclut : séparation cible, suppression colonnes inutiles, feature engineering
- [x] Créer une fonction `encode_features(X)` → retourne X encodé
  - Inclut : encodage binaire, ordinal, one-hot
- [x] Stocker ces fonctions dans le notebook ou dans `src/` pour réutilisation
- [x] Tester les fonctions : `X, y = prepare_features(df)` puis `X = encode_features(X)` doit produire le même résultat que le traitement pas-à-pas

## Points de vigilance
- **Ordre logique** : Feature Engineering → Corrélations → Encodage. Les features dérivées doivent exister avant l'analyse de corrélation, et l'encodage vient en dernier car il ne doit pas polluer la matrice de corrélation de Pearson.
- **OneHotEncoder vs OrdinalEncoder** : les variables ordinales (satisfaction, niveau) doivent conserver leur ordre. Le OneHotEncoder est réservé aux variables nominales sans ordre.
- **Corrélation** : ne peut être calculée de manière fiable que sur des features numériques continues ou ordinales. Les variables encodées en one-hot ne doivent pas être incluses dans la matrice de corrélation de Pearson.
- **Data leakage** : ne pas utiliser de TargetEncoder avant le split train/test (étape 3). S'assurer qu'aucune feature ne "fuit" la cible (ex: colonne renseignée uniquement après la démission).
- **Fonctions** : encapsuler les transformations dans des fonctions pour les réutiliser lors de la comparaison des modèles aux étapes suivantes.

## Ressources
- Chapitre "Transformez les variables pour faciliter l'apprentissage du modèle" (Initiez-vous au ML)
- Screencast sur la matrice de corrélation (Maîtrisez l'apprentissage supervisé)
