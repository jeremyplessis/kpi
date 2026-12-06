# Proposal: Cycle de vie des prospects — passage automatique en « client »

## Why

Le statut d'une personne (« prospect » ou « client ») dépend aujourd'hui
du seul `statut_contact` saisi sur son dernier événement. Or un dossier
qui aboutit à une prestation — dossier fermé avec une action
photographe « Confirmation » ou « Paiement » — est la preuve
métier que le prospect est devenu client. L'utilisatrice doit
aujourd'hui penser à saisir « client » à la main ; un oubli fausse
l'étiquette prospect/client, la date de passage client et, à terme,
les indicateurs.

## What Changes

- **Nouveau** : un dossier est « abouti » s'il est fermé et contient
  un événement avec action photographe « Confirmation » ou
  « Paiement ». Toute personne d'un dossier abouti passe
  automatiquement en statut « client ».
- **Nouveau** : l'action photographe « Paiement » ferme
  automatiquement le dossier avec le motif « Confirmation », comme
  le fait déjà « Confirmation » (choix validé par l'utilisatrice).
- **Nouveau** : le passage en « client » est **définitif**
  (sticky) : la date de fermeture du dossier abouti est inscrite
  dans `personne.date_passage_client` (jamais écrasée ensuite), et
  le statut dérivé d'une personne dont `date_passage_client` est
  renseignée est « client », quel que soit le statut saisi sur ses
  événements ultérieurs (choix validé par l'utilisatrice).
- **Nouveau** : la reprise des données existantes est automatique —
  une passe idempotente au démarrage de l'application ferme
  rétroactivement les dossiers contenant une action photographe
  « Confirmation » ou « Paiement » et inscrit le passage client des
  personnes concernées (même mécanisme que le rattachement des
  orphelins R1-R7).
- **Non régressé** : un dossier fermé par « Refus » ou « Ghost » sans
  action photographe « Confirmation »/« Paiement » ne fait pas
  passer la personne en client ; la fermeture par « Confirmation »
  existante, la réouverture par ajout d'événement, les étiquettes
  prospect/client et leur charte graphique, les indicateurs
  (calculés sur le `statut_contact` des événements) sont inchangés.
- **Pas de migration de schéma** : les colonnes `dossier.fermeture_motif`,
  `dossier.fermeture_date` et `personne.date_passage_client`
  existent déjà ; aucun changement de `SCHEMA`.

Fichiers touchés : `src/kpi/bdd/modeles.py`
(`DossierRepository`, `SuiviRepository`, `statut_derive`),
`src/kpi/web/routes.py` (passe de reprise au démarrage),
`tests/test_bdd.py`, `tests/test_web.py`, documentation utilisateur et
technique.
