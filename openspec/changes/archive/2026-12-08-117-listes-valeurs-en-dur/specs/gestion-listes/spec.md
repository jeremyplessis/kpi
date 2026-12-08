# Spec Delta

## ADDED Requirements

### Requirement: Retrait interdit pour une valeur obligatoire

Une valeur obligatoire (117) ne DOIT pas (MUST NOT) pouvoir être retirée
de sa liste, même lorsqu'elle n'est rattachée à aucun événement ni dossier. La
protection s'applique aux deux niveaux existants du retrait : la route web
et le repository. Le renommage d'une valeur obligatoire reste autorisé.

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
