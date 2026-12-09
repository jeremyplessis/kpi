# Spec Delta

## ADDED Requirements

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

### Requirement: Modification d'une prestation (nom et détail)

La page « Listes » propose une icône de modification ✏️ sur chaque
ligne de prestation : elle ouvre la correction du **nom** et du
**détail** de la prestation sélectionnée, cette ligne seulement — les
autres prestations portant le même nom ou le même détail ne changent
pas. La correction MUST être refusée si la prestation cible existe
déjà, ou si le nom (requis) ou le détail contient le séparateur
« — » ; le détail « non défini » MUST être normalisé en absence de
détail.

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

#### Scenario: Correction refusée si la prestation cible existe

- **GIVEN** les prestations (« Séance », « Famille ») et
  (« Mariage », « Famille »)
- **WHEN** l'utilisatrice corrige (« Séance », « Famille ») en
  (« Mariage », « Famille »)
- **THEN** la correction est refusée avec un message d'erreur
- **AND** la base est inchangée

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
