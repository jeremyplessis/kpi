# Design

## Context

La liste des dossiers (route « / », gabarit
`src/kpi/web/gabarits/evenements.html`) affiche aujourd'hui un unique
bloc `<nav class="pagination">` après la boucle des groupes de dates.
Le contexte (`page`, `total_pages`, `url_page_precedente`,
`url_page_suivante`) est calculé dans `page_evenements`
(`src/kpi/web/routes.py`) et n'a pas besoin d'évoluer : les deux
paginateurs consomment les mêmes variables.

## Goals / Non-Goals

**Goals:**

- Afficher un paginateur en haut **et** en bas de la liste, à
  l'identique, sans dupliquer la logique de calcul.

**Non-Goals:**

- Changer la pagination elle-même (5 dates par page, URLs, clamp).
- Ajouter une numérotation directe des pages ou un sélecteur de page.
- Dupliquer le paginateur sur d'autres écrans (KPI, listes).

## Decisions

**D1 — Macro Jinja2 plutôt que copier-coller.**
Le bloc paginateur est déplacé dans une macro Jinja2 (dans
`evenements.html` même, pas de fichier macro séparé pour un si petit
bloc) appelée deux fois : avant la boucle des groupes et après.
*Alternative rejetée* : dupliquer le HTML à la main — deux copies à
maintenir en parallèle risquent de diverger.

**D2 — Chaque `<nav>` reçoit un `aria-label` distinct**
(« Pagination des dossiers — haut » / « — bas ») : deux `<nav>` de
même contenu dans une page sont autrement confondus par les lecteurs
d'écran (bon pratique d'accessibilité WAI-ARIA ; le projet impose des
templates accessibles).

**D3 — Aucun changement de routes.**
Les variables de contexte existantes suffisent ; pas de nouvelle
route, pas de paramètre d'URL supplémentaire.

**D4 — Liens « première / dernière page » masqués aux extrêmes.**
Chaque barre ajoute « ← Première » (page 1) et « Dernière → »
(page `total_pages`), avec deux URLs supplémentaires calculées par
le même `_url_page()` (filtres conservés). Le lien « Première »
n'est rendu que si `page > 1`, le lien « Dernière » que si
`page < total_pages` — cohérent avec le masquage existant de
« Précédent » / « Suivant ». *Alternative rejetée* : liens
« désactivés » (grisés) aux extrêmes — les paginateurs existants
masquent déjà, ne pas introduire un second comportement.

## Risks / Trade-offs

- [Deux paginateurs augmentent légèrement le HTML de la page]
  → négligeable : quelques dizaines d'octets, aucune requête ni calcul
  supplémentaire.
- [Le paginateur du haut apparaît aussi sur les pages de résultats
  vides] → non : il reste dans la branche `{% if groupes %}`, comme
  celui du bas.

## Migration Plan

Modification purement présentationnelle d'un gabarit : aucun
changement de schéma, de route ou de données. Retour arrière = retirer
l'appel de macro du haut.
