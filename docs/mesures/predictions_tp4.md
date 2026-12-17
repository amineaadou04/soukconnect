# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (`LIFO`) | `empiler` / `depiler` | `O(1)` |
| Préparer les commandes dans l'ordre d'arrivée | File (`deque` / `FIFO`) | `append` / `popleft` | `O(1)` |
| Retrouver un produit par sa référence (SKU) | Table de hachage (`dict`) | Recherche par clé (`SKU`) | `O(1)` (en moyenne) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décalage des éléments restants | `O(n)` |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra **100** unités pour 100 000.

## 1. Résultats des mesures (`python -m mesures.mesure_tp4`)

|            n | linéaire (ms) |    index (ms) |    pop(0) (ms) |   popleft (ms) |
|-------------:|--------------:|--------------:|--------------:|--------------:|
|         1000 |       0.06477 |       0.00017 |       0.10420 |       0.05020 |
|        10000 |       0.56428 |       0.00015 |       6.32450 |       0.48260 |
|       100000 |      14.48371 |       0.00024 |     984.74550 |       4.96370 |

## 2. Interprétation des résultats

### Évolution quand `n` est multiplié par 10
* **Recherche linéaire (`O(n)`)** : le temps augmente de façon linéaire (`0.06477 ms` -> `0.56428 ms` -> `14.48371 ms`), ce qui correspond à un parcours séquentiel proportionnel à `n`.
* **Accès par index (`dict`, `O(1)` en moyenne)** : le temps reste quasi constant et très faible (`0.00017 ms` -> `0.00015 ms` -> `0.00024 ms`), même à `100 000` éléments.
* **Vider une liste avec `pop(0)` (`O(n²)` au total)** : le temps augmente fortement quand `n` est multiplié par 10 (`0.10420 ms` -> `6.32450 ms` -> `984.74550 ms`), confirmant la croissance quadratique.
* **Vider une `deque` avec `popleft()` (`O(n)` au total)** : le temps suit une progression linéaire d'environ ×10 à chaque multiplication de `n` par 10 (`0.05020 ms` -> `0.48260 ms` -> `4.96370 ms`).

### Pourquoi vider une liste avec `pop(0)` est-il si lent ?
* Un seul appel à `liste.pop(0)` décale vers la gauche tous les éléments restants, ce qui paraît rapide sur une petite taille.
* En revanche, vider entièrement une liste de `n` éléments avec `while liste: liste.pop(0)` effectue environ `n + (n - 1) + ... + 1 = n(n + 1)/2` décalages, soit une complexité totale en `O(n²)`.
