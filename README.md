# Identifiez les causes d'attrition au sein d'une ESN

Projet de HR Analytics pour TechNova Partners : analyse des causes de démission et modélisation prédictive de l'attrition.

## Prérequis

- Python 3.10+
- Git
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
git clone <url-du-repo>
cd identifiez-les-causes-d-attrition-esn
uv sync
```

## Utilisation

```bash
uv run jupyter notebook
```

## Structure du projet

```
├── data/               # Données (3 fichiers CSV sources)
├── docs/               # Documentation et fiches de tâches
├── notebook/           # Notebooks Jupyter
├── outputs/            # Résultats et visualisations
├── src/                # Modules Python
├── .env.example        # Template des variables d'environnement
├── pyproject.toml      # Configuration du projet et dépendances
└── README.md
```

## Données

| Fichier | Source | Description |
|---------|--------|-------------|
| `extrait_sirh.csv` | SIRH | Infos employé : poste, âge, salaire, ancienneté, données sociodémo |
| `extrait_eval.csv` | SI Évaluations | Notes de performance, satisfaction, heures sup |
| `extrait_sondage.csv` | Sondage annuel | Bien-être, formations, déplacements, variable cible `a_quitte_l_entreprise` |
