# Étape 0 — Préparez l'environnement de travail

## Objectif
Mettre en place l'environnement de développement Python isolé pour le projet.

## Résultat attendu
- Fichier `pyproject.toml` contenant les dépendances du projet
- Environnement virtuel fonctionnel avec tous les packages installés

## Tâches

- [ ] Initialiser le projet avec `uv init`
- [ ] Configurer `pyproject.toml` avec les dépendances nécessaires :
  - pandas, numpy, matplotlib, seaborn (data & viz)
  - scikit-learn (modélisation)
  - shap (interprétabilité)
  - imbalanced-learn (gestion du déséquilibre des classes)
  - xgboost et/ou catboost (modèles non-linéaires)
  - jupyter, ipykernel, ipywidgets (notebooks)
- [ ] Exécuter `uv sync` pour installer les dépendances
- [ ] Vérifier que `uv run jupyter notebook` se lance correctement
- [ ] Créer la structure de dossiers : `data/`, `docs/`, `notebook/`, `outputs/`, `src/`
- [ ] Créer le fichier `.gitignore` adapté
- [ ] Créer le fichier `.env.example`
- [ ] Faire le premier commit git

## Points de vigilance
- **Ne pas** réutiliser l'environnement virtuel d'un projet précédent
- Utiliser `uv` (recommandé) ou Poetry
- S'assurer que Python >= 3.10

## Statut : EN COURS
