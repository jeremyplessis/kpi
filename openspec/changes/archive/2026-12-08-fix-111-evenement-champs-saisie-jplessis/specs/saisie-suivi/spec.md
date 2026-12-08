# Spec Delta

## ADDED Requirements

### Requirement: Champs personne et prestation absents du formulaire d'événement

Le formulaire d'événement — ajout (`/evenements`), modification
(`/evenements/{id}/modifier`) et ré-affichage après erreur — ne comporte
pas de champs « Personne », « Téléphone », « Email », « Prestation » ni
« Détail » : l'identité (personne, coordonnées) et la prestation sont
portées par le dossier. À l'ajout, la personne enregistrée est celle du
dossier d'ouverture et la prestation de la ligne est reprise du dossier.
À la modification, la personne et la prestation stockées sont conservées
telles quelles.

#### Scenario: Ajout depuis l'écran d'un dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert depuis l'écran
  d'un dossier puis enregistré
- **THEN** aucun champ personne, téléphone, email, prestation ni détail
  n'apparaît dans le formulaire
- **AND** l'événement enregistré porte la personne du dossier

#### Scenario: Aucune création de personne depuis l'événement

- **WHEN** un événement est enregistré depuis l'écran d'un dossier
- **THEN** aucune personne n'est créée ni modifiée par ce
  enregistrement (la personne du dossier est utilisée telle quelle)

#### Scenario: Prestation reprise du dossier

- **WHEN** un événement est ajouté à un dossier dont la prestation est
  « Mariage — Samedi »
- **THEN** la ligne enregistrée porte la prestation du dossier
- **AND** un dossier sans prestation donne un événement sans prestation

#### Scenario: Modification sans toucher à l'identité

- **WHEN** un événement existant est modifié (date, actions, commentaire)
- **THEN** sa personne stockée et sa prestation stockée restent
  inchangées

### Requirement: Ajout d'événement limité au contexte d'un dossier

L'écran « Nouvel événement » n'est accessible que depuis l'écran d'un
dossier : le paramètre `?dossier=N` est obligatoire et doit désigner un
dossier existant. Sans paramètre, la page renvoie à la liste des
dossiers ; un identifiant inconnu répond 404. L'enregistrement
(`POST /evenements`) sans dossier valide est refusé de la même façon.

#### Scenario: Ouverture sans paramètre de dossier

- **WHEN** la page `/evenements/nouveau` est demandée sans paramètre
  `dossier` (ou avec un paramètre vide)
- **THEN** la liste des dossiers (« / ») est affichée, sans formulaire

#### Scenario: Dossier inconnu

- **WHEN** la page `/evenements/nouveau?dossier=999` est demandée pour
  un dossier inexistant
- **THEN** la page répond avec une erreur 404

#### Scenario: Enregistrement sans dossier

- **WHEN** le formulaire est envoyé en `POST /evenements` sans champ
  « dossier » valide
- **THEN** aucun événement n'est enregistré et l'utilisateurice est
  ramenée à la liste des dossiers

## MODIFIED Requirements

### Requirement: Champ Dossier absent du formulaire d'événement

Le formulaire d'événement — ajout (`/evenements`), modification
(`/evenements/{id}/modifier`) et ré-affichage après erreur — ne comporte
pas de champ « Dossier » : le rattachement au dossier n'est pas une
information de saisie. À l'ajout, l'événement est toujours créé depuis
l'écran d'un dossier et y est rattaché ; il n'existe plus de saisie
« sans dossier précisé » depuis le web (les règles automatiques
d'ouverture et de rattachement restent la règle de l'import initial et
du rattachement rétroactif — voir la capability `contacts-dossiers`).
À la modification, le dossier stocké de l'événement est conservé tel
quel.

#### Scenario: Ajout d'un événement

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Modification d'un événement

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ré-affichage après erreur

- **WHEN** le formulaire est soumis avec une erreur de validation et
  ré-affiché avec les valeurs saisies
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ajout depuis l'écran d'un dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert depuis l'écran
  d'un dossier (paramètre `?dossier=N`)
- **THEN** aucun champ dossier n'apparaît dans le formulaire
- **AND** l'événement enregistré est rattaché à ce dossier

#### Scenario: Modification sans changement de dossier

- **WHEN** un événement rattaché à un dossier est modifié (date, action,
  commentaire, etc.)
- **THEN** l'événement reste rattaché au même dossier
- **AND** si l'événement n'était rattaché à aucun dossier, il en reste
  détaché

### Requirement: Pré-remplissage du formulaire pour une personne existante

Quand la page de saisie est ouverte depuis l'écran d'un dossier, les
champs canal, provenance et canal de réponse sont pré-remplis avec les
valeurs du **dernier événement** de la personne du dossier (dernier au
sens date puis ordre de saisie). La date vaut aujourd'hui, les actions
et le commentaire sont vides. La personne, le téléphone, l'email et la
prestation ne sont plus pré-remplis : ces champs n'existent plus dans le
formulaire d'événement (portés par le dossier).

#### Scenario: Enchaînement sur la même personne

- **WHEN** l'utilisateurice enregistre un événement pour « Alice Grare »
  puis ouvre « Nouvel événement » depuis le dossier d'Alice
- **THEN** le formulaire s'ouvre avec canal / provenance / canal de
  réponse égaux à ceux du dernier événement d'Alice Grare
- **AND** aucun champ personne ni prestation n'apparaît

#### Scenario: Personne sans événement

- **WHEN** la page de saisie est ouverte depuis un dossier dont la
  personne n'a aucun événement antérieur
- **THEN** seul le champ date est pré-rempli (aujourd'hui), les autres
  champs sont vides

### Requirement: Pas de doublon de personne à la saisie

Deux noms qui ne diffèrent que par la casse, les accents ou les espaces
sont considérés comme la même personne. Cette règle s'applique aux
formulaires de dossier (« + Dossier » à la création, modification du
dossier ensuite) : si le nom saisi (normalisé) correspond à une personne
active existante, c'est cette personne qui est utilisée, aucune nouvelle
ligne n'est créée dans `personne`, et l'utilisateurice en est informée.
Le formulaire d'événement ne saisit plus de nom : il ne crée ni ne
réutilise aucune personne.

#### Scenario: Nom saisi avec casse différente

- **WHEN** le formulaire « + Dossier » est soumis avec
  `personne = "justine têtu"` alors que « Justine Têtu » existe
- **THEN** le dossier est rattaché à la personne « Justine Têtu »
  existante
- **AND** aucune nouvelle personne n'est créée

#### Scenario: Nouveau nom

- **WHEN** le formulaire « + Dossier » est soumis avec un nom sans
  équivalent normalisé
- **THEN** une nouvelle personne est créée (comportement inchangé)

#### Scenario: Le formulaire d'événement ne crée personne

- **WHEN** un événement est enregistré depuis l'écran d'un dossier
- **THEN** la table `personne` est inchangée par cet enregistrement

### Requirement: Effacement local des champs par « Tout effacer »

Sur le formulaire d'événement (ajout comme modification), « Tout effacer »
DOIT vider uniquement les champs « Action du contact », « Canal du
contact », « Provenance », « Action de la photographe », « Canal de
réponse » et « Commentaire », sans recharger la page ni quitter le
formulaire. Le champ date, y compris sa valeur du jour, DOIT rester
inchangé, ainsi que le champ caché « dossier » qui porte le rattachement.

#### Scenario: Effacement sur le formulaire d'ajout depuis un dossier

- **WHEN** l'utilisateurice ouvre « Ajouter un événement » depuis
  l'écran d'un dossier et clique « Tout effacer »
- **THEN** les six champs (action du contact, canal du contact,
  provenance, action de la photographe, canal de réponse, commentaire)
  sont vidés, sans changement de page
- **AND** la date reste remplie comme avant le clic

#### Scenario: Effacement sur le formulaire de modification

- **WHEN** l'utilisateurice ouvre la modification d'un événement
  rattaché à un dossier et clique « Tout effacer »
- **THEN** les six champs sont vidés, sans changement de page
- **AND** l'utilisateurice reste sur le formulaire de modification

#### Scenario: Le rattachement au dossier est conservé

- **WHEN** l'utilisateurice clique « Tout effacer » sur le formulaire
  d'ajout ouvert depuis l'écran d'un dossier puis enregistre
  l'événement
- **THEN** l'événement est rattaché à ce dossier (le champ caché
  « dossier » n'a pas été vidé)

#### Scenario: Le lien « Fermer » n'est pas affecté

- **WHEN** « Tout effacer » vide les champs du formulaire
- **THEN** le lien « Fermer » conserve son retour contextuel (écran du
  dossier, ou liste des dossiers sans dossier)
