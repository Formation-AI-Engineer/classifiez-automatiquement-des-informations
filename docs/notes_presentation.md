# Notes de speaker — Présentation HR Analytics TechNova Partners

Version concise, à garder sous les yeux pendant la présentation.

---

## Slide 1 — Page de titre

Bonjour à tous. Lamine Camara, consultant Data Scientist.
J'ai mené un projet HR Analytics pour TechNova Partners. L'idée : comprendre pourquoi certains employés partent, et voir si on peut anticiper ces départs avec un modèle prédictif.
Je vais vous montrer la démarche, ce que les données révèlent, et surtout les recommandations concrètes qu'on peut en tirer.

**Transition →** Pour comprendre les départs, on commence par regarder ce que les données racontent.

---

## Slide 2 — Les données

J'ai croisé **3 sources** : le SIRH (âge, salaire, poste…), les évaluations de performance, et un sondage bien-être qui contient la variable cible — est-ce que l'employé a quitté l'entreprise ou non.
Ça donne **1 470 employés**. Et le premier constat : **16,1 % ont quitté l'entreprise**, soit 1 sur 6. C'est ce qu'on appelle un déséquilibre de classes — j'y reviendrai.
Point important : aucune valeur manquante, aucun doublon. Les données sont propres.

*Si question « 16 %, c'est beaucoup ? »* → Oui, la moyenne ESN est plutôt autour de 12 %.

**Transition →** Ces fichiers, je ne les utilise pas tels quels. Avant de modéliser, il faut les préparer.

---

## Slide 3 — Préparation des données

Trois étapes.
**Nettoyage** : j'ai harmonisé les clés entre les fichiers, corrigé les formats, et supprimé 3 colonnes constantes qui n'apportaient rien.
**Feature engineering** : j'ai créé de nouvelles variables — par exemple le ratio ancienneté/expérience, ou la satisfaction moyenne. Et j'ai supprimé 4 variables trop corrélées entre elles pour éviter la redondance.
**Encodage et split** : les variables textuelles passent en nombres, puis 80 % pour l'entraînement, 20 % pour le test. C'est ce qui permet d'évaluer honnêtement.

**Transition →** Données prêtes. Dès l'analyse exploratoire, deux signaux très forts ressortent.

---

## Slide 4 — Analyse exploratoire (1/2)

Deux constats.
**Les heures sup, c'est le facteur n°1.** Ceux qui en font : **30,5 % de départ**. Ceux qui n'en font pas : 10,4 %. Ça **multiplie le risque par 3**. *(pause)*
**Les partants gagnent 30 % de moins** : 4 787 € contre 6 833 €. Et quand on cumule bas salaire et heures sup, c'est là que ça devient vraiment critique.

**Transition →** Heures sup et bas salaire, c'est la moitié de l'histoire. Voyons le reste.

---

## Slide 5 — Analyse exploratoire (2/2)

**L'âge** : les partants ont 33,6 ans en moyenne contre 37,6 — quatre ans d'écart. Ancienneté médiane : 3 ans contre 6. Ce sont les jeunes recrues qui partent le plus.
**Les célibataires** partent deux fois plus que les mariés. Les déplacements fréquents aggravent le phénomène. Et les départements les plus touchés sont le Commercial et les RH.
En bas de la slide, le portrait-robot : jeune, célibataire, peu d'ancienneté, bas salaire, heures sup, pas de PEE.

**Transition →** Ce profil, je l'ai obtenu juste par observation. La question : un algorithme peut-il prédire ces départs ?

---

## Slide 6 — Méthodologie de modélisation

C'est une **classification binaire** : oui ou non, l'employé va-t-il partir ? Le défi : seulement 16 % de "Oui".
Ma métrique prioritaire, c'est le **recall** — la capacité à attraper les vrais départs. Pourquoi ? Parce que rater un départ coûte bien plus cher qu'une fausse alerte.
J'ai comparé **6 modèles**, du plus simple au plus complexe. J'ai aussi testé le SMOTE, la pondération des classes, etc.
Au final, **CatBoost** s'est imposé — meilleur compromis en cross-validation sur 5 folds.

**Transition →** Voilà pour la méthode. Voyons ce que CatBoost détecte concrètement.

---

## Slide 7 — Performance du modèle

**Recall : 55 %** — le modèle détecte un départ sur deux. **Précision : 58 %** — quand il déclenche une alerte, il a raison 6 fois sur 10. **F1 : 0,57.**
Par rapport à la régression logistique qui ratait deux tiers des départs, c'est un vrai gain.
Sur les **294 employés** du test : **26 départs bien détectés**, 21 manqués, 19 fausses alertes. C'est pour ça que le modèle reste un outil d'aide — un humain valide derrière.

*Si question « Pourquoi pas 100 % ? »* → Une partie des départs dépend de choses qu'on n'a pas dans les données : opportunité externe, manager, événement personnel.

**Transition →** Le modèle détecte, mais surtout il explique. Voyons l'interprétation.

---

## Slide 8 — Causes de départ : facteurs influents

J'ai croisé **3 méthodes** d'interprétation : importance native, permutation, SHAP. Les 6 premiers facteurs sont stables dans les trois — c'est un bon signal de robustesse.
**N°1 : Heures sup.** Dominant partout.
**N°2 : PEE.** Ceux qui n'y participent pas partent plus — marqueur de désengagement.
**N°3 : Revenu mensuel**, surtout sous 3 000 €.
**N°4 : Ancienneté sans promotion** — la stagnation pousse au départ.
**N°5 : Satisfaction**, seuil critique à 2,5/4.
**N°6 : Age**, bascule vers 33-35 ans.

**Transition →** On sait quels facteurs comptent. Voyons dans quel sens ils poussent.

---

## Slide 9 — Direction des effets (analyse SHAP)

Ici on va plus loin : on dit **dans quel sens** chaque facteur pousse. C'est l'apport de SHAP.
Le tableau montre pour chaque facteur la situation à risque et la situation protectrice.
Heures sup : +0,45 vers le départ, -0,30 en protection. Le PEE : y participer protège, ne pas y participer expose.

**4 points clés :**
1. Supprimer les heures sup divise le risque par 3.
2. Le PEE agit comme un ancrage.
3. Bas salaire + heures sup + pas de PEE = le pire cocktail.
4. Satisfaction sous 2,5/4 = le risque s'envole.

**Transition →** Ça c'est l'échelle globale. Le modèle peut aussi expliquer un cas individuel.

---

## Slide 10 — Exemples individuels (SHAP local)

Le modèle est **explicable cas par cas**. Quatre exemples.
**Cas 1 — Vrai positif** : heures sup, pas de PEE, peu d'expérience. Départ bien détecté, profil de risque clair.
**Cas 2 — Vrai négatif** : pas d'heures sup, bon revenu, PEE. Tous les facteurs protecteurs sont là.
**Cas 3 — Fausse alerte** : plusieurs facteurs de risque, mais il est resté. Même si c'est une erreur, un entretien préventif aurait quand même été utile.
**Cas 4 — Départ manqué** : les facteurs protecteurs compensaient. Son départ vient probablement d'autre chose — opportunité externe, problème avec le manager…

C'est ce qui en fait un vrai outil de dialogue, pas une boîte noire.

**Transition →** Tout ça n'a de valeur que si ça se traduit en actions.

---

## Slide 11 — Recommandations RH

**5 leviers, par priorité.**
**P1 — Réduire les heures sup.** C'est le levier n°1. Ça divise le risque par 3. Concrètement : suivre la charge et alerter au-delà d'un seuil.
**P2 — Promouvoir le PEE.** Dès l'arrivée. Ça crée un lien financier et psychologique avec l'entreprise.
**P3 — Revaloriser les bas salaires.** Surtout ceux qui cumulent moins de 3 000 € et des heures sup.
**P4 — Accompagner les jeunes recrues.** Les moins de 33 ans : renforcer l'onboarding, le suivi, donner de la visibilité sur l'évolution.
**P5 — Monitorer la satisfaction.** En dessous de 2,5/4 : entretien préventif systématique.

Chaque recommandation vient directement d'un signal observé dans les données.

**Transition →** Ces recommandations sont solides, mais je veux aussi être transparent sur les limites.

---

## Slide 12 — Limites et perspectives

**Limites** : 55 % de recall, c'est un départ sur deux détecté — on peut faire mieux. 19 fausses alertes, donc il faut un humain derrière. Et certains départs dépendent de facteurs qu'on n'a pas : le manager, une opportunité externe, un événement personnel.
**Perspectives** : enrichir les données, mettre en place un suivi dans le temps, et surtout **déployer le modèle en production** — un scoring mensuel intégré dans un tableau de bord RH.

**Mot de la fin** : Ce modèle, c'est un premier outil objectif pour anticiper les départs. Combiné à votre expertise RH, il permet de passer d'une approche réactive à une vraie démarche de prévention.

Merci. Je suis disponible pour vos questions.

---

## Annexes — Réponses aux questions probables

**Combien coûte un départ ?** → Entre 6 et 12 mois de salaire. Sur 47 départs par an, ça fait plusieurs centaines de milliers d'euros.

**Le modèle peut-il discriminer (âge, genre) ?** → L'âge et le genre ne sont pas dominants. On peut les exclure si besoin, pour des raisons éthiques ou réglementaires.

**Et la RGPD ?** → Données anonymisées. Pour la production : cadrer avec la DPO — information, finalité, conservation, droit d'opposition.

**Pourquoi CatBoost ?** → Il gère nativement les variables catégorielles, il est robuste sur les petits jeux de données, et c'est lui qui a obtenu le meilleur F1 en cross-validation.

**Fréquence de ré-entraînement ?** → Tous les 6 mois minimum, ou après un changement structurel. Et monitorer la dérive en continu.
