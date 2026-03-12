# Contexte Général du Projet 4 - HR Analytics TechNova Partners

## Contexte métier

**Client** : TechNova Partners — ESN (Entreprise de Services du Numérique) spécialisée dans le conseil en transformation digitale et la vente d'applications SaaS.

**Problème** : L'entreprise fait face à un turnover (taux de démission) anormalement élevé. Le département RH souhaite identifier les **causes racines** de ces démissions et dégager des **leviers actionnables** pour y remédier.

**Interlocuteurs** :
- **Augustin Moser** — Responsable SIRH, commanditaire du projet côté RH
- **Amandine Rousset** — Manager Data Scientist, encadrante technique

## Rôle

Consultant Data Scientist mandaté par le département RH. L'objectif est de passer d'intuitions qualitatives (échanges avec les démissionnaires) à une **analyse data-driven objective et exhaustive**.

## Données disponibles

3 fichiers CSV, chacun issu d'un SI différent, totalisant **1 470 employés** :

### 1. `extrait_sirh.csv` — Système d'Information RH
| Colonne | Description | Type |
|---------|-------------|------|
| `id_employee` | Identifiant unique de l'employé | ID |
| `age` | Âge de l'employé | Quantitatif |
| `genre` | Genre (F/M) | Qualitatif binaire |
| `revenu_mensuel` | Revenu mensuel en euros | Quantitatif |
| `statut_marital` | Statut marital (Célibataire, Marié(e), Divorcé(e)) | Qualitatif nominal |
| `departement` | Département (Commercial, Consulting, ...) | Qualitatif nominal |
| `poste` | Intitulé du poste | Qualitatif nominal |
| `nombre_experiences_precedentes` | Nb d'entreprises précédentes | Quantitatif discret |
| `nombre_heures_travailless` | Nb heures contractuelles | Quantitatif |
| `annee_experience_totale` | Années d'expérience totale | Quantitatif |
| `annees_dans_l_entreprise` | Ancienneté dans l'entreprise | Quantitatif |
| `annees_dans_le_poste_actuel` | Ancienneté au poste actuel | Quantitatif |

**Clé de jointure** : `id_employee` (valeurs numériques : 1, 2, 4, 5, ...)

### 2. `extrait_eval.csv` — SI Évaluations de performance
| Colonne | Description | Type |
|---------|-------------|------|
| `satisfaction_employee_environnement` | Satisfaction environnement de travail (1-4) | Qualitatif ordinal |
| `note_evaluation_precedente` | Note évaluation précédente (1-4) | Qualitatif ordinal |
| `niveau_hierarchique_poste` | Niveau hiérarchique (1-5) | Qualitatif ordinal |
| `satisfaction_employee_nature_travail` | Satisfaction nature du travail (1-4) | Qualitatif ordinal |
| `satisfaction_employee_equipe` | Satisfaction avec l'équipe (1-4) | Qualitatif ordinal |
| `satisfaction_employee_equilibre_pro_perso` | Satisfaction équilibre vie pro/perso (1-4) | Qualitatif ordinal |
| `eval_number` | Identifiant de l'évaluation (E_1, E_2, ...) | ID |
| `note_evaluation_actuelle` | Note évaluation actuelle (1-4) | Qualitatif ordinal |
| `heure_supplementaires` | Fait des heures sup (Oui/Non) | Qualitatif binaire |
| `augementation_salaire_precedente` | Pourcentage dernière augmentation | Quantitatif (à nettoyer : format "XX %") |

**Clé de jointure** : `eval_number` (format E_X où X correspond à `id_employee`)

### 3. `extrait_sondage.csv` — Sondage annuel bien-être
| Colonne | Description | Type |
|---------|-------------|------|
| `a_quitte_l_entreprise` | **Variable cible** : Oui / Non | Qualitatif binaire |
| `nombre_participation_pee` | Participations au plan épargne entreprise | Quantitatif discret |
| `nb_formations_suivies` | Nb de formations suivies | Quantitatif discret |
| `nombre_employee_sous_responsabilite` | Nb de personnes managées | Quantitatif discret |
| `code_sondage` | Code sondage (000001, 000002, ...) | ID |
| `distance_domicile_travail` | Distance domicile-travail (km) | Quantitatif |
| `niveau_education` | Niveau d'éducation (1-5) | Qualitatif ordinal |
| `domaine_etude` | Domaine d'étude | Qualitatif nominal |
| `ayant_enfants` | A des enfants (Y/N) | Qualitatif binaire |
| `frequence_deplacement` | Fréquence déplacements pro | Qualitatif ordinal |
| `annees_depuis_la_derniere_promotion` | Années depuis dernière promotion | Quantitatif |
| `annes_sous_responsable_actuel` | Années sous le même manager | Quantitatif |

**Clé de jointure** : `code_sondage` (format 000X où X correspond à `id_employee`)

## Stratégie de jointure entre les 3 fichiers

Les 3 fichiers partagent un identifiant employé sous des formats différents :
- SIRH : `id_employee` → entier (ex: 1, 2, 4, 5)
- Évaluations : `eval_number` → format `E_X` (ex: E_1, E_2, E_4, E_5)
- Sondage : `code_sondage` → format `000X` (ex: 000001, 000002, 000004, 000005)

**Action nécessaire** : Extraire le numéro de l'identifiant de chaque fichier et normaliser pour permettre la jointure. Attention : l'`id_employee` 3 semble absent → vérifier les trous dans les identifiants et choisir le type de jointure adapté (inner vs left).

## Variable cible

`a_quitte_l_entreprise` (dans `extrait_sondage.csv`) :
- **Oui** = l'employé a démissionné
- **Non** = l'employé est encore dans l'entreprise

C'est un **problème de classification binaire**. Le dataset est probablement **déséquilibré** (plus de "Non" que de "Oui"), ce qui nécessitera des techniques spécifiques (stratification, class_weights, SMOTE, etc.).

## Objectifs de l'analyse

1. **Analyse exploratoire** : Identifier les différences clés entre démissionnaires et non-démissionnaires à travers statistiques descriptives et visualisations.

2. **Modélisation prédictive** : Construire un modèle de classification capable de scorer la probabilité de démission de chaque employé.

3. **Interprétation** : Utiliser SHAP pour extraire les causes potentielles de démission (feature importance globale et locale).

4. **Restitution** : Formaliser les résultats dans une présentation PowerPoint à destination d'une audience RH (non technique).

## Livrables attendus

1. **`pyproject.toml`** — Environnement virtuel et dépendances
2. **Notebooks Jupyter / scripts Python** — Code de nettoyage, exploration, modélisation
3. **Présentation PowerPoint** — Synthèse des résultats pour les RH

## Points de vigilance métier

- **Faux négatifs vs faux positifs** : Dans un contexte RH, manquer un employé à risque (faux négatif) est probablement plus coûteux que de faussement identifier un employé stable comme à risque (faux positif). La métrique prioritaire sera donc le **rappel** (recall) plutôt que la précision.
- **Interprétabilité** : Les RH ont besoin de comprendre les causes, pas juste une prédiction. SHAP est obligatoire.
- **Variables ordinales** : Les notes de satisfaction (1-4) sont ordinales, pas catégorielles au sens strict. L'encodage doit respecter l'ordre.
- **Données sensibles** : Les données RH sont sensibles (genre, âge, salaire). L'analyse doit être éthique et les insights formulés avec précaution.

## Points d'attention techniques

- Nettoyage de `augementation_salaire_precedente` : retirer le " %" et convertir en numérique
- Normalisation des clés de jointure entre les 3 fichiers
- Vérifier la colonne `nombre_heures_travailless` (typo probable dans le nom)
- Gestion du déséquilibre des classes dans la variable cible
- Ne pas confondre accuracy et precision lors de l'évaluation
