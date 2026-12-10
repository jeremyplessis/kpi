# Proposal: Formulaire de saisie en pleine largeur

## Why

Depuis la refonte de l'écran « Evénements » et des dossiers (R1-R8), le
gabarit `saisie.html` n'affiche plus que le formulaire : la colonne
« liste des événements » a été retirée de cet écran. La grille CSS
`.disposition` à deux colonnes est pourtant restée en place, si bien
que le formulaire — qu'il s'agisse de créer un nouvel événement ou
d'en modifier un — se retrouve confiné dans la colonne étroite
(environ un quart de la largeur), le reste de l'écran restant vide.
La lisibilité s'en trouve dégradée : les champs s'empilent, les
listes déroulantes et le champ commentaire sont inutilement réduits.

## What Changes

- **Modifié** : l'écran « Nouvel événement » et l'écran
  « Modifier un événement » (gabarit `saisie.html`, partagé par les
  routes `/evenements`, `/evenements/{id}/modifier` et le
  ré-affichage en erreur) occupent toute la largeur de l'interface :
  la carte du formulaire s'étend sur tout le conteneur (1240 px max).
- **Modifié** : les grilles internes de champs (`.grille`,
  `repeat(auto-fit, minmax(210px, 1fr))`) profitent de cette largeur :
  les champs s'affichent côte à côte sur plusieurs colonnes au lieu
  de s'empiler.
- **Supprimé** : les habillages CSS devenus obsolètes dans
  `base.html` (`.disposition`, `.disposition.sans-formulaire`,
  `.colonne-saisie`, `.colonne-liste` et la règle média associée),
  utilisés uniquement par `saisie.html`.
- **Non régressé** : aucun changement de données, de routes ou de
  règles de validation — seule la mise en page est concernée. Les
  bandeaux (succès, info, erreurs) restent affichés au-dessus du
  formulaire.

Fichiers touchés : `src/kpi/web/gabarits/saisie.html`,
`src/kpi/web/gabarits/base.html` (nettoyage CSS), `tests/test_web.py`
(garde-fou sur la pleine largeur), documentation utilisateur et
technique.
