# Design: Correction du lanceur KPI.command (déplacement du dossier)

## Vue d'ensemble

Le lanceur `KPI.command` abandonne la gestion manuelle du virtualenv
(stamp SHA-256 + `pip install -e .`) au profit d'uv, qui crée, met à jour et
répare `.venv` en une commande rapide. Le déplacement du dossier projet
devient un non-sujet : `uv sync` reconstruit l'environnement en quelques
secondes depuis le cache local.

## Décisions techniques

### 1. Détection et installation automatique d'uv

```bash
uv_localiser() {
    if command -v uv >/dev/null 2>&1; then
        command -v uv
    elif [ -x "$HOME/.local/bin/uv" ]; then
        echo "$HOME/.local/bin/uv"
    elif [ -x "$HOME/.cargo/bin/uv" ]; then
        echo "$HOME/.cargo/bin/uv"
    fi
}

UV=$(uv_localiser)
if [ -z "$UV" ]; then
    echo "uv est requis : installation automatique..."
    if curl -LsSf https://astral.sh/uv/install.sh | sh; then
        export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
        UV=$(uv_localiser)
    fi
fi
if [ -z "$UV" ]; then
    echo "Installation de uv impossible (connexion ?). Installez-le manuellement :"
    echo "  curl -LsSf https://astral.sh/uv/install.sh | sh"
    echo "Une fois la connexion rétablie, un simple relancement de KPI.command"
    echo "réussira l'installation sans manipulation supplémentaire."
    # read final puis exit 1
fi
```

- **Installation automatique** en cas d'absence, via l'installateur autonome
  officiel (macOS arm64/x86_64, sans Rust ni Python requis — condition
  validée avant la décision). Décision assumée : le script pipe `curl` vers
  `sh` depuis `https://astral.sh`, sans vérification supplémentaire du
  bundle.
- Le message d'échec précise qu'être en ligne au prochain lancement suffira :
  l'installation sera rejouée automatiquement, sans manipulation manuelle.
- Après installation, uv se trouve dans `~/.local/bin` (ou `~/.cargo/bin`
  pour les anciennes installations), **absent du PATH du script en cours** :
  le PATH est augmenté puis la localisation relancée, et le script utilise
  le chemin résolu plutôt que de supposer `uv` sur le PATH.
- En cas d'échec (hors ligne, pas de `curl`) : message avec la commande à
  jouer manuellement et arrêt propre (aucun lancement silencieux).
- Les emplacements sont sondés dans l'ordre : PATH courant, `~/.local/bin`,
  `~/.cargo/bin`.

### 2. Synchronisation : `uv sync`

`uv sync` remplace **à la fois** la création du venv, le stamp pyproject et
`pip install -e .` :

- venv absent → créé, dépendances installées (édition du projet inclus) ;
- `pyproject.toml` modifié → dépendances réalignées (uv ne fait rien si rien
  n'a bougé, contrairement au hash actuel qui ne détectait que le fichier) ;
- venv cassé / déplacé → `.venv/bin/kpi` a un shebang obsolète ; uv invalide
  l'environnement et le reconstruit depuis son cache (~secondes, hors ligne
  si le cache contient les roues).

En cas d'échec (hors ligne, cache vide) : avertissement à l'écran, puis
tentative de lancement avec l'environnement existant s'il est fonctionnel —
même philosophie de repli que le script actuel (`pip install` échoué →
« lancement avec l'environnement actuel »).

`KPI_SANS_MISE_A_JOUR=1` continue de désactiver **uniquement** le `git
pull`. `uv sync` s'exécute toujours : c'est le seul moyen d'obtenir un
environnement utilisable au premier lancement, et il est inopérant quand tout
est à jour.

### 3. Lancement

Après `uv sync` réussi, `.venv/bin/kpi` est valide (shebang à jour) :
lancement direct, sans re-passer par `uv run` (pas de re-vérification
inutile). Si `uv sync` a échoué, repli sur `.venv/bin/kpi` existant ; s'il
est absent ou non exécutable, message d'erreur clair.

### 4. Ordre des étapes du script

```mermaid
flowchart TD
    A[Double-clic KPI.command] --> B{uv installé ?}
    B -- non --> B2[curl install.sh | sh<br/>PATH augmenté, re-cherche]
    B2 --> B3{uv utilisable ?}
    B3 -- non --> C[Message : commande curl manuelle<br/>arrêt propre]
    B3 -- oui --> D
    B -- oui --> D{KPI_SANS_MISE_A_JOUR ?}
    D -- non --> E[git fetch + pull --ff-only<br/>ré-exécution si pull]
    D -- oui --> F[uv sync]
    E --> F
    F --> G{sync réussi ?}
    G -- oui --> H[.venv/bin/kpi]
    G -- non --> I[Avertissement<br/>.venv/bin/kpi s'il existe]
    I --> H
    H --> J[read : fenêtre ouverte]
```

La mise à jour du code précède `uv sync` : un `pyproject.toml` fraîchement
tiré doit piloter la synchronisation qui suit.

### 5. Tests (`tests/test_lanceur.py`)

Le harnais existant (clone git temporaire + remote bare + journal d'appels)
est conservé ; les faux `pip`/`kpi` sont remplacés :

- un faux `uv` sur le PATH (script journalisant `uv <args>` vers
  `$KPI_TEST_LOG`), mode « échec » activable par variable d'environnement ;
- `.venv/bin/kpi` factice inchangé (c'est lui qui prouve le lancement).

Nouveaux cas :
- uv absent du PATH → installation automatique déclenchée (faux `curl` dans
  un PATH de test, faux uv pré-posé dans un `$HOME` isolé), uv localisé,
  `uv sync` puis kpi lancés ;
- installation d'uv impossible (faux `curl` en échec) → message avec la
  commande manuelle, aucun lancement de kpi ;
- premier lancement → `uv sync` appelé une fois, kpi lancé ;
- lancements suivants → `uv sync` rappelé (inopérant) mais un seul kpi ;
- `uv sync` en échec + `.venv/bin/kpi` présent → avertissement, kpi lancé ;
- déplacement simulé (chemin du clone changé, faux `uv sync` qui supprime et
  recrée `.venv/bin/kpi`) → kpi lancé depuis le nouvel emplacement ;
- les tests git existants (pull, hors ligne, arbre sale, `KPI_SANS_MISE_A_JOUR`)
  sont conservés et adaptés au nouveau harnais.

## Fichiers impactés

| Fichier | Modification |
|---|---|
| `KPI.command` | Détection uv, `uv sync`, repli, suppression du stamp pyproject |
| `tests/test_lanceur.py` | Faux `uv`, nouveaux cas, adaptation des existants |
| `README.md` | Mise en route avec uv (installation + `uv sync`), mention `KPI.command` |
| `documentation/technique/lancement-application.md` | Nouvelle fiche : rôle du lanceur, uv, flux, garde-fous, diagramme |
| `documentation/technique/README.md` | Entrée de la nouvelle fiche dans la table des matières |
| `documentation/utilisateur/saisie-suivi.md` | Paragraphe lancement ajusté si nécessaire |

## Compatibilité

- Les bases SQLite, l'application Python et les KPI ne changent pas.
- Un `.venv` hérité de l'ancien flux est accepté par uv (re-synchronisé) ;
  le stamp `.venv/kpi-pyproject.sha256` devient inutile (ignoré, non supprimé
  par le script).
- Développement : `.venv/bin/python` reste utilisable comme avant ; les
  commandes de dev documentées (unittest, pycodestyle) ne changent pas.
