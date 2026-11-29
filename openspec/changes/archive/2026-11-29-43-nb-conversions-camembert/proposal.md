# Proposal: Nombre de conversions en camemberts (un par année)

## Why

L'indicateur « Nombre de conversions » affiche actuellement un graphique en barres empilées (3 dimensions : année, statut, canal), ce qui rend la répartition difficile à lire d'un coup d'œil. Des camemberts, comme pour « RDV par canal », facilitent la lecture des proportions. Pour ne pas perdre la dimension année, on affiche un camembert par année (petits multiples).

## What Changes

- Le type de graphique associé à l'indicateur `NbConversions` passe de barres empilées à `pie` (camembert)
- Un camembert est affiché **par année** présente dans la période filtrée (petits multiples côte à côte)
- Chaque camembert montre la répartition des conversions par **statut et canal combinés** (ex. « client — mail »)
- La ligne « Tous » est exclue des camemberts pour éviter le double comptage (comme dans le graphique en barres actuel)
- Les couleurs sont déterminées par le **canal** (palette `getRandomColor` existante), pour rester cohérent avec les camemberts « RDV par canal »

## Capabilities

### Modified Capabilities
- `consultation-kpi/graphiques`: Le rendu graphique de l'indicateur `NbConversions` utilise des camemberts (un par année, parts = statut/canal) au lieu de barres empilées

## Impact

- `src/kpi/web/gabarits/kpi.html` : ajout d'une branche conditionnelle pour `NbConversions` qui génère un camembert par année
- `tests/test_web.py` : tests vérifiant que les camemberts sont rendus pour `NbConversions` avec les bons labels statut/canal
