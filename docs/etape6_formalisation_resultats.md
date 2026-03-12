# Étape 6 — Formalisez vos résultats

## Objectif
Produire une **présentation PowerPoint** synthétisant l'ensemble du projet à destination d'Amandine (Manager Data Scientist) et du département RH (audience non-technique).

## Prérequis
- Avoir finalisé l'étape 5 (modèle optimisé + interprétation SHAP)

## Résultat attendu
- Une présentation `.ppt` / `.pptx` couvrant l'intégralité du projet

## Contenu de la présentation

### Slide 1 — Contexte et objectifs
- [ ] Rappel du contexte : TechNova Partners, turnover élevé, besoin d'identifier les causes
- [ ] Objectifs de la mission : analyse exploratoire, modèle prédictif, interprétation des causes

### Slide 2 — Les données
- [ ] Présentation des 3 fichiers sources (SIRH, évaluations, sondage)
- [ ] Nombre d'employés, nombre de variables
- [ ] Stratégie de rapprochement/jointure des fichiers
- [ ] Taux d'attrition observé

### Slide 3 — Hypothèses de préparation
- [ ] Choix du type de jointure et justification
- [ ] Traitement des valeurs manquantes
- [ ] Nettoyage des données (formats, types)
- [ ] Feature engineering : nouvelles variables créées et leur justification métier

### Slides 4-5 — Insights clés de l'analyse exploratoire
- [ ] Sélectionner les 5-8 insights les plus impactants (pas tout montrer)
- [ ] Graphiques clairs et lisibles
- [ ] Formuler chaque insight en une phrase compréhensible par les RH
- [ ] Exemples de bons insights :
  - "Les employés faisant des heures supplémentaires ont X fois plus de risque de démissionner"
  - "Le taux d'attrition est de XX% dans le département Y vs ZZ% dans le département W"
  - "Les employés ayant une satisfaction environnement < 2 démissionnent à XX%"

### Slide 6 — Méthodologie de modélisation
- [ ] Approche adoptée : classification binaire
- [ ] Algorithme retenu et pourquoi
- [ ] Stratégie de validation : train/test split, validation croisée, stratification
- [ ] Gestion du déséquilibre des classes : technique utilisée
- [ ] Optimisation : grille de recherche, hyperparamètres retenus

### Slide 7 — Performance du modèle
- [ ] Métriques clés : recall, precision, f1-score (sur la classe "démission")
- [ ] Matrice de confusion visuelle
- [ ] Courbe Precision-Recall
- [ ] Comparaison avec le modèle baseline (Dummy)
- [ ] Interprétation en langage métier : "Le modèle détecte X% des démissionnaires"

### Slides 8-9 — Causes d'attrition (Feature Importance Globale)
- [ ] Classement des facteurs les plus influents (SHAP beeswarm ou barplot)
- [ ] Pour chaque facteur top : direction de l'effet et explication métier
- [ ] Comparaison des méthodes de feature importance (convergences)
- [ ] **Traduire en langage RH** : pas de jargon technique
  - Ex : "La satisfaction vis-à-vis de l'environnement de travail est le 1er facteur de démission"
  - Ex : "Les heures supplémentaires multiplient par X le risque de départ"

### Slide 10 — Exemples individuels (Feature Importance Locale)
- [ ] 2-3 exemples de waterfall plots
- [ ] Pour chaque exemple, raconter une "histoire" :
  - "Cet employé du département Consulting, avec 2 ans d'ancienneté et une satisfaction faible, a quitté l'entreprise. Le modèle explique ce départ par..."
- [ ] Montrer que le modèle est interprétable et fiable

### Slide 11 — Recommandations pour les RH
- [ ] Traduire les causes identifiées en **leviers actionnables** :
  - Ex : "Réduire les heures supplémentaires dans le département X"
  - Ex : "Mettre en place un plan de promotion pour les employés avec plus de X ans sans promotion"
  - Ex : "Améliorer l'environnement de travail (score moyen actuel : X/4)"
- [ ] Prioriser les recommandations par impact potentiel

### Slide 12 — Limites et perspectives
- [ ] Limites du modèle (performance, données manquantes, biais potentiels)
- [ ] Pistes d'amélioration (plus de données, features supplémentaires, suivi longitudinal)
- [ ] Prochaines étapes envisageables

## Points de vigilance
- **Audience non-technique** : les RH ne connaissent pas SHAP, recall, precision. Tout doit être traduit.
- **Sélectionner, pas tout montrer** : choisir les insights les plus impactants. En soutenance, le temps est limité.
- **Storytelling** : construire un fil narratif : "Voici le problème → Voici ce que les données nous disent → Voici ce que le modèle a trouvé → Voici ce que vous pouvez faire"
- **Graphiques lisibles** : titres, légendes, axes nommés, couleurs cohérentes

## Ressources
- Cours "Communiquez et formalisez vos idées par le storytelling" (OpenClassrooms)
- Cours "Améliorez l'impact de vos présentations" (OpenClassrooms)
