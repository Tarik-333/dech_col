# Niveau 1 — Modèle de Base (Réseau Routier)

## Objectif

Modéliser la ville comme un **graphe pondéré** et calculer :

- les **plus courts chemins** (Dijkstra)
- la **matrice des distances** entre tous les sommets (dépôt + points)

## Entrée / Sortie

- **Entrée**: `niveau1/data/input_niveau1.json`
- **Sortie**: `niveau1/data/output_niveau1.json`

Format d'entrée (résumé) :

- `depot`: un point (id, x, y, nom)
- `points_collecte`: liste de points
- `connexions`: arêtes (depart, arrivee, distance)
  - si `distance = null`, on calcule la distance euclidienne à partir des coordonnées

## Exécution

Depuis `projet_collecte_dechets` :

```powershell
python .\niveau1\main_niveau1.py --input .\niveau1\data\input_niveau1.json --output .\niveau1\data\output_niveau1.json
```

## Tests

Depuis `projet_collecte_dechets\niveau1` :

```powershell
python -m unittest -q
```


