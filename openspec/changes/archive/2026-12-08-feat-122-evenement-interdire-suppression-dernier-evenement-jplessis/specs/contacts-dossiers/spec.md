# Spec Delta

## ADDED Requirements

### Requirement: Préservation du dernier événement d'un dossier

Un dossier DOIT toujours contenir au moins un événement : le dernier
événement d'un dossier ne DOIT pas pouvoir être supprimé. Pour un
événement unique de son dossier, la page de confirmation de
suppression n'offre aucun bouton de suppression et explique la règle ;
le POST de suppression est refusé avec un message d'erreur explicite.
La suppression redevient possible dès qu'un autre événement existe
dans le dossier, et un événement sans dossier reste supprimable.

#### Scenario: Confirmation sans bouton pour l'unique événement

- **GIVEN** un dossier contenant exactement un événement
- **WHEN** l'utilisateurice ouvre la page de confirmation de
  suppression de cet événement (`GET /evenements/<id>/supprimer`)
- **THEN** la page n'affiche aucun bouton « Oui, supprimer »
- **AND** elle explique qu'un dossier doit toujours conserver au moins
  un événement
- **AND** elle propose uniquement de revenir aux événements du dossier

#### Scenario: POST refusé pour l'unique événement

- **GIVEN** un dossier contenant exactement un événement
- **WHEN** le POST `/evenements/<id>/supprimer` est envoyé pour cet
  événement
- **THEN** l'événement n'est pas supprimé et le dossier le contient
  toujours
- **AND** l'utilisateurice est ramenée à l'écran du dossier avec un
  message d'erreur explicite

#### Scenario: Suppression possible à plusieurs événements

- **GIVEN** un dossier contenant au moins deux événements
- **WHEN** l'utilisateurice supprime l'un d'eux après confirmation
- **THEN** l'événement est supprimé et le dossier conserve au moins
  un événement

#### Scenario: Événement sans dossier supprimable

- **GIVEN** un événement rattaché à aucun dossier
- **WHEN** l'utilisateurice supprime cet événement après confirmation
- **THEN** l'événement est supprimé

## MODIFIED Requirements

### Requirement: Suppression en cascade du dossier et de ses événements

La suppression confirmée (POST `/dossier/<id>/supprimer`) supprime
définitivement le dossier **et tous les événements qui lui sont
rattachés**, dans une même transaction. La personne liée au dossier
est conservée, ainsi que ses autres dossiers et événements. La
requête est soumise à la vérification d'origine (`Origin`) comme
toute écriture.

#### Scenario: Suppression confirmée

- **WHEN** l'utilisatrice confirme la suppression d'un dossier
  contenant des événements
- **THEN** le dossier et tous ses événements sont supprimés de la
  base
- **AND** la personne concernée existe toujours avec ses
  coordonnées
- **AND** l'utilisatrice est redirigée vers la liste des dossiers
  avec un bandeau « Dossier supprimé. »

#### Scenario: Dossier supprimé absent de la liste

- **WHEN** la liste des dossiers est réaffichée après suppression
- **THEN** la carte du dossier supprimé n'apparaît plus, ni dans
  les alertes d'inactivité (comptages recalculés)

#### Scenario: Les autres données sont préservées

- **WHEN** un dossier est supprimé
- **THEN** les autres dossiers de la même personne et les
  événements des autres dossiers sont intacts
- **AND** la suppression d'un événement isolé via l'écran du
  dossier reste possible, sauf s'il s'agit du dernier événement du
  dossier (exigence « Préservation du dernier événement d'un
  dossier »)

#### Scenario: Origine invalide

- **WHEN** le POST de suppression arrive avec un en-tête `Origin`
  non autorisé
- **THEN** la requête est rejetée (403) et rien n'est supprimé
