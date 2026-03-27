# Étape 1 — Analyse exploratoire des fichiers de données

## Objectif
Explorer, comprendre et nettoyer les 3 fichiers de données. Créer un DataFrame central par jointure. Faire ressortir les **différences clés entre démissionnaires et non-démissionnaires**.

## Prérequis
- Environnement virtuel opérationnel (étape 0)
- Notebook Jupyter créé

## Résultats attendus
- Un DataFrame central issu de la jointure des 3 fichiers
- Des statistiques descriptives sur le fichier central
- Des graphiques mettant en évidence les différences entre les deux groupes d'employés

## Tâches

### 1.1 Inspection des fichiers
- [x] Charger les 3 CSV avec `pandas.read_csv()`
- [x] Vérifier les dimensions de chaque fichier (`.shape`)
- [x] Inspecter les premières lignes (`.head()`)
- [x] Vérifier les types de données (`.dtypes` / `.info()`)
- [x] Statistiques descriptives par fichier (`.describe()`, `.describe(include=['object'])`, `.value_counts()`)
- [x] Identifier les valeurs manquantes (`.isnull().sum()`)
- [x] Identifier les doublons (`.duplicated().sum()`)
- [x] Documenter chaque colonne (libellé, type catégorielle/numérique, modalités)
- [x] Identifier les colonnes numériques vs catégorielles
- [x] Identifier les colonnes ordinales (notes de satisfaction 1-4, niveau éducation 1-5, niveau hiérarchique 1-5)
- [x] Identifier les colonnes constantes (aucun pouvoir discriminant)
- [x] Repérer les colonnes nécessitant un nettoyage :
  - `augementation_salaire_precedente` : format "XX %" → convertir en float
  - `eval_number` : format "E_X" → extraire l'identifiant numérique
  - `code_sondage` → renommer en `id_employee`

### 1.2 Nettoyage des données
- [x] Nettoyer `augementation_salaire_precedente` : retirer " %" et convertir en float
- [x] Normaliser les clés de jointure :
  - Extraire le numérique de `eval_number` (E_X → X)
  - Renommer `code_sondage` en `id_employee` (déjà int)
  - Colonne commune `id_employee` dans les 3 fichiers
- [x] Vérifier la cohérence des identifiants entre les 3 fichiers (fait en 1.1)
- [x] Supprimer les colonnes constantes : `nombre_heures_travailless`, `ayant_enfants`, `nombre_employee_sous_responsabilite`
- [x] Utiliser `.apply()` de Pandas pour les transformations de colonnes

### 1.3 Jointure des fichiers
- [x] Choisir le type de jointure adapté (inner) — justifié par la correspondance parfaite des identifiants
- [x] Réaliser la jointure des 3 fichiers sur `id_employee`
- [x] Vérifier le résultat : 1 470 lignes, 29 colonnes, 0 valeur manquante

### 1.4 Statistiques descriptives du DataFrame central
- [x] Répartition de la variable cible : 1 233 Non (83.88%) vs 237 Oui (16.12%)
- [x] Statistiques descriptives par groupe (démissionnaires vs non-démissionnaires)
  - `.groupby('a_quitte_l_entreprise').describe().T`
  - Comparaison des moyennes et médianes par groupe

### 1.5 Visualisations exploratoires
- [x] **Distribution de la variable cible** : countplot + pie chart
- [x] **Variables numériques vs cible** : boxplots par groupe (Oui/Non)
- [x] **Variables catégorielles vs cible** : taux de départ par modalité
- [x] **Relations entre variables** : heatmap de corrélation des variables numériques

### 1.6 Détection des valeurs aberrantes
- [x] Boxplots des variables numériques (déjà réalisés en 1.5 par groupe Oui/Non)
- [x] Identifier les outliers (méthode IQR)
- [x] Décision argumentée pour chaque variable : conservation (valeurs cohérentes avec le contexte métier)

### 1.7 Synthèse des insights
- [x] Lister les insights clés identifiés lors de l'EDA
- [x] Formuler des hypothèses sur les causes de départ à tester via la modélisation
- [x] Identifier les variables les plus prometteuses pour le modèle

## Points de vigilance
- Ne pas se précipiter vers l'analyse avant d'avoir bien compris chaque colonne
- Bien choisir le type de graphique selon le type de variables (numérique vs catégorielle)
- Vérifier que la jointure ne perd pas de lignes de manière inattendue
- Les notes de satisfaction sont **ordinales** (pas catégorielles) : garder l'ordre

## Ressources
- Chapitre "Améliorez un jeu de données" du cours d'initiation au ML
- Notebook exemple d'exploration de données en Python (OpenClassrooms)
