# Spec Delta

## MODIFIED Requirements

### Requirement: Retrait interdit pour une valeur utilisée (D75)

Une valeur d'un référentiel (canal, provenance, statut_contact,
prestation, action) ou une valeur décomposée de prestation (un nom, un
détail) **ne peut pas être retirée** (MUST NOT) de sa liste tant qu'au
moins un événement du suivi ou un dossier l'utilise. Une valeur
décomposée est
utilisée si au moins un couple (nom, détail) qui la porte est référencé
par un événement ou un dossier : son compteur d'utilisation additionne
les utilisations des couples qui la portent. Retirer un nom ou un détail
non utilisé désactive **tous** les couples actifs portant cette valeur,
qui disparaît alors des listes et des déroulantes. Le référentiel
`detail_prestation` n'existe pas : les valeurs décomposées sont dérivées
des couples de la table `prestation`.

La protection existe à deux niveaux :

- le repository de référentiels lève une erreur explicite si la valeur
  est utilisée (garde-fou applicable à toute couche) ;
- la route de retrait refuse la demande avec un message d'erreur
  explicite et n'écrit aucun changement en base.

#### Scenario: Retrait refusé côté web pour une valeur utilisée

- **WHEN** l'utilisatrice soumet le retrait de `canal` / « mail »
  alors qu'un événement utilise « mail »
- **THEN** la réponse redirige vers `/listes` avec un message d'erreur
  « Impossible de retirer « mail » : 1 événement(s) l'utilisent encore. »
- **AND** la valeur « mail » est toujours active (`actif = 1`) dans la table `canal`
- **AND** la page `/listes` affiche ce message dans un bandeau d'erreur

#### Scenario: Retrait autorisé pour une valeur non utilisée

- **WHEN** l'utilisatrice soumet le retrait d'une valeur
  utilisée par aucun événement ni dossier
- **THEN** la valeur passe à `actif = 0` et disparaît de `/listes`
- **AND** le message « retiré de la liste » s'affiche dans un bandeau de succès

#### Scenario: Garde-fou repository

- **WHEN** le repository de référentiels est invité à retirer « mail »
  du référentiel `canal` alors qu'un événement référence « mail »
- **THEN** une erreur explicite est levée (avec le nombre d'utilisations)
- **AND** la base est inchangée

#### Scenario: Bouton Retirer désactivé dans l'interface

- **WHEN** la page `/listes` est affichée
- **THEN** le bouton « Retirer » d'une valeur utilisée par au moins un
  événement ou un dossier porte l'attribut `disabled`
- **AND** le bouton « Retirer » d'une valeur non utilisée reste actif

#### Scenario: Une valeur utilisée dans deux colonnes est comptée

- **WHEN** un événement a `canal_id = mail` et un autre a `canal2_id = mail`
- **THEN** le compteur d'utilisation de (« canal », « mail ») retourne 2
- **AND** le retrait de « mail » est refusé

#### Scenario: Une prestation utilisée par un dossier seul

- **WHEN** un dossier référence le couple (« Mariage », « Château »)
  alors qu'aucun événement ne référence ce couple
- **THEN** le retrait de ce couple est refusé et le compteur
  d'utilisation retourne au moins 1

#### Scenario: Un détail utilisé par un couple référencé

- **WHEN** un dossier référence le couple (« Mariage », « Château »)
  alors qu'aucun autre couple portant « Château » n'est utilisé
- **THEN** le retrait du détail « Château » de la liste des détails
  est refusé et son compteur d'utilisation retourne au moins 1

#### Scenario: Retrait autorisé d'un détail non utilisé

- **WHEN** l'utilisatrice retire le détail « Grossesse », utilisé par
  aucun événement ni dossier
- **THEN** tous les couples actifs portant « Grossesse » passent à
  `actif = 0`
- **AND** « Grossesse » disparaît de la liste des détails et des
  déroulantes de saisie

#### Scenario: Retrait d'un nom utilisant plusieurs détails

- **WHEN** l'utilisatrice retire le nom « Séance » alors qu'un
  événement référence le couple (« Séance », « Famille »)
- **THEN** le retrait est refusé et le compteur d'utilisation du nom
  « Séance » retourne au moins 1

### Requirement: Retrait interdit pour une valeur obligatoire

Une valeur obligatoire (117) ne DOIT pas (MUST NOT) pouvoir être retirée
de sa liste, même lorsqu'elle n'est rattachée à aucun événement ni
dossier. La protection s'applique aux deux niveaux existants du retrait :
la route web et le repository. Le renommage d'une valeur obligatoire
reste autorisé, **à l'exception du détail « non défini »** qui n'est pas
une ligne du référentiel mais l'état « sans détail » des couples : il
n'est ni retirable, ni renommable.

#### Scenario: Retrait refusé côté web pour une valeur obligatoire non utilisée

- **WHEN** l'utilisatrice soumet le retrait de `canal` / « non défini »
  alors qu'aucun événement ni dossier n'utilise « non défini »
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

#### Scenario: Renommage du détail « non défini » refusé

- **WHEN** l'utilisatrice tente de renommer le détail obligatoire
  « non défini » depuis la liste des détails
- **THEN** le renommage est refusé avec un message d'erreur explicite
- **AND** la liste des détails continue d'afficher « non défini »

## ADDED Requirements

### Requirement: Listes séparées des noms et des détails de prestation

La page « Listes » MUST présenter les prestations en deux listes
décomposées : « Noms de prestation » (noms distincts portés par les
couples actifs) et « Détails de prestation » (détails distincts portés
par les couples actifs, complétés par la valeur obligatoire
« non défini »). L'ancienne liste fusionnée « Prestations
(nom — détail) » disparaît.

#### Scenario: Affichage des deux listes

- **GIVEN** les couples actifs (« Séance », « Famille »),
  (« Séance », « Grossesse ») et (« Mariage », sans détail)
- **WHEN** la page `/listes` est affichée
- **THEN** la liste « Noms de prestation » contient « Mariage » et
  « Séance »
- **AND** la liste « Détails de prestation » contient « Famille »,
  « Grossesse » et « non défini »
- **AND** aucune liste « Prestations (nom — détail) » n'apparaît

#### Scenario: Une valeur sans couple actif disparaît

- **WHEN** tous les couples portant le détail « Grossesse » sont
  retirés
- **THEN** « Grossesse » disparaît de la liste « Détails de
  prestation » sans attendre un redémarrage

#### Scenario: Le détail « non défini » toujours présent

- **GIVEN** une base où aucun couple actif ne porte de détail
- **WHEN** la page `/listes` est affichée
- **THEN** la liste « Détails de prestation » contient « non défini »,
  marqué obligatoire

### Requirement: Ajout d'une prestation en deux champs (nom, détail)

L'ajout d'une prestation depuis la page « Listes » se fait par **deux
champs séparés** : « Nom » (requis) et « Détail » (optionnel). Le couple
(nom, détail) MUST être créé — ou réactivé s'il existait retiré ; un
ajout sans détail crée la prestation sans détail. Un nom contenant le
séparateur « — » MUST être refusé.

#### Scenario: Ajout avec un détail

- **WHEN** l'utilisatrice ajoute le nom « Séance » et le détail
  « Grossesse »
- **THEN** la prestation (« Séance », « Grossesse ») est active et
  « Grossesse » apparaît dans la liste des détails

#### Scenario: Ajout sans détail

- **WHEN** l'utilisatrice ajoute le nom « Mariage » sans détail
- **THEN** la prestation (« Mariage », sans détail) est active et
  « Mariage » apparaît dans la liste des noms

#### Scenario: Nom vide refusé

- **WHEN** l'utilisatrice soumet l'ajout sans nom
- **THEN** la demande est refusée avec un message d'erreur et aucune
  prestation n'est créée

#### Scenario: Séparateur refusé dans le nom

- **WHEN** le nom saisi contient « — »
- **THEN** la demande est refusée avec un message d'erreur explicitant
  que le nom ne peut pas contenir le séparateur « — »

#### Scenario: Réactivation d'un couple retiré

- **GIVEN** la prestation (« Séance », « Grossesse ») précédemment
  retirée
- **WHEN** l'utilisatrice ajoute le nom « Séance » et le détail
  « Grossesse »
- **THEN** la prestation est réactivée sans création de doublon

### Requirement: Renommage d'un nom ou d'un détail propagé aux couples

Renommer un nom ou un détail MUST corriger cette valeur dans **tous**
les couples qui la portent, actifs comme inactifs ; les événements et
dossiers existants suivent le changement sans être touchés. Le renommage
MUST être refusé s'il créerait un couple déjà existant.

#### Scenario: Renommage d'un nom dans tous les couples

- **GIVEN** les couples (« Séance », « Famille ») et
  (« Séance », « Grossesse »)
- **WHEN** l'utilisatrice renomme le nom « Séance » en « Séances »
- **THEN** les deux couples portent le nom « Séances »
- **AND** un dossier référençant l'ancien couple affiche
  « Séances — Famille »

#### Scenario: Renommage d'un détail dans tous les couples

- **GIVEN** les couples (« Séance », « Famille ») et
  (« Mariage », « Famille »)
- **WHEN** l'utilisatrice renomme le détail « Famille » en « Familles »
- **THEN** les deux couples portent le détail « Familles »

#### Scenario: Collision refusée

- **GIVEN** les couples (« Séance », « Famille ») et
  (« Mariage », « Famille »)
- **WHEN** l'utilisatrice renomme le nom « Séance » en « Mariage »
- **THEN** le renommage est refusé car le couple (« Mariage »,
  « Famille ») existe déjà
- **AND** la base est inchangée
