# Proposal: RDV par canal en camemberts (un par année)

## Why

L'indicateur « RDV par canal » affiche actuellement un graphique en barres groupées (années en abscisse, canaux en séries). Des camemberts sont plus adaptés pour visualiser la répartition des RDV entre les différents canaux. Pour ne pas perdre la dimension année, on affiche un camembert par année (petits multiples).

## What Changes

- Le type de graphique associé à l'indicateur `RdvParCanal` passe de `bar` à `pie` (camembert)
- Un camembert est affiché **par année** présente dans la période filtrée (petits multiples côte à côte)
- Chaque camembert montre la répartition des RDV par canal pour cette année-là
- Les couleurs utilisent la palette existante (`getRandomColor`) pour rester cohérent avec le reste de l'application

## Capabilities

### Modified Capabilities
- `consultation-kpi/graphiques`: Le rendu graphique de l'indicateur `RdvParCanal` utilise des camemberts (un par année) au lieu d'un graphique en barres

## Impact

- `src/kpi/web/gabarits/kpi.html` : ajout d'une branche conditionnelle pour `RdvParCanal` qui génère un camembert par année
- `tests/test_web.py` ou `tests/test_kpi_web.py` : test vérifiant que les camemberts sont rendus pour `RdvParCanal`
