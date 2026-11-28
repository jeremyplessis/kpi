# Design: Taux de ghosting en histogramme + libellés mois corrigés

## Contexte

Deux problèmes identifiés sur la page `/kpi?indicateur=TauxGhosting` :

1. Dans `src/kpi/web/gabarits/kpi.html`, la branche `indicateur_selectionne == "TauxGhosting"` instancie un graphique Chart.js de type `line` pour le canvas `chartGhosting`. Le taux de ghosting, calculé indépendamment mois par mois, se prête mieux à une comparaison visuelle par barres.

2. Les libellés de l'axe X utilisent une chaîne de filtres Jinja2 `replace("1","01")|replace("2","02")|...|replace("9","09")` dans deux gabarits (`kpi.html:177` et `kpi_ghosting.html:100`). Chaque `replace` s'applique au résultat du précédent : le mois 10 devient `010`, 11 devient `0101`, 12 devient `0102`.

## Décision

**1. Changer `type: 'line'` en `type: 'bar'`** dans la configuration Chart.js de la branche TauxGhosting, avec la couleur **jaune foncé #DAB941** (`rgba(218, 185, 65, 0.7)` en fond, `rgba(218, 185, 65, 1)` en bordure). Ce choix assure la cohérence sémantique avec la page de détail `/kpi/TauxGhosting` (`kpi_ghosting.html:142`) qui colore déjà la courbe du taux de ghosting en `rgba(218, 185, 65, …)` ; le jaune/ambre de la charte signale également bien un indicateur d'alerte. On conserve `borderWidth: 2`, l'axe Y borné 0–100 %, et le tooltip en pourcentage.

**2. Créer un filtre Jinja2 personnalisé `mois02`** (option B) dans `src/kpi/web/routes.py`, à côté du filtre `date_fr` existant : fonction `formater_mois_02d(_mois: int) -> str` retournant `f"{_mois:02d}"`, enregistrée via `env.filters["mois02"]`. Les deux gabarits utilisent ensuite `{{ mois|mois02 }}`.

## Alternatives écartées

- **` "%02d"|format(mois)` dans le template** (option A, initialement retenue puis remplacée) : filtre Jinja2 built-in fonctionnel, mais moins cohérent avec le pattern existant (`date_fr`) et moins réutilisable si d'autres gabarits ont besoin du même formatage.
- **`padStart` en JS** (option C) : déjà utilisé ailleurs dans `kpi.html`, mais moins lisible dans le template pour des labels générés côté serveur.
- **Garder la ligne** : la courbe implique une tendance continue entre les mois, trompeuse pour un taux recalculé chaque mois.
- **Histogramme empilé ou groupé** : un seul dataset, aucun intérêt à empiler.

## Impact

- `src/kpi/web/routes.py` : nouvelle fonction `formater_mois_02d` + enregistrement du filtre `mois02`.
- `src/kpi/web/gabarits/kpi.html` : `type: 'line'` → `type: 'bar'` + couleurs jaune #DAB941 + libellés `{{ ...|mois02 }}`.
- `src/kpi/web/gabarits/kpi_ghosting.html` : libellés `{{ _ligne.mois|mois02 }}`.
- `tests/test_web.py` : tests de non-régression pour `type: 'bar'` et libellés corrects (`2025/12`, pas `2025/0102`).
- Aucun impact sur le schéma SQLite ou le moteur de calcul.
