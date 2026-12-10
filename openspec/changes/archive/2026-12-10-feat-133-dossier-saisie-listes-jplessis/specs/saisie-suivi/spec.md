# Spec Delta

## MODIFIED Requirements

### Requirement: Pré-remplissage du formulaire pour une personne existante

Quand la page de saisie est ouverte depuis l'écran d'un dossier, les
champs canal, provenance et canal de réponse sont pré-remplis avec les
valeurs du **dernier événement** de la personne du dossier (dernier au
sens date puis ordre de saisie). La date vaut aujourd'hui et le
commentaire est vide ; l'action du contact vaut « Demande » ; les champs
sans valeur reprise prennent leur valeur obligatoire par défaut
(« canal non défini » pour les canaux, « provenance non définie » pour
la provenance et « action non définie » pour l'action de la photographe), et aucune liste du formulaire ne propose
l'option « — ». La personne, le téléphone, l'email et la prestation ne
sont plus pré-remplis : ces champs n'existent plus dans le formulaire
d'événement (portés par le dossier).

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
- **AND** l'action du contact vaut « Demande », les canaux valent
  « non défini », la provenance et l'action de la photographe valent
  « non définie »

#### Scenario: Dernier événement sans canal

- **GIVEN** un dernier événement sans canal du contact (colonne NULL)
- **WHEN** la page de saisie est ouverte depuis l'écran de son dossier
- **THEN** la liste « Canal du contact » sélectionne
  « canal non défini », et l'option « — » n'est pas proposée

### Requirement: Effacement local des champs par « Tout effacer »

Sur le formulaire d'événement (ajout comme modification), « Tout effacer »
DOIT réinitialiser uniquement les champs « Action du contact », « Canal
du contact », « Provenance », « Action de la photographe », « Canal de
réponse » et « Commentaire » à leurs valeurs par défaut — « Demande »
pour l'action du contact, « non défini » pour les canaux, « non
définie » pour la provenance et l'action de la photographe, commentaire
vide —, sans recharger la page ni quitter le formulaire. Le champ date,
y compris sa valeur du jour, DOIT rester inchangé, ainsi que le champ
caché « dossier » qui porte le rattachement.

#### Scenario: Effacement sur le formulaire d'ajout depuis un dossier

- **WHEN** l'utilisateurice ouvre « Ajouter un événement » depuis
  l'écran d'un dossier et clique « Tout effacer »
- **THEN** les listes reprennent leurs valeurs par défaut (action du
  contact « Demande », canal du contact et canal de réponse
  « canal non défini », provenance « provenance non définie », action
  de la photographe « action non définie ») et le commentaire est
  vidé, sans changement de page
- **AND** la date reste remplie comme avant le clic

#### Scenario: Effacement sur le formulaire de modification

- **WHEN** l'utilisateurice ouvre la modification d'un événement
  rattaché à un dossier et clique « Tout effacer »
- **THEN** les listes reprennent leurs valeurs par défaut et le
  commentaire est vidé, sans changement de page
- **AND** l'utilisateurice reste sur le formulaire de modification

#### Scenario: Le rattachement au dossier est conservé

- **WHEN** l'utilisateurice clique « Tout effacer » sur le formulaire
  d'ajout ouvert depuis l'écran d'un dossier puis enregistre
  l'événement
- **THEN** l'événement est rattaché à ce dossier (le champ caché
  « dossier » n'a pas été vidé)

#### Scenario: Le lien « Fermer » n'est pas affecté

- **WHEN** « Tout effacer » réinitialise les champs du formulaire
- **THEN** le lien « Fermer » conserve son retour contextuel (écran du
  dossier, ou liste des dossiers sans dossier)
