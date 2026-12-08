# Spec Delta

## MODIFIED Requirements

### Requirement: Lien « documentation » dans l'en-tête

L'en-tête de toutes les pages SHALL afficher, à côté du lien « changements », un lien « documentation » pointant vers la page HTML locale de la table des matières du volet `documentation/utilisateur/`, servie par l'application elle-même.

#### Scenario: Affichage de l'en-tête

- **WHEN** l'utilisatrice ouvre n'importe quelle page de l'application
- **THEN** l'en-tête affiche « Suivi d'activité (vX.Y.Z - changements · documentation) »
- **AND** le mot « documentation » est un lien cliquable
- **AND** le lien hérite de la couleur de l'en-tête (lisible mais discret)

#### Scenario: Version absente

- **WHEN** la variable `version` n'est pas définie (valeurs de test)
- **THEN** seul « Suivi d'activité » est affiché, sans parenthèse ni lien

### Requirement: Ouverture dans une nouvelle fenêtre

Les liens « documentation » et « changements » SHALL ouvrir la page visée dans un nouvel onglet du navigateur, sans quitter l'application.

#### Scenario: Clic sur « documentation »

- **WHEN** l'utilisatrice clique sur « documentation »
- **THEN** le navigateur ouvre un nouvel onglet
- **AND** cet onglet affiche la page HTML locale de la table des matières de la documentation utilisateurice, servie par l'application
- **AND** la page d'origine reste ouverte et inchangée dans l'onglet initial

#### Scenario: Clic sur « changements »

- **WHEN** l'utilisatrice clique sur « changements »
- **THEN** le navigateur ouvre un nouvel onglet
- **AND** cet onglet affiche la page HTML locale du CHANGELOG, servie par l'application
- **AND** la page d'origine reste ouverte et inchangée dans l'onglet initial

## REMOVED Requirements

### Requirement: URL pointant vers la branche courante sur GitHub

**Reason**: Les liens d'en-tête pointent désormais vers les versions HTML locales servies par l'application ; la construction d'une URL github.com à partir de la branche git courante n'a plus de raison d'être.
**Migration**: Le lien « documentation » pointe vers la route locale de la page HTML de `documentation/utilisateur/README.md` ; le lien « changements » pointe vers la route locale de la page HTML du CHANGELOG.

## ADDED Requirements

### Requirement: Lien « changements » local

Le lien « changements » de l'en-tête SHALL pointer vers la page HTML locale du CHANGELOG servie par l'application, avec `target="_blank"` et `rel="noopener"`.

#### Scenario: Construction du lien

- **WHEN** l'application construit le lien « changements »
- **THEN** son `href` désigne la route locale de la page HTML du CHANGELOG servie par l'application
- **AND** il ne contient plus `github.com`
