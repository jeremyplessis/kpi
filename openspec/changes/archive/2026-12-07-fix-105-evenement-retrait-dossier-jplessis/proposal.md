# Proposal

## Why

Le formulaire d'événement (« Nouvel événement » et « Modifier un événement »)
affiche aujourd'hui une liste déroulante « Dossier » qui permet de choisir ou
changer le dossier de l'événement. Un événement est déjà lié au dossier qui le
contient : ouvert depuis l'écran d'un dossier, il appartient à ce dossier ;
saisi depuis l'écran « Evénements », les règles automatiques d'ouverture et de
rattachement s'appliquent. Exposer cette notion dans le formulaire est une
source d'erreur (rattachement accidentel à un autre dossier, contournement
des règles automatiques) et une complexité inutile pour l'utilisatrice.

## What Changes

- Suppression du champ « Dossier » du formulaire d'événement : ajout
  (`/evenements`), modification (`/evenements/{id}/modifier`) et
  ré-affichage après erreur. Plus aucune notion de dossier n'y apparaît.
- À l'ajout, le dossier de l'événement est déterminé **hors formulaire** :
  - depuis l'écran d'un dossier (`/evenements/nouveau?dossier=N`), le
    formulaire est déjà ouvert dans ce contexte : l'événement est rattaché à
    ce dossier, sans que l'utilisatrice n'ait à le voir ou le choisir ;
  - sans contexte de dossier, les règles automatiques existantes
    s'appliquent (« Demande »/« Réservation » ouvre un dossier, les autres
    actions se rattachent au dossier ouvert le plus récent de la personne).
- À la modification, le rattachement au dossier n'est plus modifiable : le
  dossier stocké de l'événement est conservé tel quel, qu'il soit renseigné
  ou NULL.
- Les règles de fermeture de dossier liées à la modification d'un événement
  (Refus, action aboutissante) restent inchangées.

## Capabilities

### New Capabilities

(Aucune.)

### Modified Capabilities

- `saisie-suivi` : nouveau requirement « Champ Dossier absent du formulaire
  d'événement » — le formulaire d'événement n'expose plus aucun champ
  dossier, sur l'ajout, la modification et le ré-affichage après erreur.
- `contacts-dossiers` : le requirement « Table `dossier` et rattachement des
  événements » perd sa règle « le dossier reste modifiable manuellement dans
  le formulaire » : le rattachement ne passe plus par la saisie, il est
  déterminé par le contexte d'ouverture du formulaire ou par les règles
  automatiques, et il n'est jamais modifié après coup.

## Impact

- `src/kpi/web/gabarits/saisie.html` : suppression du champ « Dossier » et
  de son aide ; le contexte de dossier, s'il existe, passe par un champ
  caché (invisible).
- `src/kpi/web/routes.py` :
  - `page_saisie` : le paramètre `?dossier=N` reste le contexte d'ajout,
    mais plus aucune liste de dossiers n'est embarquée dans le gabarit ;
  - `modifier_evenement` : conservation du `dossier_id` stocké,
    ignoré depuis le formulaire ;
  - `enregistrer_evenement` : le dossier ne provient plus que du contexte.
- `src/kpi/bdd/modeles.py` : aucune règle automatique modifiée ; la
  modification n'écrit plus `dossier_id` depuis le formulaire.
- `tests/test_web.py` : mise à jour des tests du formulaire (absence du
  champ, rattachement conservé à la modification, contexte `?dossier=N`).
- `CHANGELOG.md` : entrée à l'étape 8 du workflow.
- Documentation utilisateur (`documentation/utilisateur/saisie-suivi.md`) :
  retrait du champ « Dossier » des captures et explications du formulaire.
