# Proposal: Taux de ghosting en histogramme

## Why

Sur la page de consultation des KPI (`/kpi?indicateur=TauxGhosting`), le graphique du taux de ghosting est actuellement rendu sous forme de **courbe (line)**. Une courbe suggère une continuité temporelle qui n'est pas pertinente pour un taux calculé mois par mois : un **histogramme (barres)** met mieux en évidence la comparaison directe entre les mois et reste cohérent avec les autres indicateurs affichés en barres sur la même page.

## What Changes

- **Modifié** : `src/kpi/web/gabarits/kpi.html` — le graphique spécifique au taux de ghosting (branche `indicateur_selectionne == "TauxGhosting"`) passe de `type: 'line'` à `type: 'bar'`. Les barres utilisent la couleur de la charte graphique (vert foncé) avec un remplissage léger, l'axe Y reste borné à 0–100 %.
- **Aucun changement serveur** : les données, le calcul du taux et les filtres de période restent identiques.
- **Nouveau** : test de non-régression dans `tests/test_web.py` vérifiant que le rendu HTML de `/kpi?indicateur=TauxGhosting` contient `type: 'bar'` pour le graphique ghosting.

### Hors périmètre

- La page de détail dédiée `/kpi/TauxGhosting` (`kpi_ghosting.html`) conserve son graphique combiné demandes/réponses en barres + taux en ligne : ce n'est pas l'objet de ce change.
- Pas de modification de la sparkline du tableau de bord (reste en ligne).
- Pas de changement de la charte graphique ni des autres indicateurs.
