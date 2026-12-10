# Proposal

## Why

Sur l'écran d'un dossier, chaque ligne du tableau « Événements du dossier »
porte un lien « Modifier » dans sa colonne d'actions. Ce libellé en toutes
lettres duplique l'information déjà portée par la ligne entière et alourdit
la lecture du tableau : un simple clic sur la ligne serait plus direct et
plus naturel, dans l'esprit de l'évolution déjà faite pour les dossiers
(feat-114, où le bouton « Modifier » en toutes lettres a disparu).

## What Changes

- Le lien « Modifier » de chaque ligne d'événement du tableau « Événements
  du dossier » (écran `/dossier/<id>`) est **supprimé**.
- Un clic n'importe où sur la ligne d'un événement ouvre désormais le
  formulaire de modification de cet événement
  (`/evenements/<id>/modifier`).
- La ligne est visuellement signalée comme cliquable : curseur pointeur et
  surlignage au survol (et au focus clavier `:focus-visible`).
- La suppression d'un événement reste proposée dans la colonne d'actions
  par une **icône 🗑️** (au lieu du lien texte « Supprimer »), avec le
  même surlignage au survol et au focus que l'icône corbeille d'un
  dossier ; son clic n'ouvre pas la modification.
- Le reste du comportement est inchangé : formulaire de modification,
  retour contextuel de l'abandon vers l'écran du dossier (106), routes
  existantes (`GET/POST /evenements/<id>/modifier`).

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

- `contacts-dossiers` : la façon d'accéder à la modification d'un événement
  depuis l'écran du dossier change — le lien « Modifier » en bout de ligne
  disparaît au profit d'un clic sur la ligne entière, avec surlignage au
  survol et accessibilité clavier préservées.

## Impact

- `src/kpi/web/gabarits/dossier_detail.html` : suppression du lien
  « Modifier », ligne cliquable (attributs d'accessibilité, gestion du
  clic et du clavier), le lien « Supprimer » neutralise la propagation.
- `src/kpi/web/gabarits/base.html` : styles du surlignage au survol et du
  curseur pour les lignes d'événements cliquables.
- `tests/test_web.py` : mise à jour des assertions sur le lien
  « Modifier » de la ligne d'événement et ajout de tests du clic sur la
  ligne.
- Documentation utilisateur (`documentation/utilisateur/`) : mise à jour
  du guide de l'écran de saisie / du dossier.
- Aucun changement de base de données, de routes ni de moteur de calcul.
