# Métriques de classification — Guide débutant

## La matrice de confusion

Quand un modèle fait des prédictions, il y a 4 cas possibles :

|  | Prédit "Reste" | Prédit "Part" |
|---|---|---|
| **Vraiment reste** | Vrai Négatif (VN) | Faux Positif (FP) |
| **Vraiment part** | Faux Négatif (FN) | Vrai Positif (VP) |

Exemple avec les résultats CatBoost du projet :
- **VN = 228** — employés stables bien identifiés
- **VP = 26** — départs bien détectés
- **FP = 19** — fausses alertes (on dit qu'il part, il reste)
- **FN = 21** — départs ratés (on dit qu'il reste, il part)

---

## Accuracy — "sur l'ensemble, combien j'ai bon ?"

```
Accuracy = (VP + VN) / total = (26 + 228) / 294 = 0.8639
```

86% de bonnes réponses. Mais attention : un modèle qui dit toujours "Reste" aurait 84% d'accuracy (puisque 84% des employés restent). C'est pour ça que cette métrique est trompeuse avec des classes déséquilibrées.

---

## Precision — "quand je dis 'Part', j'ai raison combien de fois ?"

```
Precision = VP / (VP + FP) = 26 / (26 + 19) = 0.5778
```

Sur les 45 alertes émises, 26 sont de vrais départs → 58% des alertes sont correctes.

---

## Recall — "sur tous les vrais départs, combien j'en détecte ?"

```
Recall = VP / (VP + FN) = 26 / (26 + 21) = 0.5532
```

Sur 47 employés qui partent vraiment, le modèle en détecte 26 → 55% des départs sont détectés.

---

## F1-score — "le compromis entre precision et recall"

```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
F1 = 2 × (0.5778 × 0.5532) / (0.5778 + 0.5532) = 0.5652
```

C'est la moyenne harmonique de precision et recall. Elle est élevée uniquement si les deux sont élevées. Si l'une des deux est basse, le F1 chute.

---

## Analogie : le détecteur de fumée

- **Precision** → quand l'alarme sonne, il y a vraiment le feu combien de fois ?
- **Recall** → quand il y a le feu, l'alarme sonne combien de fois ?
- **F1** → l'alarme est-elle fiable globalement ?
- **Accuracy** → sur l'ensemble du temps (feu ou pas feu), l'alarme a raison combien de fois ?

---

## Dans le contexte RH de ce projet

Le **recall** est la métrique la plus importante : mieux vaut que l'alarme sonne pour rien (fausse alerte → simple conversation préventive) que de rater un vrai départ (coût de recrutement, perte de compétences).
