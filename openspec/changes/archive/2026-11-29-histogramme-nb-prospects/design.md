# Design: Histogramme empilé par canal pour le nombre de prospects

## Contexte

Le template `src/kpi/web/gabarits/kpi.html` contient un bloc conditionnel dédié aux indicateurs `NbProspects` et `NbDemandes` (ligne ~357). Ce bloc agrège actuellement les valeurs par couple année/mois (tous canaux confondus) et les affiche en barres simples.

## Décision

Passer le graphique de ces deux indicateurs en **histogramme empilé par canal** : chaque barre mensuelle est segmentée par canal (un dataset Chart.js par canal), avec `stacked: true` sur les deux axes et la légende affichée.

Les deux indicateurs partagent le même bloc de template ; la modification s'applique donc aux deux.

## Changements techniques

Dans le bloc `{% elif indicateur_selectionne in ("NbProspects", "NbDemandes") %}`, remplacer l'agrégation par mois par un regroupement `(année/mois, canal)` :

- `parMois[key] += value` → `parCanal[key][canal] += value`
- `datasets` : un dataset par canal, couleurs issues de la palette charte (fonction `getRandomColor` existante ou palette fixe)
- `options.scales.x.stacked: true` et `options.scales.y.stacked: true`
- `plugins.legend.display: true`
- Tooltip : « canal : valeur » par segment

La somme des segments d'un mois reste identique au total tous canaux confondus (cohérence avec l'ancienne courbe).

## Fichiers concernés

- `src/kpi/web/gabarits/kpi.html` — bloc `chartCourbe` (lignes ~357-413)
- `tests/test_web.py` — test de rendu du template (stacked + datasets par canal)
