# Proposal

## Why

Les informations d'un dossier (coordonnées et statut de la personne,
prestation et son détail) ne sont modifiables aujourd'hui qu'en
ressaisissant des événements : il n'existe aucun bouton de modification
depuis l'écran d'un dossier ou depuis la liste. De plus, le statut est
dérivé des événements et le détail de prestation est porté par les
événements eux-mêmes, si bien que corriger une fiche sans toucher
l'historique est impossible. Cette demande introduit la modification
directe du dossier et remet le modèle de données à plat : trois entités
— Dossier, Personne, Prestation — où le statut est porté par la Personne
et le détail par la Prestation.

## What Changes

- Ajout d'un accès à la modification d'un dossier **hors événements** :
  - une icône de modification ✏️ sur l'écran de détail d'un dossier,
    à côté de l'icône de suppression ;
  - la même icône sur chaque carte de dossier de la liste
    des dossiers, à côté de l'icône de suppression existante.
- Nouveau formulaire de modification du dossier (GET
  `/dossier/<id>/modifier`) et enregistrement (POST), avec les champs :
  - **Personne** (nom figé, non modifiable) : téléphone, email, statut ;
  - **Prestation** : nom, détail.
- Remodelage des données :
  - le **statut migre des événements vers la personne** : `personne`
    gagne un statut stocké, la colonne `suivi_activite.statut_contact_id`
    et le champ « Statut » du formulaire d'événement disparaissent ; le
    statut évolue par le passage client automatique (dossier abouti,
    définitif) et par la modification manuelle depuis le dossier ;
  - `prestation` devient une entité (nom, détail) : chaque couple
    (nom, détail) est une ligne unique ; le dossier référence ce
    couple ;
  - le champ détail migre des événements vers l'entité Prestation : la
    prestation d'un événement devient le couple (nom, détail) ; le
    référentiel `detail_prestation` est supprimé ;
  - migration automatique et idempotente des données existantes
    (dossiers et événements) au démarrage.
- Adaptation du moteur KPI : les indicateurs groupés « par statut »
  (nombre de conversions, taux de conversion) lisent le statut stocké
  de la personne au lieu du statut de sa première demande.
- Mise à jour des affichages et filtres : la carte et l'en-tête du
  dossier lisent le statut de la personne et le détail de la
  prestation du dossier (plus la dérivation depuis le dernier
  événement) ; les filtres statut et détail suivent ; la page
  « Listes » présente les prestations comme des couples (nom, détail).

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

- `contacts-dossiers` : nouveau bouton et formulaire de modification
  d'un dossier (hors événements) ; statut porté par la personne (le
  champ quitte les événements) ; prestation entité (nom, détail)
  référencée par le dossier ; lecture du statut et du détail par les
  cartes, l'en-tête, les filtres et la remontée automatique du
  formulaire « + Dossier ».
- `gestion-listes` : suppression du référentiel `detail_prestation` ;
  les prestations de la page « Listes » sont des couples (nom, détail),
  avec la même protection contre le retrait d'une valeur utilisée.
- `saisie-suivi` : le formulaire d'événement (ajout et modification)
  perd son champ « Statut » ; le pré-remplissage pour une personne
  existante se fait sans le statut ; les index de `suivi_activite`
  n'incluent plus `statut_contact_id` ni `detail_prestation_id`.
- `taux-conversion` : la dimension « statut » des deux indicateurs
  (nombre de conversions, taux de conversion) est le statut stocké de
  la personne, avec « prospect » par défaut si absent.

## Impact

- **Base de données** (`src/kpi/bdd/connexion.py`, `modeles.py`) :
  colonne statut sur `personne`, suppression de
  `suivi_activite.statut_contact_id`, colonne détail sur `prestation`,
  suppression du référentiel `detail_prestation`, migration des
  événements et dossiers existants (schéma modifié avec migration
  documentée et testée, conformément aux règles du projet).
- **Web** (`src/kpi/web/routes.py`, gabarits `dossier_detail.html`,
  `evenements.html`, `nouveau_dossier.html`, `saisie.html`,
  `listes.html`, nouveau gabarit de modification) : routes
  GET/POST de modification, boutons, saisie d'événement sans champ
  statut, lectures statut/détail, filtres.
- **Moteur KPI** (`src/kpi/kpi/indicateurs.py`) : la dimension
  « statut » des indicateurs Nombre de conversions et Taux de
  conversion lit le statut stocké de la personne (défaut
  « prospect »), au lieu du statut de la première demande.
- **Tests** : `test_bdd.py`, `test_web.py`, `test_calculs_kpi.py`,
  `test_kpi_web.py` (nouvelles routes, migration, affichages, filtres
  et indicateurs mis à jour).
- **Documentation** : technique (modèle de données, migration) et
  utilisateur (guide de la modification du dossier).
