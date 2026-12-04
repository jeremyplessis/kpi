# Proposal: Correction du lanceur KPI.command (déplacement du dossier)

## Why

Le virtualenv `.venv` n'est pas déplaçable : le script d'entrée `.venv/bin/kpi`
embarque le chemin absolu du projet dans son shebang, et `.venv/pyvenv.cfg`
enregistre le chemin de création. Si le dossier du projet est déplacé ou
renommé, `KPI.command` échoue (le shebang pointe vers l'ancien emplacement) et
la seule issue actuelle est une reconstruction manuelle du virtualenv.

Par ailleurs, la logique actuelle de mise à jour des dépendances (stamp
SHA-256 de `pyproject.toml` + `pip install -e .`) est lente à la première
installation (~1-2 min) et fragile.

**Décision actée** : passer à [uv](https://docs.astral.sh/uv/). L'installation
d'uv sur macOS tient en une commande officielle autonome
(`curl -LsSf https://astral.sh/uv/install.sh | sh`, sans Rust ni Python
requis), ce qui valide la condition posée. `uv sync` recrée ou répare le
virtualenv en quelques secondes depuis son cache, ce qui rend le déplacement
du dossier transparent pour l'utilisatrice.

## What Changes

- **Modifié** : `KPI.command` utilise uv au lieu de pip :
  - détection d'uv ; s'il est absent, **installation automatique** via
    l'installateur officiel (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
    puis poursuite du lancement ; en cas d'échec de l'installation (hors
    ligne), affichage de la commande à jouer manuellement et arrêt propre. Préciser à l'utilisateurice que le fait d'être en ligne permettra de relancer l'installation sans échec ;
  - `uv sync` remplace la création de venv + le stamp pyproject + `pip install`
    (il crée, met à jour ou répare `.venv`, y compris après un déplacement) ;
  - lancement via `.venv/bin/kpi` (valide après `uv sync`), avec repli
    explicite si la synchronisation échoue (hors ligne).
- **Inchangé** : la mise à jour du code (`git pull` borné, ré-exécution du
  script, `KPI_SANS_MISE_A_JOUR=1`) reste identique.
- **Modifié** : `tests/test_lanceur.py` — le harnais simule un faux binaire
  `uv` (journalisant ses appels) au lieu des faux `pip`/`kpi` ; nouveaux tests
  (uv absent, venv recréé après déplacement simulé, repli hors ligne).
- **Modifié** : documentation — README (mise en route avec uv), volet
  technique (nouvelle fiche sur le lanceur et uv), volet utilisateur si le
  lancement y est décrit.

### Hors périmètre

- Pas de migration de la base SQLite ni de modification de l'application
  Python (`src/`) : le problème est purement celui du lanceur.
- Pas de bascule de l'outillage de développement vers uv (tests, pycodestyle
  restent joués avec `.venv/bin/python`) — seule la mise en route documentée
  évolue.
- Pas de vérification de signature ou de hash du bundle téléchargé par
  l'installateur officiel : le script pipe `curl` vers `sh` depuis
  `https://astral.sh` (décision assumée de l'utilisatrice).
