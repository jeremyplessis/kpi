# Spécification de la gestion des listes déroulantes

## Purpose

La page « Listes » (`/listes`) permet d'ajouter, renommer et retirer les
valeurs des listes déroulantes du formulaire de saisie (canal, provenance,
statut, prestation, détail, action). Une valeur utilisée par au moins un
événement du suivi ne peut pas être retirée (demande D75) : l'intégrité
des événements existants est ainsi protégée.

## Requirements

### Requirement: Retrait interdit pour une valeur utilisée (D75)

Une valeur d'un référentiel (canal, provenance, statut_contact,\nprestation, action) **ne peut pas être retirée** de sa liste tant\nqu'au moins un événement du suivi ou un dossier l'utilise. Les\nvaleurs de prestation sont des couples (nom, détail) — une ligne de\nprestation est utilisée si un événement ou un dossier la référence.\nLe compteur d'utilisation s'appuie sur `COLONNES_UTILISATION`\n(toutes les colonnes de `suivi_activite` qui référencent la table\nconcernée, ex. `canal_id` et `canal2_id` pour `canal`, et\n`prestation_id` pour `prestation`), complété pour `prestation` par la\ncolonne `dossier.prestation_id`. Le référentiel `detail_prestation`\nn'existe plus : le détail fait partie de la valeur de prestation.

La protection existe à deux niveaux :

- `ReferentielRepository.retirer()` lève `ValeurUtiliseeError` si la valeur
  est utilisée (garde-fou applicable à toute couche) ;
- la route `POST /listes/retirer` refuse le retrait avec un message
  d'erreur explicite et n'écrit aucun changement en base.

#### Scenario: Retrait refusé côté web pour une valeur utilisée

- **WHEN** l'utilisatrice soumet `POST /listes/retirer` avec
  `table=canal`, `ancienne=mail` alors qu'un événement utilise « mail »
- **THEN** la réponse redirige vers `/listes` avec un message d'erreur
  « Impossible de retirer « mail » : 1 événement(s) l'utilisent encore. »
- **AND** la valeur « mail » est toujours active (`actif = 1`) dans la table `canal`
- **AND** la page `/listes` affiche ce message dans un bandeau d'erreur

#### Scenario: Retrait autorisé pour une valeur non utilisée

- **WHEN** l'utilisatrice soumet `POST /listes/retirer` avec une valeur
  utilisée par aucun événement ni dossier
- **THEN** la valeur passe à `actif = 0` et disparaît de `/listes`
- **AND** le message « retiré de la liste » s'affiche dans un bandeau de succès

#### Scenario: Garde-fou repository

- **WHEN** `ReferentielRepository.retirer("canal", "mail")` est appelé
  alors qu'un événement référence « mail »
- **THEN** `ValeurUtiliseeError` est levée (avec le nombre d'utilisations)
- **AND** la base est inchangée

#### Scenario: Bouton Retirer désactivé dans l'interface

- **WHEN** la page `/listes` est affichée
- **THEN** le bouton « Retirer » d'une valeur utilisée par au moins un
  événement ou un dossier porte l'attribut `disabled`
- **AND** le bouton « Retirer » d'une valeur non utilisée reste actif

#### Scenario: Une valeur utilisée dans deux colonnes est comptée

- **WHEN** un événement a `canal_id = mail` et un autre a `canal2_id = mail`
- **THEN** `compter_utilisation("canal", "mail")` retourne 2
- **AND** le retrait de « mail » est refusé

#### Scenario: Une prestation utilisée par un dossier seul

- **WHEN** un dossier référence le couple (« Mariage », « Château »)
  alors qu'aucun événement ne référence ce couple
- **THEN** le retrait de ce couple est refusé et le compteur
  d'utilisation retourne au moins 1

### Requirement: Retrait interdit pour une valeur obligatoire

Une valeur obligatoire (117) ne DOIT pas (MUST NOT) pouvoir être retirée
de sa liste, même lorsqu'elle n'est rattachée à aucun événement ni
dossier. La protection s'applique aux deux niveaux existants du retrait :
la route web et le repository. Le renommage d'une valeur obligatoire
reste autorisé.

#### Scenario: Retrait refusé côté web pour une valeur obligatoire non utilisée

- **WHEN** l'utilisatrice soumet `POST /listes/retirer` avec
  `table=canal`, `ancienne=non défini` alors qu'aucun événement ni dossier
  n'utilise « non défini »
- **THEN** la réponse redirige vers `/listes` avec un message d'erreur
  explicitant que « non défini » est obligatoire pour le fonctionnement
- **AND** la valeur « non défini » reste active (`actif = 1`) dans la table
  `canal`

#### Scenario: Garde-fou repository

- **WHEN** le repository de référentiels est invité à retirer la valeur
  obligatoire « client » du référentiel `statut_contact`
- **THEN** une erreur explicite est levée, signalant une valeur obligatoire
- **AND** la base est inchangée

#### Scenario: Bouton Retirer désactivé dans l'interface

- **WHEN** la page `/listes` est affichée
- **THEN** le bouton « Retirer » de chaque valeur obligatoire porte
  l'attribut `disabled`
- **AND** le bouton « Retirer » d'une valeur non obligatoire et non utilisée
  reste actif

#### Scenario: Renommage d'une valeur obligatoire autorisé

- **WHEN** l'utilisatrice renomme la valeur obligatoire « non définie » de
  la liste des actions
- **THEN** le renommage est accepté et la valeur reste obligatoire
  (toujours active, toujours impossible à retirer)

