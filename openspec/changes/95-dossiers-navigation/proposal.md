# Proposal: Dupliquer le paginateur en haut de la liste des dossiers

## Why

La liste des dossiers (écran « Dossiers », route « / ») est paginée par
dates (5 dates par page), mais le paginateur n'apparaît qu'en bas de
page. Pour naviguer vers une autre page, l'utilisatrice doit faire
défiler toute la liste jusqu'en bas : la navigation est fastidieuse,
surtout sur un écran étroit ou lorsque les dates regroupent beaucoup de
cartes. Un paginateur en haut de page rend le changement de page
immédiat.

## What Changes

- **Nouveau** : le paginateur (liens « ← Première », « ← Précédent »,
  indicateur « Page X / Y », « Suivant → », « Dernière → ») est
  affiché **en haut** de la liste, juste après les filtres et avant le
  premier groupe de dates.
- **Nouveau** : chaque barre permet aussi de revenir directement à la
  **première page** (« ← Première ») et d'atteindre la **dernière
  page** (« Dernière → »). Le lien « Première » n'apparaît que si la
  page affichée n'est pas la première, le lien « Dernière » que si
  elle n'est pas la dernière — même logique de masquage que
  « Précédent » / « Suivant », et les liens conservent les filtres
  actifs (amendement demandé au test manuel).
- **Conservé** : le paginateur existant en bas de liste reste en
  place ; les deux paginateurs sont identiques (mêmes liens,
  mêmes libellés, même apparence) et mènent aux mêmes pages.
- **Inchangé** : la pagination elle-même (5 dates distinctes par
  page, conservation des filtres dans les liens, numérotation,
  clamp de la page) n'est pas modifiée ; seule la présentation de
  la page change.
- **Masqué quand inutile** : comme celui du bas, le paginateur du
  haut n'apparaît pas lorsque la liste tient sur une seule page.

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

- `contacts-dossiers` : le requirement « Liste des dossiers (R7) »
  évolue : la barre de pagination doit désormais apparaître en haut
  **et** en bas de la liste, à l'identique.

## Impact

- `src/kpi/web/gabarits/evenements.html` : duplication du bloc
  `nav.pagination` au-dessus des groupes de dates.
- `tests/test_web.py` : test de présence des deux paginateurs et de
  leur contenu.
- Documentation utilisateur (`documentation/utilisateur/`) et
  technique si besoin.
- Aucun changement de routes, de base de données ou de calcul.
