# Proposal

## Why

Les icônes d'action 🗑️ (supprimer) et ✏️ (modifier) des cartes de dossier
de la liste comme celles de l'en-tête de l'écran de détail d'un dossier
ont un retour de survol quasi invisible : un léger fond beige
`#EAE6DC`. L'utilisatrice n'a pas de signal visuel clair qu'elle cible
l'une de ces actions et non la carte ou le titre du dossier. Un survol
marqué rend les deux boutons identifiables et réduit le risque de clic
erroné vers la suppression ou la modification.

## What Changes

- Au survol de l'icône 🗑️ « supprimer », un surlignage visible
  apparaît : pastille de fond jaune (palette officielle), arrondi et
  légère mise à l'échelle de l'icône.
- Au survol de l'icône ✏️ « modifier », même traitement avec une
  pastille de fond bleu (palette officielle).
- Le surlignage s'applique aux boutons des cartes de dossier de la
  liste des dossiers **et** aux icônes de l'en-tête de l'écran de
  détail d'un dossier : mêmes couleurs, même traitement, cohérence
  visuelle entre les deux écrans.
- Les couleurs de surlignage proviennent exclusivement de la charte
  graphique (jaune / bleu et leurs nuances).
- Le surlignage ne modifie ni le lien principal de la carte, ni son
  liseré de statut, ni ses badges : il est propre à chaque bouton.
- Le surlignage vaut aussi pour le focus clavier (`:focus-visible`),
  pour l'accessibilité.

## Capabilities

### New Capabilities

### Modified Capabilities

- `contacts-dossiers` : les requirements « Icône de suppression sur
  chaque carte de dossier » et « Bouton de modification d'un dossier »
  gagnent un scénario de surlignage au survol (et au focus clavier) des
  icônes, sur les cartes de la liste comme sur l'écran de détail d'un
  dossier, dans la palette de la charte.

## Impact

- `src/kpi/web/gabarits/base.html` : les styles existants
  `a.supprimer-dossier:hover` et `a.modifier-dossier:hover` (fond
  beige) sont remplacés par le surlignage palette ; ajout des états
  `:focus-visible`.
- `src/kpi/web/gabarits/evenements.html` et
  `dossier_detail.html` : inchangés (aucun balisage nouveau prévu).
- Tests `tests/test_web.py` : les tests de présence des icônes restent
  valables ; un test automatisable sur l'état de survol CSS n'est pas
  pertinent (style visuel), le surlignage est vérifié au test manuel.
- Documentation utilisateur `documentation/utilisateur/saisie-suivi.md`
  (liste des dossiers et écran de détail) à mettre à jour si le
  comportement y est décrit.
