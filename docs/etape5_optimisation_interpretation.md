# Étape 5 — Optimisez et interprétez le comportement du modèle

## Objectif
Fine-tuner les hyperparamètres du modèle sélectionné, puis utiliser **SHAP** pour comprendre l'impact des features sur les prédictions (global et local).

## Prérequis
- Avoir finalisé l'étape 4 (modèle sélectionné, approche de classification validée)

## Résultats attendus
- Modèle non-linéaire optimisé via recherche d'hyperparamètres
- Feature importance globale (plusieurs méthodes comparées)
- Feature importance locale (exemples individuels via SHAP waterfall)

## Tâches

### 5.1 Fine-tuning des hyperparamètres
- [x] **Définir la grille de recherche** :
  - 5 hyperparamètres CatBoost : `iterations`, `depth`, `learning_rate`, `l2_leaf_reg`, `border_count`
  - 1 600 combinaisons possibles, 100 testées (RandomizedSearchCV)
- [x] **Lancer la recherche (RandomizedSearchCV)** :
  - `RandomizedSearchCV` avec `StratifiedKFold(n_splits=5)`, scoring = `recall`
  - Meilleurs paramètres : `learning_rate=0.01`, `l2_leaf_reg=10`, `iterations=300`, `depth=4`, `border_count=32`
  - Meilleur recall CV : 0.6737 (± 0.0678)
- [x] **Analyser les résultats** :
  - Modèle plus régularisé (profondeur 4, fort L2, learning rate bas)
  - Recall test amélioré : 0.5532 → 0.6809 (+13 pts)
  - Overfitting réduit : écart train/test 0.1241 → 0.0578
- [x] **Évaluer le modèle optimisé** :
  - Accuracy test : 0.8639 → 0.7891 (baisse attendue, compromis recall)
  - Précision "Oui" test : 0.5778 → 0.4051 (plus de faux positifs)
  - F1 "Oui" test : 0.5652 → 0.5079
  - Overfitting réduit de 0.0663 — le modèle généralise mieux

### 5.2 Feature Importance Globale
Comparer **au minimum 2 méthodes** (3 recommandées pour les modèles à base d'arbres) :

- [x] **Méthode 1 — Feature importance native** (CatBoost) :
  - Barplot top 15 — `heure_supplementaires` domine (14.62), suivi de `nombre_participation_pee` (9.93) et `satisfaction_moyenne` (7.88)

- [x] **Méthode 2 — Permutation Importance** (sklearn, scoring=recall) :
  - `heure_supplementaires` en tête (0.1865), `nombre_experiences_precedentes` remonte au 3e rang

- [x] **Méthode 3 — SHAP Beeswarm Plot** (global) :
  - TreeExplainer utilisé — beeswarm montre importance + direction d'impact
  - Heures supplémentaires et faible revenu poussent vers le départ

- [x] **Comparaison des 3 méthodes** :
  - 4 features consensuelles : `heure_supplementaires`, `nombre_participation_pee`, `revenu_mensuel`, `anciennete_sans_promotion`
  - Divergences expliquées par corrélations et biais méthodologiques

### 5.3 Compréhension des SHAP values
- [x] **shap.plots.scatter()** — 6 features analysées :
  - `heure_supplementaires` : effet binaire net (+0.45 si oui, -0.30 si non)
  - `nombre_participation_pee` : 0 participation → risque accru, 1+ → rétention
  - `revenu_mensuel` : relation décroissante continue, interaction avec heures sup.
  - `age` : transition à 33-35 ans, jeunes plus à risque
  - `satisfaction_moyenne` : seuil critique autour de 2.5
  - `anciennete_sans_promotion` : faible ancienneté = profil de départ rapide
- [x] Interprétation documentée pour chaque feature

### 5.4 Feature Importance Locale (SHAP Waterfall)
- [x] **Exemples représentatifs sélectionnés** : 1 vrai positif, 1 vrai négatif, 1 faux positif, 1 faux négatif
- [x] **Waterfall plots tracés et interprétés** :
  - VP : heures sup. (+0.86) facteur dominant, absence PEE (+0.29) renforce
  - VN : absence heures sup. (-0.3), bon revenu (-0.25), PEE (-0.24) protègent
  - FP : cumul de facteurs de risque sans départ réel (résilience non capturée)
  - FN : facteurs protecteurs masquent le risque (départ lié à facteurs non mesurés)

### 5.5 Synthèse de l'interprétation
- [x] **Causes principales de départ** listées : heures sup., PEE, revenu, âge, satisfaction, ancienneté sans promotion
- [x] **Direction, magnitude et interactions** documentées pour chaque facteur (tableau synthétique)
- [x] **5 recommandations RH** formulées : surveiller heures sup., promouvoir PEE, revaloriser bas salaires, accompagner jeunes recrues, monitorer satisfaction
- [x] **Exemples concrets** : 4 waterfall plots (VP, VN, FP, FN) avec traduction métier

## Points de vigilance
- **Ordre des tâches** : fine-tuning AVANT interprétation (interpréter un modèle non optimisé serait prématuré)
- **TreeExplainer vs KernelExplainer** : TreeExplainer est BEAUCOUP plus rapide pour les modèles à base d'arbres. Ne pas utiliser KernelExplainer si un TreeExplainer est disponible.
- **Comprendre les SHAP values** : une SHAP value positive pousse la prédiction vers la classe positive (démission). Ne pas confondre avec la valeur de la feature elle-même.
- **Éviter LIME** : fiabilité inférieure à SHAP (recommandation du sujet)
- **shap.plots.scatter avec color** : indispensable pour comprendre les interactions entre features

## Ressources
- Chapitre "Donnez de la transparence à votre modèle supervisé" (Maîtrisez l'apprentissage supervisé)
- Documentation SHAP : https://shap.readthedocs.io/
