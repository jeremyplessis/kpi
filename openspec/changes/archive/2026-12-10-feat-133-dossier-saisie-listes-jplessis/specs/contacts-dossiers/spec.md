# Spec Delta

## MODIFIED Requirements

### Requirement: Bouton « + Dossier » (R1)

Le bouton principal de l'écran « Evénements » est « + Dossier ». Il ouvre
un formulaire composite en trois blocs : personne, prestation, premier
événement obligatoire.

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
  action du contact (défaut : Demande), canal du contact (défaut :
  « canal non défini »), provenance (défaut : « provenance non
  définie »), action photographe (défaut : « action non définie »),
  canal de réponse (défaut : « canal non défini »), commentaire
  (vide). Les validations actuelles s'appliquent (listes fermées,
  origine vérifiée) ; l'option « — » n'est plus proposée par ces
  listes.

À la validation, le dossier est créé avec la prestation et la date du
premier événement, l'événement y est rattaché, et l'utilisateurice est
redirigée vers l'écran du dossier.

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
  sélectionne « action non définie »
- **AND** « Statut » sélectionne « prospect » et ne propose plus
  « — »

### Requirement: Déroulante unique des prestations sur les formulaires de dossier

Les formulaires de dossier (création « + Dossier » et modification)
proposent une **seule déroulante « Prestation »** listant les
prestations actives : chaque prestation y porte un libellé calculé —
« Nom — Détails » si le nom et le détail sont définis, « Nom » seul
sinon (jamais « Nom — non défini »). La valeur choisie MUST être le
couple enregistré sur le dossier ; les déroulantes séparées « Nom » et
« Détail » disparaissent. Quand aucun couple n'est stocké ni saisi
(creation vierge, dossier sans prestation), la déroulante sélectionne
par défaut la valeur obligatoire « prestation non définie », et
l'option vide « — » n'est plus proposée.

#### Scenario: Libellés calculés de la liste

- **GIVEN** les prestations actives (« Séance », « Famille ») et
  (« Mariage », sans détail)
- **WHEN** le formulaire de création ou de modification d'un dossier
  est affiché
- **THEN** la déroulante « Prestation » propose « Séance — Famille »
  et « Mariage »
- **AND** aucune déroulante « Détail » séparée n'apparaît

#### Scenario: Création d'un dossier avec une prestation sans détail

- **WHEN** « + Dossier » est validé avec la prestation « Mariage »
- **THEN** la prestation du dossier est le couple (« Mariage », sans
  détail)
- **AND** la carte du dossier affiche « Mariage » seul

#### Scenario: Modification d'un dossier vers une autre prestation

- **GIVEN** un dossier dont la prestation est (« Mariage », « Château »)
- **WHEN** la prestation est modifiée en « Séance — Famille »
- **THEN** la prestation du dossier devient (« Séance », « Famille »)
- **AND** l'écran du dossier affiche « Séance — Famille »

#### Scenario: Pré-sélection de la prestation courante

- **GIVEN** un dossier dont la prestation est (« Mariage », « Château »)
- **WHEN** le formulaire de modification est affiché
- **THEN** la déroulante « Prestation » sélectionne « Mariage —
  Château »

#### Scenario: Re-affichage du formulaire après une erreur

- **GIVEN** une soumission refusée (par exemple téléphone déjà utilisé)
  avec la prestation « Séance — Famille » choisie
- **WHEN** le formulaire est ré-affiché avec les valeurs saisies
- **THEN** la déroulante « Prestation » maintient « Séance — Famille »
  sélectionnée

#### Scenario: Défaut « prestation non définie » sans prestation

- **GIVEN** un dossier sans prestation stockée
- **WHEN** le formulaire de modification est affiché
- **THEN** la déroulante « Prestation » sélectionne
  « prestation non définie », et l'option « — » n'est pas proposée
