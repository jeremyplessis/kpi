# Design: Taux de ghosting en histogramme

## Contexte

Dans `src/kpi/web/gabarits/kpi.html`, la branche `indicateur_selectionne == "TauxGhosting"` instancie un graphique Chart.js de type `line` pour l'élément `<canvas id="chartGhosting">`. Les autres indicateurs de la même page utilisent déjà des barres (`bar`) ou des lignes selon leur nature ; le taux de ghosting, calculé indépendamment mois par mois, se prête mieux à une comparaison visuelle par barres.

## Décision

**Changer `type: 'line'` en `type: 'bar'`** dans la configuration Chart.js de la branche TauxGhosting. Le dataset existant (taux en % sur l'axe Y, labels année/mois en X) est directement compatible avec un rendu en barres. On conserve :

- `borderColor: 'rgba(53, 63, 56, 1)'` et `borderWidth: 2` (charte graphique) ;
- un `backgroundColor` légèrement transparent (`rgba(53, 63, 56, 0.7)`) pour des barres pleines lisibles ;
- l'axe Y borné `min: 0, max: 100` avec le titre « Taux (%) » ;
- le tooltip affichant le pourcentage avec une décimale.

## Alternatives écartées

- **Garder la ligne** : la courbe implique une tendance continue entre les mois, trompeuse pour un taux recalculé chaque mois.
- **Histogramme empilé ou groupé** : un seul dataset, aucun intérêt à empiler.
- **Changer aussi `kpi_ghosting.html`** : hors périmètre, cette page a déjà un graphique combiné pertinent (barres demandes/réponses + ligne de taux).

## Impact

- `src/kpi/web/gabarits/kpi.html` : une ligne modifiée (`type: 'line'` → `type: 'bar'`) + ajustement du `backgroundColor` pour des barres pleines.
- `tests/test_web.py` : un test de non-régression vérifiant la présence de `type: 'bar'` dans le rendu pour `TauxGhosting`.
- Aucun impact sur les routes, les repositories, le schéma SQLite ou le moteur de calcul.
