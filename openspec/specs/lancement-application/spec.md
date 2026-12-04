# Spécification du lancement de l'application

## Purpose

Le lanceur `KPI.command` démarre l'application quoi qu'il arrive : premier
lancement sur une machine neuve, déplacement du dossier du projet, réseau
absent, dépôt distant injoignable. Il s'appuie sur uv pour préparer
l'environnement virtuel `.venv` (création, mise à jour, réparation), ce qui
rend le déplacement du dossier transparent pour l'utilisatrice.

## Requirements

### Requirement: Le lanceur s'appuie sur uv

`KPI.command` utilise uv pour obtenir et maintenir l'environnement virtuel
`.venv` : la commande `uv sync` (dépendances d'exécution uniquement) crée,
met à jour ou répare l'environnement à chaque lancement. La mise à jour du
code (`git fetch` borné + `git pull --ff-only`, ré-exécution du script,
`KPI_SANS_MISE_A_JOUR=1`) précède la synchronisation.

#### Scenario: Premier lancement (pas de .venv)

- **WHEN** `KPI.command` est lancé et `.venv` n'existe pas
- **THEN** `uv sync` est exécuté, l'environnement est créé, l'application démarre

#### Scenario: Lancement avec tout à jour

- **WHEN** le code est à jour et l'environnement est synchronisé
- **THEN** aucun `git pull` n'a lieu, l'application est lancée une seule fois

### Requirement: uv est installé automatiquement s'il est absent

Si uv n'est pas présent sur la machine (PATH, `~/.local/bin`, `~/.cargo/bin`),
`KPI.command` exécute l'installateur officiel autonome
(`curl -LsSf https://astral.sh/uv/install.sh | sh`), augmente son PATH avec
les emplacements d'installation, relance la localisation, puis poursuit le
lancement normalement. L'installation échouée (hors ligne, pas de `curl`)
produit un message avec la commande à jouer manuellement et un arrêt propre,
sans lancement de l'application ; le message précise qu'un simple
relancement de `KPI.command` une fois en ligne rejouera l'installation
automatiquement.

#### Scenario: uv absent, installation réussie

- **WHEN** `KPI.command` est lancé et uv est absent de la machine
- **THEN** l'installateur officiel est exécuté, uv est localisé dans son
  emplacement d'installation, puis `uv sync` et l'application démarrent

#### Scenario: uv absent, installation impossible

- **WHEN** l'installateur officiel échoue (hors ligne)
- **THEN** le script affiche la commande d'installation manuelle, n'exécute
  aucun lancement, et s'arrête proprement

#### Scenario: uv absent du PATH mais déjà installé

- **WHEN** uv est présent dans `~/.local/bin` mais pas sur le PATH du script
- **THEN** le script l'utilise sans relancer l'installation

### Requirement: Le lanceur survit au déplacement du dossier

Un virtualenv déplacé (shebang obsolète dans `.venv/bin/kpi`) est détecté et
réparé par `uv sync` sans intervention manuelle : l'environnement invalide
est reconstruit et l'application démarre depuis le nouvel emplacement.

#### Scenario: Dossier déplacé

- **WHEN** le dossier du projet est déplacé (ou renommé) et `KPI.command`
  est lancé depuis le nouvel emplacement
- **THEN** `uv sync` reconstruit l'environnement et l'application démarre

#### Scenario: Synchronisation impossible (hors ligne)

- **WHEN** `uv sync` échoue et un `.venv/bin/kpi` fonctionnel existe
- **THEN** un avertissement s'affiche et l'application est lancée avec
  l'environnement existant
- **WHEN** `uv sync` échoue et aucun environnement utilisable n'existe
- **THEN** un message d'erreur clair s'affiche (aucun lancement silencieux)

### Requirement: KPI_SANS_MISE_A_JOUR ne désactive que la mise à jour du code

La variable `KPI_SANS_MISE_A_JOUR=1` désactive le `git pull` mais pas la
synchronisation uv, qui reste le seul moyen d'obtenir un environnement
utilisable au premier lancement.

#### Scenario: Mise à jour désactivée

- **WHEN** `KPI_SANS_MISE_A_JOUR=1` est positionné
- **THEN** aucun `git pull` n'a lieu, `uv sync` s'exécute, l'application démarre

### Requirement: Tests automatisés du lanceur

`tests/test_lanceur.py` exécute le vrai `KPI.command` dans un clone temporaire
avec un faux binaire `uv` journalisant ses appels, un `$HOME` isolé et un faux
`curl`, sans jamais toucher au dépôt ni au venv réels. Les scénarios couverts :
uv absent (installation automatique simulée et échec d'installation), premier
lancement, lancements répétés, repli hors ligne, déplacement simulé,
comportement git inchangé.

#### Scenario: Harnais isolé

- **WHEN** les tests du lanceur s'exécutent
- **THEN** aucune commande n'est exécutée contre le vrai `.venv` du projet
