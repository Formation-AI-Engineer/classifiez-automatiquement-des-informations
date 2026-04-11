# Questions / réponses — soutenance HR Analytics TechNova Partners

Document de préparation à la soutenance. Réponses formulées comme à l'oral,
en restant concis (1 à 2 minutes par réponse).

---

## I. Compréhension du projet

### 1. Quelle est la problématique métier que vous cherchez à résoudre ?

TechNova Partners, ESN spécialisée en transformation digitale, fait face à
**un taux de départ anormalement élevé : 16,1 % de ses 1 470 employés ont
quitté l'entreprise**, contre une moyenne sectorielle autour de 12 %. Dans
une ESN, chaque départ coûte cher — entre 6 et 12 mois de salaire en
recrutement, onboarding et perte de productivité.

La problématique est donc double :

1. **Comprendre** : quels sont les facteurs qui poussent les employés à
   partir ? (analyse descriptive et explicative)
2. **Anticiper** : peut-on construire un outil prédictif capable d'identifier
   les employés à risque **avant qu'ils ne démissionnent**, pour permettre
   au RH d'agir en amont ? (analyse prédictive)

L'objectif final est de **passer d'une démarche réactive à une démarche
préventive** et de fournir au département RH des recommandations
actionnables, priorisées par impact.

---

### 2. Pourquoi avoir choisi une méthode de classification supervisée ?

Trois raisons.

**Première raison — la nature de la cible.** La variable à prédire est
binaire : l'employé a-t-il quitté l'entreprise (Oui / Non) ? C'est par
définition un problème de **classification**, pas de régression.

**Deuxième raison — la disponibilité du label.** Le sondage interne fournit
explicitement la variable cible `a_quitte_l_entreprise` pour les 1 470
employés. On dispose donc d'exemples étiquetés, ce qui permet d'utiliser une
approche **supervisée** plutôt que non supervisée (clustering, détection
d'anomalies).

**Troisième raison — l'enjeu d'interprétabilité.** Le département RH a
besoin de **comprendre** les décisions du modèle, pas seulement d'obtenir
une prédiction. Les modèles supervisés (notamment les modèles à base
d'arbres comme CatBoost) offrent des outils d'interprétation matures
— feature importance, SHAP — ce qui n'est pas le cas de toutes les
approches non supervisées.

---

### 3. Quels types de données avez-vous utilisées et pourquoi ?

J'ai croisé **trois sources de données** complémentaires fournies par
TechNova :

| Source | Contenu | Variables typiques |
|---|---|---|
| **SIRH** (12 colonnes) | Données administratives | âge, genre, revenu mensuel, ancienneté, poste, département |
| **Évaluations** (10 colonnes) | Performance et conditions de travail | satisfaction (4 axes), notes d'évaluation, heures supplémentaires, augmentation |
| **Sondage bien-être** (12 colonnes) | Engagement et variable cible | participation au PEE, formations, distance domicile-travail, **a_quitte_l_entreprise** |

**Pourquoi ces trois sources ?** Parce qu'un départ ne s'explique jamais par
un seul angle. Les données administratives donnent le contexte structurel
(qui est l'employé), les évaluations apportent la dimension performance et
satisfaction, et le sondage capture l'engagement subjectif. **Croiser les
trois était indispensable** pour obtenir une vision à 360°.

Concrètement, mélange de variables **numériques** (âge, revenu, ancienneté…)
et **catégorielles** (poste, département, fréquence de déplacement…), ce qui
a orienté le choix de l'algorithme final — CatBoost gère nativement les
catégorielles.

---

## II. Analyse exploratoire et préparation des données

### 4. Quelles sont les principales caractéristiques du jeu de données ?

Quatre points à retenir.

1. **Volume modeste** : 1 470 lignes, 34 variables après jointure. C'est
   suffisant pour modéliser, mais ça impose de la prudence sur le
   sur-apprentissage.
2. **Qualité élevée** : aucune valeur manquante, aucun doublon, jointure
   parfaite sur l'identifiant employé. C'est rare et appréciable.
3. **Variable cible déséquilibrée** : 83,9 % de "Non" contre 16,1 % de
   "Oui". Ratio d'environ 5 pour 1 — un déséquilibre modéré qu'il faudra
   traiter en modélisation.
4. **Diversité des variables** : numériques, ordinales, nominales, binaires.
   Mélange typique des données RH, ce qui demande une stratégie d'encodage
   différenciée.

À cela s'ajoutent **3 colonnes constantes** (heures travaillées identiques
pour tous, etc.) que j'ai supprimées car elles n'apportaient aucune
information.

---

### 5. Comment avez-vous géré les valeurs manquantes ou aberrantes ?

**Valeurs manquantes** : aucune dans le jeu de données. Aucune imputation
n'a donc été nécessaire — point que j'ai vérifié explicitement avec
`df.isnull().sum()` sur les trois fichiers et après la jointure.

**Valeurs aberrantes** : j'ai utilisé la méthode **IQR** (intervalle
interquartile) pour identifier les outliers sur les variables numériques.
**9 variables** présentaient des outliers, principalement sur les revenus,
l'ancienneté et le nombre d'expériences précédentes.

**Décision : conservation des outliers.** Pourquoi ? Parce qu'après analyse
métier, ce sont des valeurs **cohérentes et représentatives** :
- les hauts salaires correspondent à des managers et directeurs réels,
- les longues anciennetés correspondent à des employés historiques
  (parfois 30+ ans),
- les nombreuses expériences précédentes reflètent des profils
  multi-employeurs courants dans l'IT.

Les supprimer aurait biaisé le modèle en éliminant des profils légitimes.
J'ai donc préféré utiliser un `RobustScaler` (basé sur la médiane et l'IQR)
plutôt qu'un `StandardScaler`, pour rendre la normalisation **robuste à ces
valeurs extrêmes** tout en les conservant.

---

### 6. Avez-vous rencontré un déséquilibre des classes ? Comment l'avez-vous traité ?

**Oui, déséquilibre confirmé** : 83,9 % "Non" / 16,1 % "Oui", soit un ratio
de 5,19. C'est un déséquilibre modéré mais qui suffit à fausser un modèle
naïf — le DummyClassifier obtient 84 % d'accuracy en prédisant
**toujours "Non"**, alors qu'il a un recall de 0 sur la classe minoritaire,
ce qui est inutilisable.

**Stratégie en plusieurs niveaux.**

1. **Choix de la métrique adaptée** : abandon de l'accuracy au profit du
   **recall** sur la classe minoritaire et du **F1-score**, qui ne se
   laissent pas berner par le déséquilibre.

2. **Pondération des classes** au niveau de l'algorithme : `class_weight='balanced'`
   pour la régression logistique et RandomForest, `scale_pos_weight` pour
   XGBoost, `auto_class_weights='Balanced'` pour CatBoost. C'est l'approche
   qui a finalement donné les meilleurs résultats.

3. **Resampling testé** : SMOTE (oversampling synthétique de la classe
   minoritaire), undersampling de la classe majoritaire, et SMOTETomek
   (combinaison). Résultat : pas d'amélioration significative par rapport
   à la pondération de classes — j'ai donc gardé l'approche la plus simple
   et la plus stable.

4. **Split stratifié** : à toutes les étapes (train/test, cross-validation),
   j'ai utilisé une stratification sur la variable cible pour garantir que
   les proportions 84/16 soient préservées dans chaque sous-ensemble.

---

## III. Modélisation

### 7. Quels modèles de classification avez-vous testés et pourquoi ?

J'ai suivi une logique de **complexité croissante**, du plus simple au plus
sophistiqué, pour pouvoir comparer chaque modèle à un point de référence.

| Modèle | Pourquoi ce choix |
|---|---|
| **DummyClassifier** | Baseline obligatoire — référence "bête" pour mesurer la valeur ajoutée des modèles réels |
| **LogisticRegression** | Modèle linéaire interprétable, bon point de comparaison, rapide à entraîner |
| **RandomForest** | Modèle non-linéaire ensembliste, robuste, gère bien la mixité numérique/catégorielle |
| **XGBoost** | Boosting de référence, excellentes performances sur données tabulaires |
| **CatBoost** | Boosting optimisé pour les variables catégorielles, gestion native du déséquilibre |

L'idée derrière cette progression : on **valide à chaque étape** qu'on apporte
quelque chose. Si CatBoost faisait à peine mieux qu'une régression
logistique, on garderait la régression — plus simple, plus interprétable.
Ici, le gain est suffisant pour justifier la complexité supplémentaire.

**Modèle retenu : CatBoost avec `auto_class_weights='Balanced'`** — meilleur
F1 et meilleure stabilité en cross-validation.

---

### 8. Quels critères pour évaluer la performance ?

**Choix prioritaire : le recall sur la classe "départ".** Pourquoi ? Parce
que dans le contexte métier, **manquer un départ coûte beaucoup plus cher
qu'une fausse alerte**. Une fausse alerte = un entretien préventif, coût
faible. Un départ manqué = un recrutement à refaire, coût élevé. La logique
est asymétrique.

**Métriques utilisées :**

| Métrique | Rôle |
|---|---|
| **Recall (Oui)** | *Métrique prioritaire.* Capacité à détecter les vrais départs |
| **Précision (Oui)** | Fiabilité des alertes émises |
| **F1-score (Oui)** | Compromis recall/précision — score d'arbitrage |
| **AUC-PR** | Performance globale du modèle sur la classe minoritaire |
| **Matrice de confusion** | Lecture concrète : nombre de TP / FP / FN / TN |

**J'ai volontairement écarté l'accuracy** comme métrique d'arbitrage car
elle est trompeuse en cas de déséquilibre (rappel : le DummyClassifier
atteint 84 % d'accuracy en ne prédisant rien d'utile).

J'ai aussi utilisé **5-fold cross-validation stratifiée** pour valider la
stabilité des résultats : sans ça, on risque de prendre une chance
favorable pour une vraie performance.

---

### 9. Comment avez-vous optimisé les performances ?

Trois leviers actionnés.

**1. Feature engineering** — création de 4 variables dérivées qui apportent
de l'information non présente brute :

- `ratio_anciennete_experience` : part de carrière passée chez TechNova
- `satisfaction_moyenne` : agrégation des 4 scores de satisfaction
- `ecart_evaluation` : progression entre deux évaluations consécutives
- `anciennete_sans_promotion` : temps écoulé depuis la dernière promotion

J'ai aussi **supprimé 4 variables** trop corrélées entre elles (r > 0,75),
pour éviter la redondance et la multicolinéarité.

**2. Hyperparamètres** — optimisation via `RandomizedSearchCV` sur CatBoost :
**100 combinaisons**, **5 folds stratifiés**, score d'optimisation = F1.
Hyperparamètres explorés : `iterations`, `learning_rate`, `depth`,
`l2_leaf_reg`, `border_count`, `bagging_temperature`.

**Résultat intéressant** : le tuning a augmenté le recall (0,55 → 0,68)
mais a dégradé la précision (0,58 → 0,41), donc le F1 final était plus
bas (0,57 → 0,51). **J'ai donc gardé la version non tunée** : c'est un cas
typique où plus complexe ≠ meilleur.

**3. Optimisation du seuil de décision** — par défaut, un classifieur
prédit "Oui" si la probabilité est > 0,50. J'ai testé des seuils alternatifs
pour voir si on pouvait améliorer le compromis. **Le seuil optimal trouvé
est 0,5066** — quasi identique au défaut. Aucun gain à attendre de ce côté.

---

## IV. Résultats et interprétation

### 10. Quels sont les facteurs clés qui influencent la classification ?

J'ai croisé **trois méthodes complémentaires** pour identifier les facteurs
influents : l'importance native de CatBoost, la permutation importance, et
SHAP. **Les six premiers facteurs sont stables dans les trois classements**,
ce qui est un fort signal de robustesse.

**Top 6 dans l'ordre d'influence :**

1. **Heures supplémentaires** — facteur dominant. Faire des heures sup
   multiplie le risque de départ par 3 (30,5 % vs 10,4 %).
2. **Participation au PEE** — marqueur fort d'engagement / désengagement.
3. **Revenu mensuel** — population à risque sous 3 000 €.
4. **Ancienneté sans promotion** — sentiment de stagnation.
5. **Satisfaction moyenne** — seuil critique identifié à 2,5 / 4.
6. **Âge** — bascule autour de 33-35 ans.

Et grâce à l'analyse SHAP, on connaît aussi la **direction** de l'effet,
pas seulement l'importance. Par exemple : faire des heures sup pousse
fortement vers le départ (+0,45 sur le score de probabilité), tandis que
ne pas en faire protège fortement (−0,30).

---

### 11. Comment interprétez-vous la matrice de confusion obtenue ?

Sur les **294 employés du jeu de test** (20 % de 1 470), la matrice donne :

|                | Prédit Non | Prédit Oui |
|---|---|---|
| **Réel Non**   | **228** (VN) | 19 (FP)      |
| **Réel Oui**   | 21 (FN)      | **26** (VP)  |

Sur les 47 départs réels, **26 sont correctement détectés** (recall 55 %).
Sur les 45 alertes émises, **26 sont de vrais départs** (précision 58 %).

**Lecture métier en quatre temps :**

- **228 vrais négatifs** : la grande majorité des employés stables sont
  bien identifiés comme tels. Pas de fausse panique.
- **26 vrais positifs** : départs détectés correctement — c'est exactement
  la valeur ajoutée du modèle. Pour ces 26 personnes, le RH peut intervenir
  en amont.
- **19 faux positifs** : fausses alertes. **Coût faible** : un entretien
  préventif est utile dans tous les cas, même pour quelqu'un qui n'avait
  pas l'intention de partir.
- **21 faux négatifs** : départs manqués. C'est la limite réelle du modèle.
  Mais en analysant ces cas individuellement avec SHAP, on voit que ces
  employés ont des **facteurs protecteurs forts** (PEE, bonne satisfaction,
  bon revenu) — leur départ est probablement lié à des facteurs **non
  mesurés** dans nos données : opportunité externe, conflit avec un manager,
  événement personnel.

**Comparaison à la baseline** : le DummyClassifier détectait 0 départ. Le
modèle apporte donc une vraie capacité de détection là où il n'y en avait
aucune.

---

### 12. Avez-vous identifié des limites ou biais possibles ?

Oui, je suis transparent sur cinq limites importantes.

**1. Recall plafonné à 55 %** : 45 % des départs ne sont toujours pas
détectés. Le modèle reste un outil d'aide à la décision, pas un oracle.

**2. Facteurs non mesurés** : qualité du manager direct, opportunités
externes, événements personnels (deuil, déménagement…), tensions d'équipe.
Ce sont les angles morts du jeu de données.

**3. Données statiques** : un seul instantané dans le temps. Pas de suivi
longitudinal pour détecter les **dynamiques** (un employé dont la
satisfaction baisse mois après mois est un signal fort qu'on ne capte pas
ici).

**4. Volume modeste** : 1 470 lignes, c'est peu pour un problème
multidimensionnel. Le risque d'overfitting est réel — c'est d'ailleurs
pour ça que j'ai privilégié la régularisation et la cross-validation.

**5. Biais potentiels** : les variables d'âge et de genre sont présentes
dans le modèle. Elles ne sont pas dominantes, mais pour un déploiement en
production, **il faudrait les exclure** ou auditer leur effet pour respecter
les contraintes éthiques et réglementaires (non-discrimination). Une
recommandation explicite à formuler à la DPO.

---

## V. Présentation technique et méthodologique

### 13. Pouvez-vous expliquer le rôle du fichier `pyproject.toml` ?

`pyproject.toml` est le **fichier de configuration standard** d'un projet
Python moderne (PEP 518 / PEP 621). Il remplace les anciens
`setup.py`, `requirements.txt` et `setup.cfg` en centralisant tout dans un
seul fichier.

**Dans mon projet, il joue trois rôles :**

1. **Métadonnées** : nom, version, description, version de Python requise
   (≥ 3.10).
2. **Déclaration des dépendances** : la liste exacte des bibliothèques
   nécessaires avec leurs versions minimales (pandas ≥ 2.0, scikit-learn
   ≥ 1.4, catboost ≥ 1.2, shap ≥ 0.49…).
3. **Reproductibilité** : combiné à `uv.lock` (ou `requirements.lock`), il
   permet à n'importe qui de **recréer exactement le même environnement**
   en une commande (`uv sync`). C'est essentiel pour qu'un évaluateur ou un
   collègue puisse rejouer le notebook.

J'utilise l'outil **`uv`** pour gérer ce fichier — c'est un gestionnaire de
paquets Python moderne, beaucoup plus rapide que pip, qui gère le venv et
la résolution des dépendances en une commande.

---

### 14. Quels outils et bibliothèques Python avez-vous utilisés ?

| Catégorie | Bibliothèque | Usage |
|---|---|---|
| **Manipulation de données** | `pandas`, `numpy` | Chargement, jointure, transformation |
| **Visualisation** | `matplotlib`, `seaborn` | Graphiques EDA et résultats |
| **Modélisation classique** | `scikit-learn` | Pipeline, split, métriques, LogReg, RF, scaler |
| **Boosting** | `xgboost`, `catboost` | Modèles non-linéaires performants |
| **Gestion du déséquilibre** | `imbalanced-learn` | SMOTE, undersampling, SMOTETomek |
| **Interprétabilité** | `shap` | Explications globales (beeswarm) et locales (waterfall) |
| **Notebook** | `jupyter`, `ipykernel`, `ipywidgets` | Environnement interactif |
| **Présentation** | `python-pptx` | Génération automatique du PowerPoint |
| **Suivi (optionnel)** | `mlflow` | Tracking d'expériences (en dépendance dev) |
| **Gestion d'environnement** | `uv` | Installation reproductible des dépendances |

**Pourquoi ce stack ?** C'est l'écosystème standard de la data science
Python aujourd'hui. Il combine maturité, performance et large adoption
— donc une grande quantité de documentation et de retours d'expérience.

---

### 15. Comment avez-vous structuré votre code et vos notebooks pour garantir la reproductibilité ?

Cinq pratiques mises en place.

**1. Structure projet claire** :

```
Projet 4/
├── data/                  # CSV bruts (non modifiés)
├── notebook/              # Notebook principal
├── docs/                  # Documentation par étape
├── outputs/charts/        # Graphiques générés
├── src/                   # Modules réutilisables
├── pyproject.toml         # Dépendances
├── uv.lock                # Versions verrouillées
└── README.md              # Mode d'emploi
```

**2. Notebook organisé en 6 étapes claires**, alignées avec la fiche tâches
du projet : EDA → préparation → premier modèle → amélioration →
optimisation/interprétation → formalisation. Chaque section a un titre,
des cellules de code et des cellules markdown d'observations.

**3. Versions verrouillées** : le couple `pyproject.toml` + `uv.lock`
garantit que `uv sync` recrée à l'identique l'environnement. Pas de
"chez moi ça marche".

**4. Reproductibilité du hasard** : `random_state=42` partout (split,
modèles, cross-validation, SMOTE…) pour que les résultats soient
identiques d'une exécution à l'autre.

**5. Documentation par étape** : un fichier `.md` par étape dans `docs/`
qui décrit le contexte, les choix méthodologiques et les observations.
C'est ce qui permet à un évaluateur de comprendre **pourquoi** j'ai fait
tel choix, pas seulement **comment**.

À cela s'ajoute le script `generate_slides.py` qui régénère la présentation
PowerPoint à partir des données — la présentation elle-même est donc
**reproductible** et pas un artefact figé.

---

## VI. Questions réflexives

### 16. Que feriez-vous différemment avec plus de temps ?

Cinq pistes prioritaires.

**1. Enrichir les données.** Le plus gros levier d'amélioration n'est pas
algorithmique mais **informationnel**. J'intégrerais :
- des indicateurs sur la qualité du management direct (sondages 360°),
- les résultats commerciaux et la charge facturable des consultants,
- l'historique d'évaluations sur plusieurs années (et pas juste deux
  points), pour capter les **dynamiques temporelles**.

**2. Mettre en place un suivi longitudinal.** Aujourd'hui les données sont
statiques. Avec un historique mensuel, on pourrait modéliser non pas "Va-t-il
partir ?" mais "Quand va-t-il partir ?" (analyse de survie) — beaucoup plus
puissant pour le RH.

**3. Tester d'autres algorithmes.** En particulier LightGBM (souvent
compétitif avec CatBoost et plus rapide) et un **réseau de neurones tabulaire**
(TabNet, FT-Transformer) pour voir si on peut grappiller du recall.

**4. Affiner l'ingénierie de features**. Par exemple créer des features
d'interaction explicites (heures sup × revenu, satisfaction × ancienneté)
plutôt que de compter sur le modèle pour les détecter implicitement.

**5. Auditer les biais en profondeur.** Tester explicitement la *fairness*
du modèle sur les sous-populations (genre, âge, département) pour vérifier
qu'on ne reproduit pas des inégalités existantes.

---

### 17. Comment votre modèle peut-il être déployé en production ?

Architecture cible : **scoring mensuel des employés**, intégré dans un
tableau de bord RH.

**Étapes concrètes :**

1. **Sérialisation du modèle** : sauvegarde via `joblib` ou le format
   natif CatBoost (`.cbm`).
2. **Pipeline de prédiction** : encapsuler tout le pré-traitement
   (encodage, feature engineering, scaling) dans un `sklearn.Pipeline`
   pour garantir la cohérence entre l'entraînement et l'inférence — éviter
   le *training-serving skew*.
3. **API de scoring** : exposer le modèle via une API REST légère
   (FastAPI), qui prend en entrée les données d'un employé et renvoie une
   probabilité de départ + les top facteurs SHAP individuels.
4. **Tableau de bord RH** : interface de visualisation (Streamlit, Power
   BI ou un dashboard interne) qui liste les employés à risque, leur score
   et les leviers d'action recommandés pour chacun.
5. **Monitoring de la dérive** : surveiller dans le temps que la
   distribution des features et les performances du modèle ne dérivent pas.
   Si oui, alerte et ré-entraînement.
6. **Ré-entraînement périodique** : tous les 6 mois minimum, ou après tout
   changement structurel (réorganisation, nouvelle politique RH).
7. **Cadrage RGPD** : information des employés, finalité, durée de
   conservation, droit d'opposition. Validation par la DPO obligatoire
   avant tout déploiement.

**Point essentiel** : le modèle doit rester un **outil d'aide à la
décision**, pas un automate. La décision finale (entretien préventif,
revalorisation salariale, etc.) reste humaine. Une décision RH automatisée
sur la base d'un score n'est ni éthique ni légalement défendable.

---

### 18. Quelles compétences clés avez-vous développées ?

**Compétences techniques :**

- **Préparation et nettoyage** de données réelles multi-sources, avec
  jointures et cohérence à garantir.
- **Feature engineering** orienté métier : créer des variables qui ont du
  sens pour les RH, pas juste qui améliorent le score.
- **Modélisation supervisée** sur classes déséquilibrées : choix de
  métriques adaptées, pondération, resampling, optimisation de seuil.
- **Maîtrise de plusieurs algorithmes** (régression logistique, RandomForest,
  XGBoost, CatBoost) et capacité à les **comparer rigoureusement** plutôt
  qu'à en choisir un par habitude.
- **Optimisation d'hyperparamètres** via `RandomizedSearchCV` et
  cross-validation stratifiée.
- **Interprétabilité** : feature importance, permutation importance, SHAP
  global et local (beeswarm, waterfall).

**Compétences méthodologiques :**

- **Démarche structurée** en étapes claires (EDA → préparation → modèle →
  amélioration → interprétation).
- **Reproductibilité** : gestion d'environnement avec `uv`/`pyproject.toml`,
  random states, documentation des choix.
- **Rigueur scientifique** : ne pas se précipiter sur le modèle le plus
  complexe, valider à chaque étape qu'on apporte de la valeur, accepter de
  garder une version non tunée si elle est meilleure.

**Compétences métier et communication :**

- **Traduction de résultats techniques en recommandations actionnables**
  pour un public non technique.
- **Hiérarchisation par impact** plutôt qu'exhaustivité.
- **Honnêteté intellectuelle** : exposer clairement les limites et les
  biais possibles, ne pas survendre le modèle.
- **Construction d'un récit** : passer du diagnostic à l'action, en
  conservant un fil narratif compréhensible par un département RH.

C'est cette combinaison **technique + méthode + communication** qui fait
la différence entre un projet de data science purement académique et un
projet réellement utile en entreprise.
