# Étape 1 — Analyse exploratoire des fichiers de données

## Objectif
Explorer, comprendre et nettoyer les 3 fichiers de données. Créer un DataFrame central par jointure. Faire ressortir les **différences clés entre démissionnaires et non-démissionnaires**.

## Prérequis
- Environnement virtuel opérationnel (étape 0)
- Notebook Jupyter créé

## Résultats attendus
- Un DataFrame central issu de la jointure des 3 fichiers
- Des statistiques descriptives sur chaque fichier et le fichier central
- Des graphiques mettant en évidence les différences entre les deux groupes d'employés

## Tâches

### 1.1 Chargement et inspection des fichiers
- [x] Charger les 3 CSV avec `pandas.read_csv()`
- [x] Vérifier les dimensions de chaque fichier (`.shape`)
- [x] Inspecter les premières lignes (`.head()`)
- [x] Vérifier les types de données (`.dtypes` / `.info()`)
- [x] Identifier les valeurs manquantes (`.isnull().sum()`)
- [x] Identifier les doublons (`.duplicated().sum()`)

### 1.2 Compréhension des colonnes
- [ ] Documenter chaque colonne (libellé, type quanti/quali, modalités)
- [ ] Identifier les colonnes quantitatives vs qualitatives
- [ ] Identifier les colonnes ordinales (notes de satisfaction 1-4, niveau éducation 1-5, niveau hiérarchique 1-5)
- [ ] Repérer les colonnes nécessitant un nettoyage :
  - `augementation_salaire_precedente` : format "XX %" → convertir en float
  - `eval_number` : format "E_X" → extraire l'identifiant numérique
  - `code_sondage` : format "000X" → extraire l'identifiant numérique
  - `heure_supplementaires` : Oui/Non → encoder
  - `a_quitte_l_entreprise` : Oui/Non → encoder
  - `ayant_enfants` : Y/N → encoder

### 1.3 Nettoyage des données
- [ ] Nettoyer `augementation_salaire_precedente` : retirer " %" et convertir en float
- [ ] Normaliser les clés de jointure :
  - Extraire le numérique de `eval_number` (E_X → X)
  - Extraire le numérique de `code_sondage` (000X → X)
  - Renommer en colonne commune (ex: `id_employee`)
- [ ] Vérifier la cohérence des identifiants entre les 3 fichiers
- [ ] Traiter les valeurs aberrantes éventuelles (utiliser `.describe()` et boxplots)
- [ ] Utiliser `.apply()` de Pandas pour les transformations de colonnes (recommandé par le sujet)

### 1.4 Jointure des fichiers
- [ ] Choisir le type de jointure adapté (inner, left, outer) — justifier le choix
- [ ] Réaliser la jointure des 3 fichiers sur l'identifiant normalisé
- [ ] Vérifier le résultat : nombre de lignes, colonnes, valeurs manquantes après jointure
- [ ] Supprimer les colonnes d'identifiants redondantes après jointure

### 1.5 Statistiques descriptives
- [ ] **Sur chaque fichier séparément** :
  - `.describe()` pour les variables quantitatives
  - `.value_counts()` pour les variables qualitatives
- [ ] **Sur le DataFrame central** :
  - Statistiques descriptives par groupe (démissionnaires vs non-démissionnaires)
  - Utiliser `.groupby('a_quitte_l_entreprise').describe()` ou `.agg()`
  - Comparer les moyennes, médianes, distributions entre les 2 groupes
  - Taux d'attrition global : proportion de "Oui" vs "Non"

### 1.6 Visualisations exploratoires
- [ ] **Distribution de la variable cible** : countplot / pie chart du taux d'attrition
- [ ] **Variables quantitatives vs cible** :
  - Boxplots ou violinplots : âge, revenu, ancienneté, distance, etc. par groupe
  - Histogrammes superposés par groupe
- [ ] **Variables qualitatives vs cible** :
  - Barplots empilés ou groupés : département, poste, genre, statut marital, etc. par groupe
  - Taux d'attrition par modalité (ex: taux de démission par département)
- [ ] **Relations entre variables** :
  - Heatmap de corrélation pour les variables quantitatives
  - Identifier les paires fortement corrélées
- [ ] **Satisfaction et attrition** :
  - Comparer les scores de satisfaction (environnement, travail, équipe, équilibre pro/perso) entre les 2 groupes
- [ ] **Heures supplémentaires et attrition** :
  - Analyser si les heures sup sont un facteur discriminant
- [ ] **Revenu et attrition** :
  - Distribution des revenus par groupe
  - Revenu moyen par département × statut de départ

### 1.7 Synthèse des insights
- [ ] Lister les insights clés identifiés lors de l'EDA
- [ ] Formuler des hypothèses sur les causes d'attrition à tester via la modélisation
- [ ] Identifier les variables les plus prometteuses pour le modèle

## Points de vigilance
- Ne pas se précipiter vers l'analyse avant d'avoir bien compris chaque colonne
- Bien choisir le type de graphique selon le type de variables (quanti vs quali)
- Vérifier que la jointure ne perd pas de lignes de manière inattendue
- Les notes de satisfaction sont **ordinales** (pas catégorielles) : garder l'ordre

## Ressources
- Chapitre "Améliorez un jeu de données" du cours d'initiation au ML
- Notebook exemple d'exploration de données en Python (OpenClassrooms)
