# acces-documentation Specification

## Purpose

Permettre à l'utilisatrice d'ouvrir la documentation utilisateurice (table des matières du volet `documentation/utilisateur/`) telle que publiée sur GitHub, dans une nouvelle fenêtre du navigateur, via un lien « documentation » placé dans l'en-tête à côté du lien « changements ».

## Requirements

### Requirement: Lien « documentation » dans l'en-tête

L'en-tête de toutes les pages SHALL afficher, à côté du lien « changements », un lien « documentation » pointant vers la documentation utilisateurice publiée sur GitHub.

#### Scenario: Affichage de l'en-tête

- **WHEN** l'utilisatrice ouvre n'importe quelle page de l'application
- **THEN** l'en-tête affiche « Suivi d'activité (vX.Y.Z - changements · documentation) »
- **AND** le mot « documentation » est un lien cliquable
- **AND** le lien hérite de la couleur de l'en-tête (lisible mais discret)

#### Scenario: Version absente

- **WHEN** la variable `version` n'est pas définie (valeurs de test)
- **THEN** seul « Suivi d'activité » est affiché, sans parenthèse ni lien

### Requirement: Ouverture dans une nouvelle fenêtre

Le lien « documentation » SHALL ouvrir la documentation dans un nouvel onglet du navigateur, sans quitter l'application.

#### Scenario: Clic sur « documentation »

- **WHEN** l'utilisatrice clique sur « documentation »
- **THEN** le navigateur ouvre un nouvel onglet
- **AND** cet onglet affiche la table des matières de la documentation utilisateurice hébergée sur GitHub
- **AND** la page d'origine reste ouverte et inchangée dans l'onglet initial

### Requirement: URL pointant vers la branche courante sur GitHub

Le lien SHALL pointer vers `https://github.com/jeremyplessis/kpi/blob/<branche-courante>/documentation/utilisateur/README.md`.

#### Scenario: Construction de l'URL

- **WHEN** l'application construit le lien
- **THEN** `<branche-courante>` est déterminée par `git rev-parse --abbrev-ref HEAD`
- **AND** si git est indisponible, le repli est la branche `main`

#### Scenario: Attributs du lien

- **WHEN** le lien est rendu dans le HTML
- **THEN** il porte `target="_blank"` et `rel="noopener"`
- **AND** son `href` contient `github.com/jeremyplessis/kpi/blob/` et se termine par `/documentation/utilisateur/README.md`
