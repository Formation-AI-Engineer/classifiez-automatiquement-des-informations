# Étape 0 — Préparez l'environnement de travail

## Objectif
Mettre en place l'environnement de développement Python isolé pour le projet.

## Résultat attendu
- Fichier `pyproject.toml` contenant les dépendances du projet
- Environnement virtuel fonctionnel avec tous les packages installés

## Tâches

- [x] Initialiser le projet avec `uv init`
- [x] Configurer `pyproject.toml` avec les dépendances nécessaires :
  - pandas, numpy, matplotlib, seaborn (data & viz)
  - scikit-learn (modélisation)
  - shap (interprétabilité)
  - imbalanced-learn (gestion du déséquilibre des classes)
  - xgboost et/ou catboost (modèles non-linéaires)
  - jupyter, ipykernel, ipywidgets (notebooks)
- [x] Exécuter `uv sync` pour installer les dépendances
- [ ] Vérifier que `uv run jupyter notebook` se lance correctement
- [x] Créer la structure de dossiers : `data/`, `docs/`, `notebook/`, `outputs/`, `src/`
- [x] Créer le fichier `.gitignore` adapté
- [x] Créer le fichier `.env.example`
- [x] Faire le premier commit git

## Points de vigilance
- **Ne pas** réutiliser l'environnement virtuel d'un projet précédent
- Utiliser `uv` (recommandé) ou Poetry
- S'assurer que Python >= 3.10

## Statut : QUASI TERMINÉ (reste à vérifier jupyter)
