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
- **Amendement (test manuel)** : chaque lien devient un **bouton
  rond à icône vectorielle**, inspiré des boutons de lecteur
  multimédia — barre + triangle à gauche (première page), triangle
  seul vers la gauche (page précédente), triangle seul vers la
  droite (page suivante), triangle + barre à droite (dernière
  page) — dessiné en SVG inline coloré par la charte. Le texte reste
  le **fallback systématique** : `aria-label` + `title` sur chaque
  bouton, icône purement décorative (`aria-hidden`) ; les `<a>`
  restent des liens (pas de JavaScript). Conservation des filtres
  inchangée.
- **Amendement (test manuel)** : les quatre boutons sont
  **toujours visibles** sur une liste multi-pages ; un bouton sans
  effet (première/précédente en page 1, suivante/dernière sur la
  dernière page) est **grisé et inerte** : sans `href` (non
  cliquable, non focusable), `aria-disabled="true"`, icône et bord
  en gris discret de la charte. La barre entière reste absente
  quand la liste tient sur une seule page.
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
