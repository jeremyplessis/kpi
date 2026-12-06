# Spécification delta: Formulaire de saisie en pleine largeur

Capability: `saisie-suivi`

## ADDED Requirements

### Requirement: Formulaire d'événement en pleine largeur

L'écran de formulaire d'événement — qu'il s'agisse de l'ajout
(`/evenements`), de la modification (`/evenements/{id}/modifier`) ou
du ré-affichage après erreur de validation — occupe toute la largeur
de l'interface : la carte du formulaire s'étend sur l'ensemble du
conteneur de page (largeur maximale de la charte, 1240 px). Les
grilles internes de champs s'organisent automatiquement sur
plusieurs colonnes selon la largeur disponible. L'ancienne disposition
à deux colonnes (colonne de saisie étroite réservée au formulaire)
n'est plus utilisée : aucune classe `disposition`, `colonne-saisie`
ou `colonne-liste` ne figure dans le rendu de ces écrans.

#### Scenario: Écran de modification en pleine largeur

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** la carte du formulaire s'étend sur toute la largeur du
  conteneur de page, et le rendu ne contient ni `class="disposition"`
  ni `colonne-saisie`

#### Scenario: Écran de nouvel événement en pleine largeur

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** la carte du formulaire s'étend sur toute la largeur du
  conteneur de page, comme l'écran de modification

#### Scenario: Ré-affichage après erreur

- **WHEN** le formulaire est soumis avec une erreur de validation et
  ré-affiché (statut 400)
- **THEN** la mise en page reste identique : formulaire en pleine
  largeur, bandeaux (succès, info, erreurs) au-dessus de la carte

#### Scenario: Champs répartis sur la largeur

- **WHEN** l'écran du formulaire est affiché sur un écran large
- **THEN** les champs de chaque groupe (`fieldset`) s'affichent
  côte à côte sur plusieurs colonnes (grille `auto-fit` avec largeur
  minimale de 210 px par champ) au lieu de s'empiler en colonne

#### Scenario: Non-régression des autres écrans

- **WHEN** les autres écrans de l'application sont affichés (liste
  des dossiers, écran d'un dossier, consultation des KPI)
- **THEN** leur mise en page est inchangée
