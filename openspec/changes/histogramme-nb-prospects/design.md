# Design: Histogramme pour le nombre de prospects

## Contexte

Le template `src/kpi/web/gabarits/kpi.html` contient un bloc conditionnel dédié aux indicateurs `NbProspects` et `NbDemandes` (ligne ~357). Ce bloc agrège les valeurs par couple année/mois et les affiche dans un graphique Chart.js de type `line` (courbe remplie).

## Décision

Passer le graphique de ces deux indicateurs en `type: 'bar'` (histogramme). Les deux indicateurs partagent le même bloc de template ; la modification s'applique donc aux deux. C'est cohérent car tous deux représentent des décomptes mensuels discrets.

## Changements techniques

Dans le bloc `{% elif indicateur_selectionne in ("NbProspects", "NbDemandes") %}`, modifier la configuration Chart.js :

| Propriété | Avant (line) | Après (bar) |
|---|---|---|
| `type` | `'line'` | `'bar'` |
| `backgroundColor` | `'rgba(53, 63, 56, 0.15)'` | `'rgba(53, 63, 56, 0.7)'` (barres pleines) |
| `borderColor` | `'rgba(53, 63, 56, 1)'` | `'rgba(53, 63, 56, 1)'` (bordure fine, optionnelle) |
| `borderWidth` | `2` | `1` |
| `fill` | `true` | supprimé (non applicable aux barres) |
| `tension` | `0.3` | supprimé |
| `pointRadius` | `3` | supprimé |

La palette reste celle de la charte graphique (vert `53, 63, 56`). L'axe Y conserve `beginAtZero: true`.

## Fichiers concernés

- `src/kpi/web/gabarits/kpi.html` — bloc `chartCourbe` (lignes ~357-413)
- `tests/test_kpi_web.py` — test de rendu du template
