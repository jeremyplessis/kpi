# Spec Delta

## MODIFIED Requirements

### Requirement: Listes saisissables des valeurs de référentiel dans les formulaires web

Les listes **Action du contact**, **Canal du contact**, **Provenance**,
**Action de la photographe** et **Canal de réponse** des formulaires
web (« + Dossier », ajout et modification d'événement, ré-affichage
après erreur inclus) MUST se comporter comme le champ
« Personne - Nom » : elles proposent en suggestions les valeurs
**actives** du référentiel correspondant — `action_contact` pour
« Action du contact », `action_photographe` pour « Action de la
photographe » — et une valeur absente des suggestions MUST pouvoir
être saisie directement, sans passer par l'écran « Listes ». Une
valeur retirée (`actif = 0`) n'apparaît pas dans les suggestions.

À l'enregistrement, une valeur saisie non vide est résolue ainsi :

1. si une valeur du référentiel correspond **sans tenir compte de la
   casse ni des accents**, elle est réutilisée sous son orthographe
   enregistrée (aucun quasi-doublon créé) ;
2. si cette valeur correspondante est retirée (`actif = 0`), elle est
   **réactivée** (`actif = 1`) puis réutilisée — même logique que le
   ré-ajout manuel depuis l'écran « Listes » ;
3. sinon, la valeur est **créée** dans le référentiel de la liste
   (`action_contact` ou `action_photographe` pour les actions),
   active, et utilisée pour l'événement.

Une valeur vide à la soumission retombe sur la valeur obligatoire
par défaut (voir la capability `valeurs-obligatoires`). L'import
initial depuis le classeur Excel conserve son comportement de
création automatique des valeurs inconnues, dans le référentiel de
chaque colonne.

#### Scenario: Saisie d'une action inconnue

- **WHEN** le formulaire web est soumis avec `action_public = "rdv programmé 20/02"` (valeur absente du référentiel `action_contact`)
- **THEN** l'événement est enregistré avec cette action
- **AND** la valeur est créée dans le référentiel `action_contact` (active) et apparaît dans la section « Actions du contact » de l'écran « Listes » et dans les suggestions

#### Scenario: Saisie d'une action connue

- **WHEN** le formulaire web est soumis avec `action_public = "Demande"` (valeur active du référentiel `action_contact`)
- **THEN** l'événement est enregistré normalement

#### Scenario: Une même valeur peut exister dans les deux listes

- **GIVEN** la valeur « Devis » existe dans `action_contact` et dans
  `action_photographe`
- **WHEN** le formulaire est soumis avec
  `action_public = "Devis"` puis `action_photographe = "devis"`
- **THEN** chaque colonne résout la valeur de son propre référentiel
  (orthographe enregistrée, aucun quasi-doublon créé)

#### Scenario: Saisie avec casse ou accents différents

- **GIVEN** le référentiel `canal` contient « Instagram »
- **WHEN** le formulaire est soumis avec `canal = "instagram"`
- **THEN** l'événement est enregistré avec le canal « Instagram » (orthographe enregistrée)
- **AND** aucune nouvelle valeur n'est créée dans le référentiel `canal`

#### Scenario: Action retirée de la liste

- **GIVEN** une valeur de `action_photographe` retirée (`actif = 0`) depuis l'écran « Listes »
- **WHEN** le formulaire est soumis avec cette valeur en action de la photographe
- **THEN** la valeur est réactivée (`actif = 1`) et l'événement est enregistré avec elle
- **AND** la valeur réapparaît dans la section « Actions de la photographe » de l'écran « Listes » et dans les suggestions

#### Scenario: Valeur vide à la soumission

- **WHEN** le formulaire est soumis avec `canal` vide (POST forgé)
- **THEN** l'événement est enregistré avec la valeur obligatoire « canal non défini » (comportement 133 inchangé)

#### Scenario: Import Excel avec valeur inconnue

- **WHEN** l'import initial rencontre une action absente du référentiel de sa colonne (contact ou photographe)
- **THEN** la valeur est créée dans le référentiel de cette colonne (comportement historique conservé, adapté aux deux listes)

### Requirement: Nettoyage des valeurs one-shot du référentiel `action`

Les valeurs des référentiels `action_contact` et
`action_photographe` utilisées par un seul événement et
manifestement saisies pour une seule occasion (ex. « rdv programmé
20/02 », « Ghost ») MUST être retirées de leur liste (`actif = 0`),
les événements qui les référencent restant inchangés et continuant
d'afficher la valeur.

#### Scenario: Retrait d'une valeur one-shot

- **WHEN** l'utilisatrice retire « rdv programmé 20/02 » depuis l'écran Listes
- **THEN** la valeur passe à `actif = 0` et n'apparaît plus dans les listes déroulantes
- **AND** les événements qui la référencent l'affichent toujours

### Requirement: Pré-remplissage du formulaire pour une personne existante

Quand la page de saisie est ouverte depuis l'écran d'un dossier, les
champs canal, provenance et canal de réponse MUST être pré-remplis avec
les valeurs du **dernier événement** de la personne du dossier (dernier
au sens date puis ordre de saisie).

#### Scenario: Valeurs par défaut des champs non repris

- **WHEN** la page de saisie est ouverte depuis l'écran d'un dossier
- **THEN** la date vaut aujourd'hui et le commentaire est vide
- **AND** l'action du contact vaut « Demande » et l'action de la
  photographe vaut « Réponse »
- **AND** les champs sans valeur reprise prennent leur valeur
  obligatoire par défaut (« canal non défini » pour les canaux,
  « provenance non définie » pour la provenance), et aucune liste du
  formulaire ne propose l'option « — »
- **AND** la personne, le téléphone, l'email et la prestation ne sont
  plus pré-remplis : ces champs n'existent plus dans le formulaire
  d'événement (portés par le dossier)

#### Scenario: Enchaînement sur la même personne

- **WHEN** l'utilisateurice enregistre un événement pour « Alice Grare »
  puis ouvre « Nouvel événement » depuis le dossier d'Alice
- **THEN** le formulaire s'ouvre avec canal / provenance / canal de
  réponse égaux à ceux du dernier événement d'Alice Grare
- **AND** aucun champ personne ni prestation n'apparaît

#### Scenario: Personne sans événement

- **WHEN** la page de saisie est ouverte depuis un dossier dont la
  personne n'a aucun événement antérieur
- **THEN** seul le champ date est pré-rempli (aujourd'hui), le
  commentaire est vide
- **AND** l'action du contact vaut « Demande », l'action de la
  photographe vaut « Réponse », les canaux valent
  « canal non défini » et la provenance vaut
  « provenance non définie »

#### Scenario: Dernier événement sans canal

- **GIVEN** un dernier événement sans canal du contact (colonne NULL)
- **WHEN** la page de saisie est ouverte depuis l'écran de son dossier
- **THEN** la liste « Canal du contact » sélectionne
  « canal non défini », et l'option « — » n'est pas proposée
