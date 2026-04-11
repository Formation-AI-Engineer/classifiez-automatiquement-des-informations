# Éléments de langage — Présentation HR Analytics TechNova Partners

Document de support pour commenter chaque slide à l'oral devant le département RH.
Durée cible : ~20 minutes (1 min 30 à 2 min par slide).

---

## Bien gérer les transitions entre slides

Une bonne transition fait deux choses : elle **clôt** ce qu'on vient de dire
et elle **annonce** ce qui suit. L'objectif : que l'auditoire ne perçoive
jamais une rupture, mais un fil narratif continu.

### 4 techniques à alterner

1. **L'entonnoir** — du général au particulier.
   > *« Maintenant qu'on a vu les données dont on disposait, plongeons dans
   > ce qu'elles révèlent… »*

2. **Le relais** — un mot de la slide N introduit la N+1.
   > *« …et c'est précisément ce déséquilibre de 16 % qui va orienter toute
   > notre méthodologie de modélisation. »*

3. **La question en suspens** — laisser une interrogation ouverte.
   > *« On a vu *quels* facteurs comptent. Reste à savoir *dans quel sens*
   > ils jouent. C'est ce que nous dit l'analyse SHAP. »*

4. **Le changement de niveau** — passer du *quoi* au *pourquoi* au *et alors ?*
   > *« Voilà pour le diagnostic. Passons maintenant à l'action. »*

### Phrases de transition prêtes à l'emploi

| Enchaînement | Phrase de transition |
|---|---|
| **1 → 2** *(titre → données)* | « Pour comprendre les départs, on commence par regarder ce que les données nous racontent. Trois sources, 1 470 employés. » |
| **2 → 3** *(données → préparation)* | « Ces trois fichiers, on ne les utilise pas bruts : avant de modéliser, il faut les nettoyer, les enrichir et les structurer. » |
| **3 → 4** *(préparation → EDA 1)* | « Une fois les données prêtes, on les laisse parler. Et dès l'analyse exploratoire, deux signaux très forts émergent. » |
| **4 → 5** *(EDA 1 → EDA 2)* | « Heures sup et bas salaire, c'est la moitié de l'histoire. Voyons les autres facteurs qui complètent le portrait. » |
| **5 → 6** *(EDA 2 → méthodologie)* | « Ce profil-type, on l'a obtenu sans modèle, juste par observation. La question maintenant : un algorithme peut-il faire mieux et *prédire* ces départs avant qu'ils n'arrivent ? » |
| **6 → 7** *(méthodo → performance)* | « Voilà pour la méthode. Passons aux résultats concrets — qu'est-ce que CatBoost détecte sur les 294 employés du jeu de test ? » |
| **7 → 8** *(performance → top facteurs)* | « Le modèle détecte un départ sur deux. Mais ce qui nous intéresse, ce n'est pas seulement *qu'il prédise*, c'est *qu'il explique*. C'est là qu'on entre dans l'interprétation. » |
| **8 → 9** *(facteurs → SHAP direction)* | « On sait *quels* facteurs comptent. Mais un facteur, ça peut pousser dans deux sens. Voyons précisément la direction de chaque effet. » |
| **9 → 10** *(SHAP global → SHAP local)* | « Ces effets, on les a regardés à l'échelle globale, sur l'ensemble des employés. Le modèle peut aussi nous expliquer un cas particulier. Quatre exemples. » |
| **10 → 11** *(exemples → recommandations)* | « Tout ce qu'on vient de voir n'a de valeur que si ça se traduit en actions. Voici les cinq leviers que je vous propose. » |
| **11 → 12** *(recommandations → limites)* | « Ces recommandations sont solides, mais je veux aussi être transparent sur ce que le modèle ne fait pas — et sur les pistes pour aller plus loin. » |

### Règles d'or à respecter à l'oral

1. **Marquer une pause de 1 à 2 secondes** avant de passer à la slide suivante.
   Le silence donne du poids à ce qui vient d'être dit.
2. **Annoncer la slide avant de cliquer**, pas après. L'auditoire suit ta
   voix, pas l'écran.
3. **Faire un mini-résumé toutes les 3 à 4 slides** : *« Donc à ce stade, on
   a vu X, Y, et on va maintenant aborder Z. »* C'est la règle des trois
   temps : on annonce, on développe, on récapitule.
4. **Ne jamais dire** « slide suivante » ou « passons à la slide d'après » :
   c'est plat. Toujours nommer ce qu'on va voir : *« Voyons maintenant les
   recommandations. »*
5. **Utiliser des connecteurs logiques** plutôt que des listes : *« Et c'est
   précisément pour ça que… »*, *« D'où l'importance de… »*, *« Ce qui nous
   amène à… »*.

---

## Slide 1 — Page de titre

**Objectif** : poser le contexte et le rôle.

> « Bonjour à tous. Je suis Lamine Camara, consultant Data Scientist. Je vais
> vous présenter aujourd'hui les résultats du projet HR Analytics que j'ai
> mené pour TechNova Partners. L'objectif était double : comprendre
> *pourquoi* certains de vos employés quittent l'entreprise, et construire un
> modèle capable d'anticiper ces départs pour vous donner un outil de
> prévention. Je vais vous présenter la démarche, les enseignements clés que
> les données révèlent, les performances du modèle et surtout — c'est ce qui
> vous intéresse le plus — des recommandations concrètes et actionnables. »

**Points à retenir** : ton posé, cadrer l'enjeu métier (rétention, coût d'un
départ), annoncer qu'on terminera sur des actions.

**Transition → Slide 2** : « Pour comprendre les départs, on commence par regarder ce que les données nous racontent. Trois sources, 1 470 employés. »

---

## Slide 2 — Les données

**Objectif** : montrer la qualité et la couverture des données mobilisées.

> « J'ai travaillé sur **1 470 employés**, à partir de **trois sources
> de données** que j'ai croisées : les données administratives du SIRH
> (âge, salaire, poste, ancienneté…), les données d'évaluation de performance
> (satisfaction, heures supplémentaires…) et un sondage interne sur le
> bien-être qui contient la variable cible : *l'employé a-t-il quitté
> l'entreprise ?*. »
>
> « Le graphique sur la droite illustre le constat de départ : **16,1 % des
> employés ont quitté l'entreprise**, soit environ 1 sur 6. C'est ce qu'on
> appelle un déséquilibre de classes — important à signaler car il a des
> conséquences sur la modélisation. »
>
> « Côté qualité : aucune valeur manquante, aucun doublon, jointure interne
> propre sur l'identifiant employé — je pars donc d'un socle de données
> fiable. »

**Anticiper la question** : *« 16 %, c'est beaucoup ? »* → C'est au-dessus
des moyennes du secteur ESN (~12 %), ce qui justifie l'alerte.

**Transition → Slide 3** : « Ces trois fichiers, on ne les utilise pas bruts : avant de modéliser, il faut les nettoyer, les enrichir et les structurer. »

---

## Slide 3 — Préparation des données

**Objectif** : montrer la rigueur méthodologique sans entrer dans les détails
techniques.

> « Avant de modéliser, on prépare la donnée en trois temps. »
>
> « **Premièrement, le nettoyage** : harmonisation des clés entre les trois
> fichiers, conversion des formats incohérents, et suppression de trois
> colonnes constantes qui n'apportaient aucune information. »
>
> « **Deuxièmement, le feature engineering** — c'est la création de nouvelles
> variables à partir des existantes. Par exemple, le *ratio
> ancienneté/expérience* qui mesure quelle part de la carrière l'employé a
> passée chez TechNova ; ou la *satisfaction moyenne* qui agrège les
> différents scores en un seul indicateur. J'ai aussi supprimé quatre
> variables trop corrélées entre elles pour éviter la redondance. »
>
> « **Troisièmement, l'encodage** : transformer les variables textuelles en
> nombres pour qu'elles soient utilisables par les algorithmes, puis on sépare
> les données en deux : 80 % pour entraîner le modèle, 20 % pour le tester sur
> des cas qu'il n'a jamais vus. C'est ce qui garantit l'honnêteté de
> l'évaluation. »

**Transition → Slide 4** : « Une fois les données prêtes, on les laisse parler. Et dès l'analyse exploratoire, deux signaux très forts émergent. »

---

## Slide 4 — Analyse exploratoire (1/2)

**Objectif** : faire émerger les premiers signaux forts. Insister sur les
chiffres marquants.

> « Avant même de modéliser, l'analyse exploratoire révèle déjà des choses
> très parlantes. Deux constats majeurs sur cette slide. »
>
> « **Premier constat — les heures supplémentaires sont le facteur n°1.**
> Regardez le graphique en haut à droite : chez les employés qui font des
> heures sup, **le taux de départ monte à 30,5 %** — c'est presque 1 sur 3.
> Chez ceux qui n'en font pas, on tombe à 10,4 %. **Faire des heures sup
> multiplie par 3 le risque de départ.** C'est massif, et c'est le signal le
> plus net qu'on observe dans toutes les analyses qui suivront. »
>
> « **Deuxième constat — les démissionnaires gagnent en moyenne 30 % de moins
> que les employés qui restent.** 4 787 € contre 6 833 € de revenu mensuel
> moyen. Le boxplot en bas à droite montre que la distribution est nettement
> décalée vers le bas pour les partants. Et quand on cumule bas salaire **et**
> heures supplémentaires, on obtient un cocktail particulièrement explosif. »

**Conseil** : marquer une pause après « multiplie par 3 ». C'est *le* chiffre
qui doit rester.

**Transition → Slide 5** : « Heures sup et bas salaire, c'est la moitié de l'histoire. Voyons les autres facteurs qui complètent le portrait. »

---

## Slide 5 — Analyse exploratoire (2/2)

**Objectif** : compléter le portrait du démissionnaire type.

> « Deux autres facteurs significatifs. »
>
> « **L'âge et l'ancienneté** : les démissionnaires ont en moyenne 33,6 ans
> contre 37,6 ans pour ceux qui restent — quatre ans d'écart. Et leur
> ancienneté médiane est de 3 ans contre 6 ans. L'histogramme à droite le
> montre clairement : la barre rouge des partants est concentrée sur les
> tranches d'âge jeunes. Ce sont donc les **jeunes recrues, encore peu
> implantées dans l'entreprise**, qui sont les plus vulnérables. »
>
> « **Le statut marital et les déplacements** : les célibataires partent
> deux fois plus que les mariés — 25,5 % contre 12,5 %. Et les déplacements
> fréquents amplifient le phénomène : 24,9 % de départ contre 8 % seulement
> chez ceux qui ne se déplacent pas. Sur les départements, le Commercial et
> les RH sont les plus touchés. »
>
> « En bandeau bleu en bas, vous avez le **portrait-robot du démissionnaire
> type** : jeune, célibataire, peu d'ancienneté, bas salaire, fait des heures
> sup et ne participe pas au PEE. On va voir tout de suite que le modèle
> confirme ce portrait. »

**Transition → Slide 6** : « Ce profil-type, on l'a obtenu sans modèle, juste par observation. La question maintenant : un algorithme peut-il faire mieux et *prédire* ces départs avant qu'ils n'arrivent ? »

---

## Slide 6 — Méthodologie de modélisation

**Objectif** : rassurer sur la rigueur sans noyer l'auditoire de jargon.

> « Trois mots sur la méthode. »
>
> « **L'approche** : c'est ce qu'on appelle une *classification binaire* —
> on cherche à prédire une réponse oui/non : l'employé va-t-il partir ? Le
> défi, c'est ce déséquilibre dont je parlais : seulement 16 % de "Oui". Et
> ma métrique prioritaire, c'est le **recall** — c'est-à-dire ma
> capacité à attraper le maximum de vrais départs. Pourquoi ? **Parce que
> manquer un départ coûte plus cher qu'une fausse alerte.** Une fausse alerte,
> c'est un entretien en plus ; un départ manqué, c'est un recrutement à
> refaire. »
>
> « **Les modèles testés** : j'ai comparé six approches, de la plus
> simple — un modèle naïf de référence — aux plus sophistiquées comme XGBoost
> et CatBoost. J'ai aussi testé plusieurs techniques pour gérer le
> déséquilibre : pondération des classes, sur-échantillonnage SMOTE, etc. »
>
> « **La validation** : croisée sur 5 sous-ensembles pour s'assurer que les
> résultats sont stables et pas le fruit du hasard. C'est CatBoost qui s'est
> imposé comme le meilleur compromis performance / stabilité. »

**Transition → Slide 7** : « Voilà pour la méthode. Passons aux résultats concrets — qu'est-ce que CatBoost détecte sur les 294 employés du jeu de test ? »

---

## Slide 7 — Performance du modèle

**Objectif** : présenter les chiffres clés et expliquer la matrice de
confusion en langage simple.

> « Voici les résultats du modèle retenu. »
>
> « Quatre indicateurs en haut. **Le recall est de 55 %** : sur tous les
> départs réels, le modèle en détecte un peu plus d'un sur deux. **La
> précision est de 58 %** : quand le modèle déclenche une alerte, il a raison
> 6 fois sur 10. Le F1, qui combine les deux, est de 0,57. »
>
> « Le tableau à gauche montre que **par rapport à un modèle de référence
> qui ne détecte rien (recall = 0)**, on apporte une vraie capacité de
> détection. La régression logistique faisait mieux en précision mais ratait
> les deux tiers des départs. CatBoost est celui qui trouve le meilleur
> équilibre. »
>
> « La matrice de confusion à droite, c'est la lecture concrète sur les 294
> employés du jeu de test. **26 départs détectés correctement** (les vrais
> positifs), **21 départs manqués** (faux négatifs) et **19 fausses alertes**
> (faux positifs). C'est pour ça qu'il est important de garder le modèle
> comme un outil d'aide à la décision : un humain valide derrière. »

**Anticiper** : *« Pourquoi pas 100 % ? »* → Parce qu'une partie des départs
dépend de facteurs que les données ne capturent pas (opportunités externes,
événements personnels, qualité du manager direct…).

**Transition → Slide 8** : « Le modèle détecte un départ sur deux. Mais ce qui nous intéresse, ce n'est pas seulement *qu'il prédise*, c'est *qu'il explique*. C'est là qu'on entre dans l'interprétation. »

---

## Slide 8 — Causes de départ : facteurs influents

**Objectif** : présenter le top 6 des facteurs et insister sur la convergence
des méthodes.

> « Pour identifier les facteurs les plus influents, j'ai croisé
> **trois méthodes** complémentaires : l'importance native du modèle, la
> permutation importance et la méthode SHAP. C'est important parce que ce
> sont trois angles différents et **les six premiers facteurs sont stables
> dans les trois classements** — c'est un signal de robustesse. »
>
> « Sans surprise, **n°1 : les heures supplémentaires**. C'est le facteur
> dominant dans toutes les analyses. »
>
> « **N°2 : la participation au Plan d'Épargne Entreprise.** C'est moins
> intuitif, mais le modèle nous dit que les employés qui ne participent pas au
> PEE partent significativement plus. On peut y voir un marqueur d'engagement
> ou de désengagement. »
>
> « **N°3 : le revenu mensuel**, surtout en dessous de 3 000 €. **N°4 :
> l'ancienneté sans promotion** — un sentiment de stagnation qui pousse au
> départ. **N°5 : la satisfaction moyenne**, avec un seuil critique
> identifié à 2,5 sur 4. Et **n°6 : l'âge**, avec une bascule autour de 33-35
> ans. »

**Transition → Slide 9** : « On sait *quels* facteurs comptent. Mais un facteur, ça peut pousser dans deux sens. Voyons précisément la direction de chaque effet. »

---

## Slide 9 — Direction des effets (analyse SHAP)

**Objectif** : montrer non seulement *quels* facteurs, mais *dans quel sens*
ils jouent.

> « Cette slide complète la précédente : on ne dit plus seulement "tel
> facteur est important", on dit **dans quel sens il pousse**. C'est l'apport
> de l'analyse SHAP. »
>
> « Lecture du tableau, ligne par ligne : pour chaque facteur, vous voyez à
> gauche la situation à risque qui pousse vers le départ, à droite la
> situation protectrice qui favorise la rétention. »
>
> « Quelques effets marquants : faire des heures sup pousse fortement vers le
> départ (+0,45 sur le score), tandis que ne pas en faire protège fortement
> (−0,30). Participer au PEE protège, ne pas y participer expose. Etc. »
>
> « En bandeau orange en bas, j'ai mis ce que j'appelle la **lecture clé pour
> les RH** — quatre points à retenir : »
>
> 1. *« Supprimer les heures sup divise le risque par 3. »*
> 2. *« Le PEE agit comme un ancrage — les employés investis sont plus
>    fidèles. »*
> 3. *« Le cumul bas salaire + heures sup + pas de PEE est le cocktail le plus
>    explosif. »*
> 4. *« La satisfaction a un seuil critique à 2,5/4 — en dessous, le risque
>    s'envole. »*

**Transition → Slide 10** : « Ces effets, on les a regardés à l'échelle globale, sur l'ensemble des employés. Le modèle peut aussi nous expliquer un cas particulier. Quatre exemples. »

---

## Slide 10 — Exemples individuels (SHAP local)

**Objectif** : rendre le modèle concret en montrant des cas réels.

> « Un atout important du modèle : il est **explicable cas par cas**. Pour
> chaque employé, on peut lui demander pourquoi il prédit un départ ou un
> maintien. Voici quatre exemples qui couvrent les quatre situations
> possibles. »
>
> « **Cas 1 — un vrai positif**, un départ correctement détecté. L'employé
> cumule heures sup, pas de PEE et peu d'expérience. Le modèle a vu juste :
> le profil de risque est clair. »
>
> « **Cas 2 — un vrai négatif**, un maintien correctement prédit. Pas
> d'heures sup, bon revenu, participe au PEE : tous les facteurs protecteurs
> sont là. »
>
> « **Cas 3 — une fausse alerte.** Le modèle pensait que cet employé allait
> partir : il cumule plusieurs facteurs de risque. En réalité il est resté.
> Et là c'est intéressant : même si c'est une "erreur", **le coût est faible
> car un entretien préventif aurait été utile dans tous les cas**. C'est
> exactement le cas où le modèle apporte de la valeur en signalant un employé
> à risque. »
>
> « **Cas 4 — un départ manqué.** Là, l'employé fait des heures sup, mais
> ses facteurs protecteurs (PEE, bonne satisfaction, bon revenu) compensaient.
> Son départ est probablement lié à des facteurs qu'on n'a pas dans les
> données : une opportunité externe, un événement personnel, un conflit avec
> le manager… »

**Message clé** : insister sur le fait que le modèle est **explicable**, ce
qui en fait un véritable outil de dialogue avec les managers et non une
boîte noire.

**Transition → Slide 11** : « Tout ce qu'on vient de voir n'a de valeur que si ça se traduit en actions. Voici les cinq leviers que je vous propose. »

---

## Slide 11 — Recommandations RH

**Objectif** : c'est *la* slide qui justifie tout le reste. Y consacrer le
plus de temps.

> « On arrive à la partie qui vous intéresse le plus : **cinq leviers
> actionnables**, classés par priorité décroissante. »
>
> « **Priorité 1 — Surveiller et réduire les heures supplémentaires.** C'est
> le levier le plus puissant. Il diviserait le risque de départ par 3. Très
> concrètement : mettre en place un suivi de la charge de travail et déclencher
> une alerte au-delà d'un certain seuil mensuel. »
>
> « **Priorité 2 — Promouvoir le PEE.** Encourager la participation dès
> l'onboarding. Le PEE crée à la fois un lien financier et un lien
> psychologique avec l'entreprise. C'est un investissement faible pour un
> impact mesurable sur la rétention. »
>
> « **Priorité 3 — Revaloriser les bas salaires.** En particulier pour les
> employés qui cumulent revenu < 3 000 € **et** heures supplémentaires. C'est
> la population la plus à risque. »
>
> « **Priorité 4 — Accompagner les jeunes recrues**, c'est-à-dire les moins
> de 33 ans. Renforcer l'onboarding, le suivi managérial, et leur donner de
> la visibilité sur leurs perspectives d'évolution. Le sentiment de
> stagnation est un facteur de départ identifié. »
>
> « **Priorité 5 — Monitorer la satisfaction** avec un seuil d'alerte à
> 2,5/4. Lorsqu'un score de satisfaction passe sous ce seuil, déclencher
> systématiquement un entretien préventif. »

**À ajouter à l'oral** : *« Ces recommandations ne sont pas génériques —
chacune est directement issue d'un signal observé dans vos données. »*

**Transition → Slide 12** : « Ces recommandations sont solides, mais je veux aussi être transparent sur ce que le modèle ne fait pas — et sur les pistes pour aller plus loin. »

---

## Slide 12 — Limites et perspectives

**Objectif** : terminer en honnêteté intellectuelle et ouvrir sur la suite.

> « Deux mots pour finir, sur ce que le modèle **ne fait pas** et sur les
> pistes d'amélioration. »
>
> « **Côté limites** : un recall de 55 % signifie qu'on manque encore près
> de la moitié des départs. Et 19 fausses alertes sur 45 — il faut donc un
> filtre humain derrière. Surtout, certains départs dépendent de facteurs
> que les données ne capturent pas : la qualité du manager direct, une
> opportunité externe, un événement personnel… ce sont les angles morts. »
>
> « **Côté perspectives** : enrichir les données — par exemple en intégrant
> des indicateurs sur la qualité du management ou des résultats commerciaux.
> Mettre en place un suivi longitudinal pour détecter les tendances dans le
> temps. Et surtout, **déployer le modèle en production** : un scoring
> mensuel des employés à risque, intégré dans un tableau de bord RH. »
>
> « Le mot de la fin : **ce modèle constitue un premier outil objectif,
> data-driven, pour anticiper les départs. Combiné à votre expertise RH et au
> bon sens managérial, il vous fait passer d'une approche réactive — où l'on
> constate le départ une fois qu'il est annoncé — à une démarche réellement
> préventive.** »
>
> « Merci de votre attention. Je suis à votre disposition pour vos
> questions. »

---

## Annexes — Réponses aux questions probables

**Q : Combien coûte un départ ?**
> Selon les benchmarks ESN, entre 6 et 12 mois de salaire (recrutement,
> onboarding, perte de productivité). Sur 47 départs annuels, l'enjeu est
> donc de plusieurs centaines de milliers d'euros.

**Q : Le modèle peut-il discriminer (âge, genre…) ?**
> C'est une vigilance importante. L'âge et le genre sont dans les variables,
> mais ils ne sont **pas** parmi les facteurs dominants. On peut tout à fait
> ré-entraîner le modèle en les excluant si vous le souhaitez, pour des
> raisons éthiques ou réglementaires.

**Q : Et la RGPD ?**
> Toutes les analyses ont été menées sur des données anonymisées (pas de
> nom, pas d'identifiant nominatif). Pour un déploiement en production, il
> faudra cadrer l'usage avec la DPO : information des employés, finalité,
> durée de conservation, droit d'opposition.

**Q : Pourquoi CatBoost et pas un autre algorithme ?**
> Trois raisons : (1) il gère nativement les variables catégorielles sans
> qu'on ait besoin de tout encoder, (2) il est moins sensible à
> l'overfitting que XGBoost sur ce type de petit jeu de données, et (3) il
> a obtenu le meilleur F1 et la meilleure stabilité en cross-validation.

**Q : À quelle fréquence faudrait-il ré-entraîner le modèle ?**
> Recommandation : tous les 6 mois minimum, ou après chaque changement
> structurel important (réorganisation, nouvelle politique RH…). Et
> monitorer la dérive des prédictions en continu.
