# Spec Delta

## MODIFIED Requirements

### Requirement: Bouton « + Dossier » (R1)

Le bouton principal de l'écran « Evénements » est « + Dossier ». Il MUST
ouvrir un formulaire composite en trois blocs : personne, prestation,
premier événement obligatoire. À la validation, le dossier est créé avec
la prestation et la date du premier événement, l'événement y est
rattaché, et l'utilisateurice est redirigée vers l'écran du dossier.

#### Scenario: Contenu des trois blocs du formulaire « + Dossier »

- **WHEN** le formulaire « + Dossier » est affiché
- **THEN** il présente trois blocs :

  - **Personne** : si elle existe déjà, ses informations (téléphone,
    email, statut stocké) remontent automatiquement dans les champs
    dès que le nom est reconnu (voir le requirement « Remontée
    automatique des informations d'une personne connue ») ; à la
    validation, un téléphone ou un email non vide met à jour ses
    coordonnées, un champ vide les laisse inchangées. Si elle est
    nouvelle, les champs nom, téléphone, email et statut
    (prospect ou client) sont saisis et enregistrés. Le champ statut
    alimente le statut stocké de la personne ; il présente
    « prospect » par défaut (résolu par identité) et l'option vide
    « — » a disparu de sa liste.
  - **Prestation** : le nom se choisit dans le référentiel, avec la
    valeur obligatoire « prestation non définie » sélectionnée par
    défaut ; une valeur inconnue déclenche la saisie guidée du détail.
    Le couple (nom, détail) est enregistré sur le dossier.
  - **Premier événement (obligatoire)** : date (défaut : date du jour),
    action du contact (défaut : « Demande », liste
    « Actions du contact »), canal du contact (défaut : « canal non
    défini »), provenance (défaut : « provenance non définie »),
    action photographe (défaut : « Réponse », liste « Actions de la
    photographe »), canal de réponse (défaut : « canal non défini »),
    commentaire (vide). Les validations actuelles s'appliquent
    (listes fermées, origine vérifiée) ; l'option « — » n'est plus
    proposée par ces listes.

#### Scenario: Personne nouvelle avec premier événement

- **WHEN** « + Dossier » est validé avec une personne inconnue, une
  prestation nouvelle et le premier événement complet
- **THEN** la personne, le dossier et l'événement sont créés et liés, et
  l'écran du dossier s'affiche

#### Scenario: Personne existante réutilisée

- **WHEN** la personne saisie existe déjà
- **THEN** le dossier est créé pour cette personne, et un téléphone ou
  un email non vide saisit dans le formulaire met à jour ses
  coordonnées

#### Scenario: Coordonnées vides pour une personne existante

- **WHEN** « + Dossier » est validé pour une personne existante avec
  les champs téléphone et email vides (ou telle quelle remontés puis
  laissés vides)
- **THEN** les coordonnées enregistrées de la personne restent
  inchangées

#### Scenario: Téléphone d'une autre personne refusé

- **WHEN** « + Dossier » est validé pour une personne existante avec un
  téléphone porté par une autre personne
- **THEN** le formulaire est réaffiché avec une erreur sur le champ
  téléphone, aucun dossier n'est créé

#### Scenario: Premier événement obligatoire

- **WHEN** « + Dossier » est validé sans premier événement
- **THEN** le formulaire est réaffiché avec un message d'erreur, aucun
  dossier n'est créé

#### Scenario: Statut d'une personne nouvelle

- **WHEN** « + Dossier » est validé avec une personne inconnue et le
  statut « client »
- **THEN** la personne créée a pour statut stocké « client » et le
  premier événement n'enregistre aucun statut

#### Scenario: Défauts du formulaire affiché

- **GIVEN** le formulaire « + Dossier » affiché sans valeur saisie
- **THEN** « Prestation » sélectionne « prestation non définie »,
  « Action du contact » sélectionne « Demande », « Canal du
  contact » et « Canal de réponse » sélectionnent
  « canal non défini », « Provenance » sélectionne
  « provenance non définie » et « Action de la photographe »
  sélectionne « Réponse »
- **AND** « Statut » sélectionne « prospect » et ne propose plus
  « — »
