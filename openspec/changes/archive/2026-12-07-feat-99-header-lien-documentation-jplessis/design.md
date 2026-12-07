# Design

## Context

L'en-tête de l'application (`src/kpi/web/gabarits/base.html`) affiche déjà, dans le `<h1>`, le numéro de version suivi d'un lien « changements ». Ce lien repose sur trois briques dans `src/kpi/web/routes.py` :

- la constante de classe `_URL_GITHUB = "https://github.com/jeremyplessis/kpi"` ;
- la méthode `_branche_courante()` qui lance `git rev-parse --abbrev-ref HEAD` (repli `main`, délai de 5 s) ;
- la méthode `_url_changelog()` qui assemble l'URL du `CHANGELOG.md`, exposée comme variable de gabarit globale `url_changelog` au montage de l'application.

La documentation utilisateurice vit dans `documentation/utilisateur/` : `README.md` (table des matières), `saisie-suivi.md`, `consultation-kpi.md`. Le change est volontairement minimal : reproduire le motif existant pour un second lien.

## Goals / Non-Goals

**Goals:**

- Un lien « documentation » dans l'en-tête, visible sur toutes les pages, ouvrant la table des matières de la documentation utilisateurice sur GitHub dans un nouvel onglet.
- Zéro nouvelle dépendance, zéro nouvelle route : réutiliser `_branche_courante()` et `_URL_GITHUB`.

**Non-Goals:**

- Ne pas intégrer la documentation dans l'application (route locale, rendu Markdown) : la source de vérité reste GitHub.
- Ne pas modifier le lien « changements » ni le comportement du repli `main`.
- Ne pas couvrir la documentation technique : la demande vise la documentation utilisateurice.

## Decisions

### D1 — Cible du lien : le README du volet utilisateur

Le lien pointe vers `documentation/utilisateur/README.md` (blob GitHub), pas vers le dossier (URL `tree`). La table des matières du README est le point d'entrée naturel du volet : ses liens relatifs vers `saisie-suivi.md` et `consultation-kpi.md` fonctionnent directement sur GitHub. C'est aussi l'analogue exact du lien CHANGELOG (un fichier précis, pas un listing).

### D2 — Une méthode `_url_documentation()`, une globale `url_documentation`

Plutôt que de généraliser `_url_changelog()` en un `_url_fichier_github(chemin)` générique, on ajoute une méthode symétrique `_url_documentation()` et la globale Jinja `url_documentation` déclarée à côté de `url_changelog` (routes.py, au montage). Deux liens ne justifient pas une abstraction ; la symétrie avec le code existant prime (voir `acces-changelog`, change archivé du 2026-11-26).

Alternative écartée : URL calculée dans le gabarit — impossible, `env.globals` est le seul canal prévu pour ces valeurs.

### D3 — Placement et rendu dans l'en-tête

Le lien est placé dans la même `<span>` que « changements », séparé par « · » : `(vX.Y.Z - changements · documentation)`. Il hérite ainsi du style discret existant (`font-size: 0.8em; color: var(--encre-doux); color: inherit` sur le lien). Il reste dans le bloc conditionnel `{% if version %}` : sans version (contextes de test), l'en-tête reste nu, exactement comme aujourd'hui.

### D4 — Attributs d'accessibilité et sécurité

Comme le lien « changements » : `target="_blank" rel="noopener"`. Le libellé « documentation » est explicite, pas besoin d'`aria-label`.

## Risks / Trade-offs

- [Le lien casse si `documentation/utilisateur/README.md` est déplacé ou renommé] → Risque faible : le volet est stable et référencé par l'AGENTS.md ; un test automatisé vérifie le suffixe de l'URL, pas l'existence du fichier distant.
- [Dépendance à un appel `git` au démarrage pour la branche courante] → Déjà le cas pour « changements » ; le repli `main` garantit une URL valide en usage installé (la documentation existe sur `main`).
- [Deux appels subprocess git au démarrage] → `_branche_courante()` est déjà appelé par `_url_changelog()` ; on factorise sans changement observable (même valeur, même repli). Simple : appeler `_branche_courante()` une fois au montage et passer le résultat aux deux méthodes d'URL, ou laisser chaque méthode appeler — coût négligeable (5 s max, une fois par démarrage). Choix : laisser chaque URL construite indépendamment, symétrie du code.

## Migration Plan

Pas de migration : ajout pur, aucun changement de schéma ni de route. Retour arrière = retirer le lien et la méthode (aucun état persistant).

## Open Questions

(Aucune.)
