# Proposal: Histogramme empilé par canal pour le nombre de prospects

## Why

L'indicateur « Nombre de prospects » (NbProspects) est affiché sous forme d'histogramme dont chaque barre mensuelle est la somme de tous les canaux. Cette agrégation masque la répartition par canal (mail, instagram, téléphone…), qui est pourtant une information clé pour comprendre la provenance des prospects.

## What Changes

- Modification du graphique Chart.js pour `NbProspects` (et `NbDemandes`, même bloc) : passage d'une barre par mois (total tous canaux) à un **histogramme empilé par canal** — un segment par canal dans chaque barre mensuelle
- `scales.x/y.stacked = true`, légende des canaux affichée, tooltip « canal : valeur » par segment
- La somme des segments d'un mois reste identique au total précédent (cohérence garantie)

## Capabilities

### Modified Capabilities
- `consultation-kpi`: Le rendu graphique de NbProspects/NbDemandes passe d'un histogramme simple à un histogramme empilé par canal

## Impact

- `src/kpi/web/gabarits/kpi.html` : modifier le bloc `{% elif indicateur_selectionne in ("NbProspects", "NbDemandes") %}` — regroupement `(année/mois, canal)`, datasets multiples, stacked
- `tests/test_web.py` : test vérifiant `stacked: true` et la présence d'un dataset par canal
