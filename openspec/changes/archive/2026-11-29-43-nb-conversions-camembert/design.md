# Design: Nombre de conversions en camemberts (un par année)

## Context

L'indicateur `NbConversions` (défini dans `src/kpi/kpi/indicateurs.py`) a trois dimensions : `("année", "statut", "canal")`. Dans le template `kpi.html`, les indicateurs à 3 dimensions tombent dans le bloc générique qui génère un graphique en barres empilées (`type: 'bar'`, `stacked: true`). L'objectif est d'afficher un camembert par année pour cet indicateur, sur le même modèle que `RdvParCanal` (camemberts par année).

## Goals / Non-Goals

**Goals:**
- Afficher `NbConversions` sous forme de camemberts (un par année)
- Présenter dans chaque camembert la répartition par statut ET canal
- Conserver la cohérence visuelle avec les camemberts « RDV par canal » (mêmes couleurs par canal)
- Exclure « Tous » des camemberts pour éviter le double comptage

**Non-Goals:**
- Modifier le calcul de l'indicateur (les données restent identiques)
- Changer le type de graphique des autres indicateurs
- Modifier le tableau dépliable (il reste en barres/texte, seul le graphique change)

## Decisions

### Decision 1: Branche conditionnelle dans le template

Ajouter une branche `{% elif indicateur_selectionne == "NbConversions" %}` **avant** le bloc générique 3D, pour intercepter `NbConversions` et générer les camemberts — sur le même modèle que la branche `RdvParCanal` existante.

### Decision 2: Petits multiples — un camembert par année

Un `<canvas>` par année présente dans les données filtrées, disposés côte à côte (flex wrap), titrés par année. Identique au modèle « RDV par canal ».

### Decision 3: Statut + canal dans chaque part de camembert

Chaque part du camembert correspond à une combinaison **statut / canal** (ex. « client — mail », « prospect — instagram »). Le label affiché est `"{{ statut }} — {{ canal }}"`.

**Alternatives écartées :**
- *Camembert par statut uniquement* : perd la dimension canal, pourtant essentielle pour comparer les canaux de conversion.
- *Nested pies (donut hiérarchique)* : Chart.js ne le supporte pas nativement de façon lisible ; trop complexe.
- *Un camembert par statut dans chaque année* : multiplierait le nombre de graphiques (années × statuts), trop encombré.

La combinaison statut/canal en label plat est le meilleur compromis lisibilité / simplicité.

### Decision 4: Couleur déterminée par le canal

La fonction `getRandomColor(seed)` est appelée avec le **canal** comme seed (et non le label combiné), pour qu'un même canal ait la même couleur dans tous les camemberts et soit cohérent avec les camemberts « RDV par canal ».

### Decision 5: Exclusion de « Tous »

Les lignes dont le statut vaut « Tous » sont ignorées dans la génération des camemberts (même règle que le graphique stacked actuel), pour ne pas doubler le total visuellement.

### Decision 6: Infobulle

Tooltip au format `« <statut> — <canal> : <n> conversion(s) »`.

## Risks / Trade-offs

- **Lisibilité** : si beaucoup de combinaisons statut/canal existent, le camembert peut comporter de nombreuses petites parts. Acceptable tant que le nombre de canaux reste raisonnable.
- **Encombrement** : beaucoup d'années → beaucoup de camemberts. Même limitation que « RDV par canal », acceptée.
