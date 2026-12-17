# Rapport de mesures · TP5

Binôme : __________ · Date : __________ · Machine : processeur ____, mémoire ____ Go, Python 3._

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k) | ~2 à 5 unités |
| Liste triée + bisect | O(log n + k) | ~2 à 5 unités |
| Construction de l'arbre avec des prix déjà triés | O(n^2) | doubler n multiplie le temps par 4 |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0.1377 | 0.0047 | 0.0011 |
| 10 000 | 30 | 1.2584 | 0.0044 | 0.0013 |
| 100 000 | 39 | 14.3789 | 0.0042 | 0.0019 |

Arbre dégénéré (prix insérés dans l'ordre croissant) :
- n = 1 000 : hauteur 1 000, construction en 124.9 ms
- n = 2 000 : hauteur 2 000, construction en 452.3 ms
- n = 4 000 : hauteur 4 000, construction en 1 684.7 ms

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Les mesures concordent avec les prédictions : le filtre linéaire passe de 0.1377 ms à
14.3789 ms quand n passe de 1 000 à 100 000 (rapport d'environ 104x, proche de 100x),
l'arbre aléatoire reste autour de 0.0042-0.0047 ms avec une hauteur de 23 à 39, et bisect
reste entre 0.0011 ms et 0.0019 ms. Pour l'arbre dégénéré, doubler n de 1 000 à 2 000 puis à
4 000 multiplie le temps par ~3.6x puis ~3.7x (proche de 4x pour une croissance quadratique).
2. Les écarts tiennent aux constantes cachées, à la localité mémoire et au cache processeur
(parcours contigu en mémoire plus favorable pour une liste triée que des nœuds alloués en
tas), ainsi qu'au coût des comparaisons `Decimal` et au ramasse-miettes Python.
3. Pour l'écran « produits entre 100 et 300 DH » de SoukConnect, `bisect` sur liste triée
est le plus rapide ici (0.0019 ms à n = 100 000), tandis que `ArbrePrix` est pertinent si
les insertions et suppressions sont fréquentes à condition de garder l'arbre équilibré.