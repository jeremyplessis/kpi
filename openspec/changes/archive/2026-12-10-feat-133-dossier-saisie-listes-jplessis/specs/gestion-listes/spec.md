# Spec Delta

## REMOVED Requirements

### Requirement: Modification d'une prestation (nom et détail)
**Reason**: La correction vers une prestation cible existante est
désormais une fusion (migration des dossiers et événements vers la
cible, réactivation de la cible, suppression de la ligne source) au
lieu d'un refus — demandé à l'issue du test manuel de la demande 133
(« EVJF » avec détail « - » à fusionner dans « EVJF » sans détail).
**Migration**: Le scénario « Correction refusée si la prestation cible
existe » est remplacé par « Correction vers un couple existant
fusionne » ; le reste du comportement (correction nom + détail, détail
« non défini », séparateur interdit) est repris à l'identique dans le
nouveau requirement « Modification d'une prestation (nom, détail et
fusion) ».

## ADDED Requirements

### Requirement: Modification d'une prestation (nom, détail et fusion)

La page « Listes » propose une icône de modification ✏️ sur chaque
ligne de prestation : elle ouvre la correction du **nom** et du
**détail** de la prestation sélectionnée, cette ligne seulement — les
autres prestations portant le même nom ou le même détail ne changent
pas. Le détail peut être laissé vide : il vaut alors « non défini »
(l'absence de détail). Quand le couple cible existe déjà — actif ou
retiré —, la correction MUST fusionner : les dossiers et événements du
couple source migrent vers le couple cible, la cible est réactivée si
besoin et la ligne source disparaît. La correction MUST être refusée
si la source est la prestation obligatoire (fusion d'une valeur
obligatoire interdite), ou si le nom (requis) ou le détail contient le
séparateur « — » ; le détail « non défini » MUST être normalisé en
absence de détail.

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
