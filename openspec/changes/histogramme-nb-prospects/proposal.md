# Proposal: Histogramme pour le nombre de prospects

## Why

L'indicateur « Nombre de prospects » (NbProspects) est actuellement affiché sous forme de courbe (line chart) dans l'écran de consultation KPI. Une courbe suggère une continuité temporelle qui n'est pas toujours pertinente pour un décompte de prospects par mois. Un histogramme (bar chart) est plus adapté pour comparer des valeurs discrètes mois par mois.

## What Changes

- Modification du type de graphique Chart.js pour l'indicateur `NbProspects` : passage de `type: 'line'` à `type: 'bar'`
- Adaptation des propriétés visuelles du dataset (suppression des propriétés spécifiques à une courbe : `fill`, `tension`, `pointRadius` ; ajustement de `backgroundColor` pour un rendu en barres pleines)
- Le graphique conserve la même agrégation (somme par couple année/mois, tous canaux confondus)

## Capabilities

### Modified Capabilities
- `consultation-kpi`: Le rendu graphique de l'indicateur NbProspects passe d'une courbe à un histogramme

## Impact

- `src/kpi/web/gabarits/kpi.html` : modifier le bloc `{% elif indicateur_selectionne in ("NbProspects", "NbDemandes") %}` — changer `type: 'line'` en `type: 'bar'` et ajuster les propriétés du dataset
- `tests/test_kpi_web.py` : ajouter un test vérifiant que le template rendu pour NbProspects contient `type: 'bar'`
