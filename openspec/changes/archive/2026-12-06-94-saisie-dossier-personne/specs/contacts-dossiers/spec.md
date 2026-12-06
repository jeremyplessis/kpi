# Spécification delta: Remontée automatique des informations de la personne dans « + Dossier »

Capability: `contacts-dossiers`

## MODIFIED Requirements

### Requirement: Bouton « + Dossier » (R1)

Le bouton principal de l'écran « Evénements » est « + Dossier ». Il ouvre
un formulaire composite en trois blocs : personne, prestation, premier
événement obligatoire.

- **Personne** : si elle existe déjà, ses informations (téléphone,
  email, statut dérivé) remontent automatiquement dans les champs
  dès que le nom est reconnu (voir le requirement « Remontée
  automatique des informations d'une personne connue ») ; à la
  validation, un téléphone ou un email non vide met à jour ses
  coordonnées, un champ vide les laisse inchangées. Si elle est
  nouvelle, les champs nom, téléphone, email et statut
  (prospect ou client) sont saisis et enregistrés. Le champ statut
  alimente le `statut_contact` du premier événement.
- **Prestation** : le nom se choisit dans le référentiel ; une valeur
  inconnue déclenche la saisie guidée du détail. Le couple (nom, détail)
  est enregistré sur le dossier.
- **Premier événement (obligatoire)** : date (défaut : date du jour),
  action du contact (défaut : Demande), canal du contact (vide par défaut),
  provenance (vide par défaut), action photographe, canal de réponse,
  commentaire. Les validations actuelles s'appliquent (listes fermées,
  origine vérifiée).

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

## ADDED Requirements

### Requirement: Remontée automatique des informations d'une personne connue

Dans le formulaire « + Dossier », dès que le nom saisi correspond à
une personne connue (comparaison par nom normalisé, même règle que
l'anti-doublon), les champs téléphone, email et statut se remplissent
automatiquement à l'écran avec les informations enregistrées de
cette personne. Les champs restent éditables ; si le nom ne
correspond plus à une personne connue, les trois champs redeviennent
vides.

#### Scenario: Personne connue reconnue

- **WHEN** l'utilisatrice saisit dans le champ nom une valeur dont le
  nom normalisé correspond à une personne connue (par exemple
  « justine tetu » pour « Justine Têtu »)
- **THEN** les champs téléphone, email et statut affichent
  automatiquement le téléphone, l'email et le statut dérivé de cette
  personne

#### Scenario: Statut dérivé d'une personne devenue cliente

- **WHEN** le nom saisi correspond à une personne dont la date de
  passage client est renseignée
- **THEN** le champ statut affiche « client », quel que soit le statut
  de son dernier événement

#### Scenario: Nom redevenu inconnu

- **WHEN** l'utilisatrice modifie le nom de façon qu'il ne corresponde
  plus à aucune personne connue
- **THEN** les champs téléphone, email et statut sont vidés et
  redeviennent saisissables pour une nouvelle personne
