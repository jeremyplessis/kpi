# Proposal

## Why

L'en-tête de l'application offre déjà un lien « changements » vers le `CHANGELOG.md` publié sur GitHub, mais la documentation utilisateurice (`documentation/utilisateur/` : guides de saisie, de consultation des KPI, table des matières) n'est accessible qu'en explorant le dépôt manuellement. L'utilisatrice doit pouvoir l'atteindre en un clic depuis n'importe quelle page, sans quitter l'application.

## What Changes

- Ajout d'un lien « documentation » dans l'en-tête de toutes les pages, à côté du lien « changements », pointant vers la documentation utilisateurice publiée sur GitHub (fichier `documentation/utilisateur/README.md`, table des matières du volet).
- Construction de l'URL sur le même modèle que le lien CHANGELOG : `https://github.com/jeremyplessis/kpi/blob/<branche-courante>/documentation/utilisateur/README.md`, avec repli sur `main` si git est indisponible.
- Ouverture dans un nouvel onglet (`target="_blank"`, `rel="noopener"`), sans quitter l'application.

## Capabilities

### New Capabilities

- `acces-documentation` : accès en un clic, depuis l'en-tête de l'application, à la documentation utilisateurice publiée sur GitHub.

### Modified Capabilities

(Aucune : la capability `acces-changelog` du change archivé `2026-11-26-acces-changelog` n'a jamais été synchronisée dans `openspec/specs/`, il n'y a donc rien à modifier.)

## Impact

- `src/kpi/web/routes.py` : nouvelle méthode `_url_documentation()` sur le même modèle que `_url_changelog()`, nouvelle variable de gabarit globale `url_documentation`.
- `src/kpi/web/gabarits/base.html` : ajout du lien « documentation » dans l'en-tête, à côté du lien « changements ».
- `tests/test_web.py` : tests du rendu du lien (présence, URL, attributs).
- `CHANGELOG.md` : entrée à l'étape 8 du workflow.
- Documentation technique : mise à jour éventuelle de la page décrivant l'en-tête.
