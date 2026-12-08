# Proposal

## Why

L'en-tête de l'application pointe aujourd'hui vers la documentation et le
CHANGELOG **publiés sur GitHub** (markdown brut rendu par le site). La
lisibilité y est médiocre et la consultation dépend du réseau : l'utilisatrice
devrait pouvoir lire une documentation proprement mise en forme **localement**,
comme n'importe quelle page de l'application.

## What Changes

- Ajout d'un script de génération (`outils/generer_html.py`) qui convertit
  toute la documentation markdown du projet — le `README.md` racine, les
  volets `documentation/technique/` et `documentation/utilisateur/` ainsi
  que `CHANGELOG.md` — en pages HTML autonomes.
- Les fichiers HTML générés sont **commités dans le dépôt** à côté des
  sources markdown, dans un répertoire dédié (par ex. `documentation/html/`).
- L'application web sert localement ces pages HTML via des routes dédiées.
- **BREAKING** (comportement observable) : les liens « changements » et
  « documentation » de l'en-tête ne pointent plus vers github.com mais vers
  les pages HTML locales servies par l'application.

## Capabilities

### New Capabilities

- `documentation-html` : génération et service local des versions HTML de la
  documentation (volets technique et utilisateur) et du CHANGELOG, produites
  par un script à partir des sources markdown et servies par l'application.

### Modified Capabilities

- `acces-documentation` : le lien « documentation » de l'en-tête ne pointe plus
  vers GitHub mais vers la page HTML locale de la table des matières du volet
  utilisateur ; le lien « changements » pointe vers la page HTML locale du
  CHANGELOG. L'ouverture reste dans un nouvel onglet.

## Impact

- **Nouvelles dépendances** : une bibliothèque de conversion markdown → HTML
  (ex. `markdown`) ajoutée à `pyproject.toml`.
- **Nouveau script** : `outils/generer_html.py` (à exécuter à chaque mise à
  jour de la documentation ou du CHANGELOG, les HTML étant commités).
- **Web** : `src/kpi/web/routes.py` — remplacement des URL GitHub par des
  routes locales de service des pages HTML ; gabarit `base.html` inchangé
  (les liens passent par les mêmes variables Jinja).
- **Dépôt** : nouveau répertoire `documentation/html/` contenant les pages
  générées, commitées avec leur source markdown.
- **Tests** : adaptation des tests de l'en-tête (`test_web.py`) et nouveaux
  tests du script de génération et des routes de service.
- **Documentation** : guides technique et utilisateur mis à jour (génération,
  consultation locale).
