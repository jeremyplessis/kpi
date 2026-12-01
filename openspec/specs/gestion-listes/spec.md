# Spécification de la gestion des listes déroulantes

## Purpose

La page « Listes » (`/listes`) permet d'ajouter, renommer et retirer les
valeurs des listes déroulantes du formulaire de saisie (canal, provenance,
statut, prestation, détail, action). Une valeur utilisée par au moins un
événement du suivi ne peut pas être retirée (demande D75) : l'intégrité
des événements existants est ainsi protégée.

## Requirements

### Requirement: Retrait interdit pour une valeur utilisée (D75)

Une valeur d'un référentiel (canal, provenance, statut_contact, prestation,
detail_prestation, action) **ne peut pas être retirée** de sa liste tant
qu'au moins un événement du suivi l'utilise. Le compteur d'utilisation
s'appuie sur `COLONNES_UTILISATION` (toutes les colonnes de
`suivi_activite` qui référencent la table concernée, ex. `canal_id` et
`canal2_id` pour `canal`).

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
  utilisée par aucun événement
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
  événement porte l'attribut `disabled`
- **AND** le bouton « Retirer » d'une valeur non utilisée reste actif

#### Scenario: Une valeur utilisée dans deux colonnes est comptée

- **WHEN** un événement a `canal_id = mail` et un autre a `canal2_id = mail`
- **THEN** `compter_utilisation("canal", "mail")` retourne 2
- **AND** le retrait de « mail » est refusé
