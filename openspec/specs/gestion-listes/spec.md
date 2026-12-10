# Spécification de la gestion des listes déroulantes

## Purpose

La page « Listes » (`/listes`) permet d'ajouter, renommer et retirer les
valeurs des listes déroulantes du formulaire de saisie (canal, provenance,
statut, prestation, détail, action). Une valeur utilisée par au moins un
événement du suivi ne peut pas être retirée (demande D75) : l'intégrité
des événements existants est ainsi protégée.

## Requirements

### Requirement: Retrait interdit pour une valeur utilisée (D75)

Une valeur d'un référentiel (canal, provenance, statut_contact,
prestation, action_contact, action_photographe) MUST être interdite de
retrait de sa liste tant qu'au moins un événement du suivi ou un
dossier l'utilise.

#### Scenario: Assiette de la protection

- **WHEN** une demande de retrait est évaluée
- **THEN** les valeurs de prestation sont des couples (nom, détail) —
  une ligne de prestation est utilisée si un événement ou un dossier
  la référence
- **AND** le compteur d'utilisation s'appuie sur
  `COLONNES_UTILISATION` (toutes les colonnes de `suivi_activite` qui
  référencent la table concernée, ex. `canal_id` et `canal2_id` pour
  `canal`, `action_public_id` pour `action_contact`,
  `action_photographe_id` pour `action_photographe`, et
  `prestation_id` pour `prestation`), complété pour
  `prestation` par la colonne `dossier.prestation_id`
- **AND** le référentiel `detail_prestation` n'existe plus : le
  détail fait partie de la valeur de prestation

#### Scenario: Protection à deux niveaux

- **WHEN** une valeur utilisée fait l'objet d'une demande de retrait
- **THEN** `ReferentielRepository.retirer()` lève
  `ValeurUtiliseeError` si la valeur est utilisée (garde-fou
  applicable à toute couche)
- **AND** la route `POST /listes/retirer` refuse le retrait avec un
  message d'erreur explicite et n'écrit aucun changement en base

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

#### Scenario: Une action comptée dans sa seule liste

- **GIVEN** la valeur « Devis » existe dans `action_contact`
  (utilisée par un événement) et dans `action_photographe`
  (utilisée par aucun événement)
- **WHEN** les compteurs d'utilisation des deux listes sont évalués
- **THEN** `compter_utilisation("action_contact", "Devis")` retourne 1
  (retrait refusé) et `compter_utilisation("action_photographe",
  "Devis")` retourne 0 (retrait autorisé)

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

- **WHEN** l'utilisatrice renomme la valeur obligatoire « Demande » de
  la liste « Actions du contact » (ou « Réponse » de la liste
  « Actions de la photographe »)
- **THEN** le renommage est accepté et la valeur reste obligatoire
  (toujours active, toujours impossible à retirer)

### Requirement: Section « Prestations » décomposée en colonnes (nom, détails)

La page « Listes » présente une section « Prestations » : une ligne
par prestation, avec les colonnes « Nom », « Détails », « Utilisée
par » (événements et dossiers) et les actions. La colonne « Détails »
MUST afficher le détail de la prestation, ou « non défini » quand la
prestation n'a pas de détail ; la prestation obligatoire « non
définie » porte son badge et son bouton « Retirer » grisé. L'ancienne
liste « Prestations (nom — détail) » à champ unique disparaît.

#### Scenario: Affichage des prestations en colonnes

- **GIVEN** les prestations actives (« Séance », « Famille ») et
  (« Mariage », sans détail)
- **WHEN** la page `/listes` est affichée
- **THEN** la section « Prestations » montre une ligne
  « Séance / Famille » et une ligne « Mariage / non défini »
- **AND** chaque ligne affiche son nombre d'utilisations (événements
  et dossiers)
- **AND** la liste « Prestations (nom — détail) » n'apparaît plus

#### Scenario: Compteur d'utilisation d'une prestation

- **GIVEN** un dossier référençant la prestation (« Mariage »,
  « Château ») et aucun événement ne la portant
- **WHEN** la page `/listes` est affichée
- **THEN** la ligne de (« Mariage », « Château ») affiche au moins
  1 utilisation
- **AND** son bouton « Retirer » porte l'attribut `disabled`

#### Scenario: Prestation obligatoire protégée

- **WHEN** la page `/listes` est affichée
- **THEN** la prestation « non définie » porte le badge
  « obligatoire » et son bouton « Retirer » est désactivé


### Requirement: Ajout d'une prestation en deux champs (nom, détail)

L'ajout d'une prestation depuis la page « Listes » se fait par **deux
champs séparés** : « Nom » (requis) et « Détail » (optionnel). Le couple
(nom, détail) MUST être créé — ou réactivé s'il existait retiré ; un
ajout sans détail crée la prestation sans détail. Un nom contenant le
séparateur « — » MUST être refusé, de même qu'un détail le contenant.

#### Scenario: Ajout avec un détail

- **WHEN** l'utilisatrice ajoute le nom « Séance » et le détail
  « Grossesse »
- **THEN** la prestation (« Séance », « Grossesse ») est active et
  apparaît dans la section « Prestations »

#### Scenario: Ajout sans détail

- **WHEN** l'utilisatrice ajoute le nom « Mariage » sans détail
- **THEN** la prestation (« Mariage », sans détail) est active et sa
  colonne « Détails » affiche « non défini »

#### Scenario: Nom vide refusé

- **WHEN** l'utilisatrice soumet l'ajout sans nom
- **THEN** la demande est refusée avec un message d'erreur et aucune
  prestation n'est créée

#### Scenario: Séparateur refusé dans le nom et le détail

- **WHEN** le nom ou le détail saisi contient « — »
- **THEN** la demande est refusée avec un message d'erreur explicitant
  que le nom et le détail ne peuvent pas contenir le séparateur « — »

#### Scenario: Réactivation d'une prestation retirée

- **GIVEN** la prestation (« Séance », « Grossesse ») précédemment
  retirée
- **WHEN** l'utilisatrice ajoute le nom « Séance » et le détail
  « Grossesse »
- **THEN** la prestation est réactivée sans création de doublon

### Requirement: Modification d'une prestation (nom, détail et fusion)

La page « Listes » propose une icône de modification ✏️ sur chaque
ligne de prestation : elle MUST ouvrir la correction du **nom** et du
**détail** de la prestation sélectionnée, cette ligne seulement.

#### Scenario: Règles de la correction

- **WHEN** la correction du nom et du détail d'une prestation est
  demandée
- **THEN** les autres prestations portant le même nom ou le même
  détail ne changent pas
- **AND** le détail peut être laissé vide : il vaut alors « non
  défini » (l'absence de détail)
- **AND** quand le couple cible existe déjà — actif ou retiré —, la
  correction MUST fusionner : les dossiers et événements du couple
  source migrent vers le couple cible, la cible est réactivée si
  besoin et la ligne source disparaît
- **AND** la correction MUST être refusée si la source est la
  prestation obligatoire (fusion d'une valeur obligatoire
  interdite), ou si le nom (requis) ou le détail contient le
  séparateur « — »
- **AND** le détail « non défini » MUST être normalisé en absence de
  détail

#### Scenario: Correction du nom et du détail d'une prestation

- **GIVEN** la prestation (« Séance », « Famille »)
- **WHEN** l'utilisatrice la corrige en (« Shooting », « Familles »)
- **THEN** la prestation devient (« Shooting », « Familles »)
- **AND** un dossier la référençant affiche « Shooting — Familles »

#### Scenario: Une autre prestation du même nom ne change pas

- **GIVEN** les prestations (« Séance », « Famille ») et
  (« Séance », « Grossesse »)
- **WHEN** l'utilisatrice corrige (« Séance », « Famille ») en
  (« Shooting », « Famille »)
- **THEN** (« Séance », « Grossesse ») reste inchangée

#### Scenario: Correction vers un couple existant fusionne

- **GIVEN** les prestations (« Séance », « Famille ») et
  (« Mariage », « Famille »), un dossier et un événement référençant
  la première
- **WHEN** l'utilisatrice corrige (« Séance », « Famille ») en
  (« Mariage », « Famille »)
- **THEN** le dossier et l'événement référencent
  (« Mariage », « Famille »)
- **AND** la ligne (« Séance », « Famille ») a disparu

#### Scenario: Détail vidé vers un couple sans détail retiré

- **GIVEN** la prestation (« EVJF », « - ») active, la prestation
  (« EVJF », sans détail) retirée, et un dossier référençant la
  première
- **WHEN** l'utilisatrice corrige (« EVJF », « - ») en laissant la
  zone « Détail » vide
- **THEN** (« EVJF », sans détail) est réactivée et le dossier la
  référence
- **AND** la ligne (« EVJF », « - ») a disparu

#### Scenario: Fusion de la prestation obligatoire refusée

- **WHEN** une correction vise à fusionner la prestation obligatoire
  dans un autre couple
- **THEN** la correction est refusée et la base est inchangée

#### Scenario: Détail « non défini » à la correction

- **GIVEN** la prestation (« Mariage », « Château »)
- **WHEN** l'utilisatrice la corrige avec le nom « Mariage » et le
  détail « non défini »
- **THEN** la prestation devient (« Mariage », sans détail)
- **AND** la colonne « Détails » affiche « non défini »

#### Scenario: Séparateur refusé à la correction

- **WHEN** la correction saisit un nom ou un détail contenant « — »
- **THEN** la demande est refusée avec un message d'erreur explicitant
  que le nom et le détail ne peuvent pas contenir le séparateur
### Requirement: Deux sections d'actions sur la page « Listes »

La page « Listes » présente deux sections d'actions indépendantes —
« Actions du contact » (référentiel `action_contact`, colonne
« Action du contact » du suivi) et « Actions de la photographe »
(référentiel `action_photographe`, colonne « Action de la
photographe ») — chacune MUST proposer ajout, renommage et retrait de
ses valeurs ; l'ancienne section unique « Actions » disparaît.

#### Scenario: Affichage des deux sections

- **GIVEN** la valeur « Devis » active dans les deux listes,
  « Demande » obligatoire dans « Actions du contact » et
  « Réponse » obligatoire dans « Actions de la photographe »
- **WHEN** la page `/listes` est affichée
- **THEN** la section « Actions du contact » liste « Devis » et
  « Demande », la section « Actions de la photographe » liste
  « Devis » et « Réponse »
- **AND** « Demande » et « Réponse » portent le badge « obligatoire »
  et leur bouton « Retirer » est désactivé
- **AND** aucune section unique « Actions » n'apparaît

#### Scenario: Ajout dans une liste d'actions

- **WHEN** l'utilisatrice ajoute « Relance » dans la section
  « Actions de la photographe »
- **THEN** la valeur est créée active dans `action_photographe`
  uniquement et apparaît dans les suggestions de « Action de la
  photographe » des formulaires

#### Scenario: Retrait dans une liste d'actions

- **GIVEN** « Devis » inactive dans `action_contact` n'est utilisée
  par aucun événement en colonne contact
- **WHEN** l'utilisatrice retire « Devis » de la section
  « Actions du contact »
- **THEN** la valeur disparaît de la section et des suggestions de
  « Action du contact »
- **AND** « Devis » reste présente dans la section « Actions de la
  photographe »
