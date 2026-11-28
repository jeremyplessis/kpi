# Design: RDV par canal en camemberts (un par année)

## Context

L'indicateur `RdvParCanal` (défini dans `src/kpi/kpi/indicateurs.py:211`) a deux dimensions : `("année", "canal")`. Dans le template `kpi.html`, les indicateurs à 2 dimensions tombent dans le bloc `{% elif indicateur_dimensions|length == 2 %}` qui génère un graphique en barres groupées (`type: 'bar'`). L'objectif est d'afficher un camembert par année pour cet indicateur spécifique.

## Goals / Non-Goals

**Goals:**
- Afficher `RdvParCanal` sous forme de camemberts (un par année)
- Conserver la dimension temporelle (année) via les petits multiples
- Conserver la cohérence visuelle avec le reste de l'app

**Non-Goals:**
- Modifier le type de graphique des autres indicateurs
- Changer le calcul de l'indicateur lui-même (les données restent les mêmes)
- Ajouter des camemberts pour d'autres indicateurs à 2 dimensions

## Decisions

### Decision 1: Branche conditionnelle dans le template

Ajouter une branche `{% elif indicateur_selectionne == "RdvParCanal" %}` **avant** le bloc générique à 2 dimensions (`{% elif indicateur_dimensions|length == 2 %}`), pour intercepter `RdvParCanal` et générer les camemberts.

### Decision 2: Petits multiples — un camembert par année

Plutôt qu'un seul camembert agrégé sur toutes les années (qui perdrait la dimension temporelle), on génère **un `<canvas>` par année** présente dans les données. Chaque camembert montre la répartition des canaux pour cette année. C'est l'option A validée avec l'utilisatrice.

```
2024          2025          2026
+-------+     +-------+     +-------+
|  pie  |     |  pie  |     |  pie  |
+-------+     +-------+     +-------+
```

### Decision 3: Génération côté serveur (Jinja2)

Les données sont groupées par année dans une boucle Jinja2 qui génère un bloc `<canvas>` + `<script>` par année. Chaque script crée un `Chart.js` de `type: 'pie'` avec les canaux de cette année en labels et les valeurs en données.

### Decision 4: Réutilisation de la palette de couleurs

La fonction `getRandomColor(seed)` existante est réutilisée telle quelle pour attribuer une couleur à chaque canal. Comme elle est déterministe (hash du nom du canal), un même canal aura la même couleur dans tous les camemberts.

## Risks / Trade-offs

- **Encombrement** : si la période couvre beaucoup d'années (ex: 5+), l'écran peut être chargé. Acceptable pour l'instant car le nombre d'années est limité.
- **Lisibilité** : si une année a beaucoup de canaux, le camembert peut devenir illisible. Même limitation que pour un camembert simple.
