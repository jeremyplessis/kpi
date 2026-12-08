# documentation-html Specification

## Purpose

Offrir une version HTML de toute la documentation du projet (README racine, index général, volets technique et utilisateur) et du CHANGELOG, générée par un script à partir des sources markdown, commitée dans le dépôt et servie localement par l'application pour une consultation hors ligne, mise en forme.

## Requirements

### Requirement: Génération des versions HTML

Le script de génération SHALL convertir en pages HTML autonomes tous les fichiers markdown de `documentation/` (index général, volets `technique/` et `utilisateur/`), le fichier `CHANGELOG.md` et le `README.md` à la racine du dépôt.

#### Scenario: Couverture de la génération

- **WHEN** le script de génération est exécuté sur le dépôt
- **THEN** chaque fichier `.md` de `documentation/` (index général, volets `technique/` et `utilisateur/`), ainsi que `CHANGELOG.md` et le `README.md` racine, possède une page HTML correspondante dans le répertoire des fichiers générés
- **AND** l'arborescence des pages HTML reflète celle des sources markdown

#### Scenario: Source manquante

- **WHEN** un fichier markdown listé pour la génération est absent
- **THEN** le script signale l'erreur et s'arrête sans écrire de page HTML partielle

### Requirement: Pages HTML autonomes et mises en forme

Chaque page HTML générée SHALL être autonome : elle embarque sa feuille de style, ne dépend d'aucune ressource externe au dépôt et rend le contenu markdown (titres, listes, tableaux, emphase, blocs de code, citations, émojis).

#### Scenario: Rendu du contenu markdown

- **WHEN** une page HTML générée est ouverte dans un navigateur, sans connexion réseau
- **THEN** les titres, listes, tableaux, emphases, blocs de code et citations du fichier source sont rendus avec une mise en forme lisible
- **AND** les émojis du fichier source sont conservés

#### Scenario: Navigation entre pages

- **WHEN** un document source comporte un lien relatif vers un autre document markdown couvert
- **THEN** la page HTML générée contient un lien vers la page HTML correspondante du document visé
- **AND** ce lien aboutit à une page HTML existante

### Requirement: Rendu des schémas mermaid

Les schémas mermaid des sources markdown SHALL être rendus en diagrammes dans les pages HTML, par une bibliothèque JavaScript embarquée dans le répertoire des pages générées, sans accès réseau.

#### Scenario: Schéma rendu en diagramme

- **WHEN** une page HTML contenant un bloc de code mermaid est ouverte dans un navigateur, sans connexion réseau
- **THEN** le schéma est affiché sous forme de diagramme vectoriel et non de texte brut

#### Scenario: Bibliothèque locale

- **WHEN** la page charge la bibliothèque de rendu
- **THEN** elle la référence par un chemin relatif vers un fichier présent dans le répertoire des pages générées
- **AND** une page sans schéma mermaid ne charge pas la bibliothèque

### Requirement: Script rejouable

Le script de génération SHALL être rejouable : une nouvelle exécution sur des sources inchangées produit des fichiers identiques octet pour octet (à l'horodatage de génération près, s'il est inclus).

#### Scenario: Régénération sans différence parasite

- **WHEN** le script est exécuté deux fois de suite sans modification des sources
- **THEN** les fichiers HTML produits par la seconde exécution sont identiques à ceux de la première
- **AND** les fichiers obsolètes (dont la source markdown a disparu) sont supprimés

### Requirement: Service local par l'application

L'application SHALL servir localement les pages HTML générées via des routes dédiées, sans dépendre d'aucun accès réseau ni d'aucun service externe.

#### Scenario: Consultation locale d'une page

- **WHEN** l'utilisatrice ouvre l'URL d'une page HTML servie par l'application
- **THEN** la page s'affiche entièrement mise en forme, sans requête vers un service externe

#### Scenario: Page inexistante

- **WHEN** l'URL demandée ne correspond à aucune page HTML générée
- **THEN** l'application répond par une erreur 404 explicite
