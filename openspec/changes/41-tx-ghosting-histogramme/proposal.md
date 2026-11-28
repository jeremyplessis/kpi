# Proposal: Taux de ghosting en histogramme + libellés mois corrigés

## Why

Deux problèmes sur la page de consultation des KPI (`/kpi?indicateur=TauxGhosting`) :

1. Le graphique du taux de ghosting est rendu sous forme de **courbe (line)**. Une courbe suggère une continuité temporelle qui n'est pas pertinente pour un taux calculé mois par mois : un **histogramme (barres)** met mieux en évidence la comparaison directe entre les mois.
2. Les libellés de l'axe X affichent des mois mal formatés (`2026/010`, `2026/0101`, `2026/0102`) au lieu de `2026/10`, `2026/11`, `2026/12`. Cause : une chaîne de filtres Jinja2 `replace("1","01")|replace("2","02")|...` où chaque `replace` s'applique au résultat du précédent.

## What Changes

- **Modifié** : `src/kpi/web/gabarits/kpi.html` — le graphique spécifique au taux de ghosting (branche `indicateur_selectionne == "TauxGhosting"`) passe de `type: 'line'` à `type: 'bar'`. Les barres utilisent le **jaune foncé #DAB941** (`rgba(218, 185, 65, …)`) de la charte graphique — cohérent avec la page de détail `/kpi/TauxGhosting` qui colore déjà le taux en jaune — avec un remplissage à 0.7 d'opacité, l'axe Y reste borné à 0–100 %.
- **Nouveau** : `src/kpi/web/routes.py` — filtre Jinja2 personnalisé `mois02` (fonction `formater_mois_02d`, enregistrée à côté de `date_fr`), qui formate un mois sur 2 chiffres via `f"{_mois:02d}"`.
- **Modifié** : `src/kpi/web/gabarits/kpi.html` et `src/kpi/web/gabarits/kpi_ghosting.html` — remplacer la chaîne `replace("1","01")|...|replace("9","09")` par le filtre `mois02`.
- **Aucun changement de comportement serveur** : les données, le calcul du taux et les filtres de période restent identiques.
- **Nouveau** : tests de non-régression dans `tests/test_web.py` vérifiant que le rendu HTML de `/kpi?indicateur=TauxGhosting` contient `type: 'bar'` pour le graphique ghosting et des libellés `2025/12` (pas `2025/0102`).

### Hors périmètre

- Pas de modification de la sparkline du tableau de bord (reste en ligne).
- Pas de changement de la charte graphique ni des autres indicateurs.
