# Étape 2 — Préparez la donnée pour la modélisation

## Objectif
Transformer le DataFrame central en un jeu de données prêt pour l'entraînement d'un modèle de classification (matrices X et y compatibles avec `sklearn.fit()`).

## Prérequis
- Avoir finalisé l'étape 1 (DataFrame central nettoyé et exploré)

## Résultats attendus
- Un DataFrame `X` contenant les features prêtes pour la modélisation
- Un Series `y` contenant la variable cible encodée (0/1)
- Idéalement, des **fonctions Python** encapsulant les transformations (réutilisabilité)

## Tâches

### 2.1 Définition de la cible et des features
- [ ] Séparer la variable cible `a_quitte_l_entreprise` → `y`
- [ ] Encoder `y` en numérique : Oui → 1, Non → 0
- [ ] Supprimer les colonnes non pertinentes pour la modélisation :
  - Colonnes d'identifiants (`id_employee`, etc.)
  - Colonnes redondantes identifiées à l'étape 1
- [ ] Lister les features retenues pour `X`

### 2.2 Analyse des corrélations
- [ ] **Matrice de corrélation de Pearson** :
  - Calculer sur les features quantitatives uniquement
  - Visualiser avec un heatmap (seaborn)
  - Identifier les paires avec |r| > 0.7 (forte corrélation linéaire)
  - Décider quelles features éliminer pour réduire la multicolinéarité (justifier)
- [ ] **Matrice de corrélation de Spearman** (optionnel mais recommandé) :
  - Comparer avec Pearson pour détecter les relations non-linéaires monotones
- [ ] **Pairplot** :
  - Tracer un pairplot sur les features quantitatives (coloré par la variable cible)
  - Identifier visuellement les corrélations non-linéaires
  - Si trop de features, sélectionner les plus pertinentes identifiées à l'étape 1

### 2.3 Encodage des variables qualitatives
- [ ] Identifier toutes les features qualitatives restantes dans X
- [ ] Choisir la méthode d'encodage adaptée pour chaque feature :
  - **Variables binaires** (`genre`, `heure_supplementaires`, `ayant_enfants`) : LabelEncoder ou mapping simple (0/1)
  - **Variables ordinales** (`niveau_education`, `satisfaction_*`, `niveau_hierarchique`, `frequence_deplacement`) : OrdinalEncoder ou conserver les valeurs numériques existantes (1-4, 1-5)
  - **Variables nominales** (`departement`, `poste`, `statut_marital`, `domaine_etude`) : OneHotEncoder ou TargetEncoder
    - OneHotEncoder si peu de modalités (< 5-6)
    - TargetEncoder si beaucoup de modalités (ex: `poste`, `domaine_etude`)
- [ ] Appliquer l'encodage et vérifier le résultat
- [ ] Justifier chaque choix d'encodage dans le notebook

### 2.4 Feature Engineering (optionnel à ce stade, développé en étape 4)
- [ ] Créer des features dérivées potentiellement utiles :
  - `ratio_anciennete_experience` = `annees_dans_l_entreprise` / `annee_experience_totale`
  - `anciennete_sans_promotion` = `annees_dans_l_entreprise` - (ancienneté - `annees_depuis_la_derniere_promotion`)
  - `satisfaction_moyenne` = moyenne des 4 scores de satisfaction
  - `ecart_evaluation` = `note_evaluation_actuelle` - `note_evaluation_precedente`
  - Ou toute autre feature dérivée pertinente métier
- [ ] Vérifier les corrélations des nouvelles features avec les existantes

### 2.5 Vérification finale
- [ ] Vérifier que `X` ne contient que des valeurs numériques
- [ ] Vérifier l'absence de valeurs manquantes dans X et y
- [ ] Vérifier que `X.shape[0] == y.shape[0]`
- [ ] Tester que `X` peut être injecté dans `sklearn` sans erreur : `DummyClassifier().fit(X, y)`
- [ ] Afficher les types et dimensions finales de X et y

### 2.6 Encapsulation en fonctions
- [ ] Créer une fonction `prepare_features(df)` → retourne X, y
- [ ] Créer une fonction `encode_features(X)` → retourne X encodé
- [ ] Stocker ces fonctions dans le notebook ou dans `src/` pour réutilisation

## Points de vigilance
- **OneHotEncoder vs OrdinalEncoder** : bien comprendre quand utiliser l'un ou l'autre. Les variables ordinales (satisfaction, niveau) doivent conserver leur ordre.
- **Corrélation** : ne peut être calculée que sur des features numériques. Les variables encodées en one-hot ne doivent pas être incluses dans la matrice de corrélation de Pearson.
- **Data leakage** : s'assurer qu'aucune feature ne "fuit" la cible (ex: une colonne qui serait renseignée uniquement après la démission).
- **Fonctions** : prendre l'habitude d'encapsuler les transformations dans des fonctions pour les réutiliser lors de la comparaison des modèles.

## Ressources
- Chapitre "Transformez les variables pour faciliter l'apprentissage du modèle" (Initiez-vous au ML)
- Screencast sur la matrice de corrélation (Maîtrisez l'apprentissage supervisé)
