# Design: Appliquer les filtres de période sans sélectionner d'indicateur

## Contexte

Le formulaire de filtres de `/kpi` (`src/kpi/web/gabarits/kpi.html`) contient 4 sélecteurs de période et 1 sélecteur d'indicateur. Côté serveur (`page_kpi` dans `src/kpi/web/routes.py`), deux comportements coexistent :

- `indicateur` **renseigné** → page détaillée de l'indicateur (tableau + graphique), calculée sur la période filtrée ;
- `indicateur` **vide** → tableau de bord avec une carte par indicateur (total + sparkline), construit par `_construire_tableau_de_bord` sur la période filtrée.

Le tableau de bord est donc le comportement naturel quand aucun indicateur n'est choisi. Pourtant, l'attribut `required` posé sur le `<select name="indicateur">` empêche le navigateur de soumettre le formulaire dans ce cas : la validation HTML5 bloque le clic sur « Appliquer les filtres » tant qu'aucun indicateur n'est sélectionné.

## Décision

**Supprimer l'attribut `required` du sélecteur `indicateur`.** Aucun changement serveur n'est nécessaire : `page_kpi` traite déjà `indicateur=""` comme « afficher le tableau de bord sur la période filtrée », et `_construire_tableau_de_bord` reçoit les 4 paramètres de période et résout les bornes (y compris « Toutes les années » / « Tous les mois » via les min/max des données, cf. change bornes-annees-mois).

## Alternatives écartées

- **Rendre le `required` conditionnel en JavaScript** (ex. : uniquement quand on clique sur un bouton « Voir le détail ») : inutilement complexe, le formulaire n'a qu'un seul bouton de soumission et l'indicateur n'est pas conceptuellement obligatoire.
- **Soumettre le formulaire en POST avec gestion serveur d'une erreur « indicateur manquant »** : aggrave l'UX au lieu de la simplifier ; le GET actuel avec `indicateur` vide produit déjà le bon rendu.

## Impact

- `src/kpi/web/gabarits/kpi.html` : une ligne modifiée (retrait de `required`).
- `tests/test_web.py` : nouveaux tests de non-régression (GET `/kpi` avec période et sans indicateur → 200 + tableau de bord présent dans le contexte/rendu).
- Aucun impact sur les routes, les repositories, le schéma SQLite ou le moteur de calcul des indicateurs.
