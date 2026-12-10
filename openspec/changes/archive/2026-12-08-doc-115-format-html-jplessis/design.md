# Design

## Context

Aujourd'hui, l'en-tête de l'application (`base.html`) expose deux liens
construits dans `ApplicationWeb.__init__` (`src/kpi/web/routes.py`) :
`url_changelog` → `github.com/.../blob/<branche>/CHANGELOG.md` et
`url_documentation` → `github.com/.../documentation/utilisateur/README.md`
(spec `acces-documentation`). La documentation du projet est en markdown :
`documentation/README.md` (index général), les volets `technique/` et
`utilisateur/`, plus `CHANGELOG.md` à la racine. Aucun mécanisme de
conversion HTML n'existe ; l'application sert déjà des fichiers statiques
via un montage `StaticFiles` (`/static`).

## Goals / Non-Goals

**Goals:**

- Un script rejouable génère des pages HTML autonomes à partir des sources
  markdown ; les pages sont commitées dans le dépôt.
- L'application sert ces pages localement ; les liens d'en-tête pointent
  vers elles.
- Navigation fonction entre pages (liens relatifs réécrits).

**Non-Goals:**

- Recherche plein texte, sommaire interactif, export PDF de la doc.
- Empaquetage des pages HTML dans le wheel (usage local depuis le dépôt).

## Decisions

### 1. Bibliothèque de conversion : `markdown` (Python-Markdown)

Ajout de la dépendance `markdown>=3.7` à `pyproject.toml`, avec les
extensions `tables` et `fenced_code` (les sources utilisent massivement
tableaux et blocs clôturés).

*Alternatives rejetées* : pandoc (binaire externe, lourd à installer),
`mistune`/`marko` (moins standard, extensions tableaux moins matures).
Python-Markdown est pur Python, sans dépendance transitive, maintenu, et
son rendu couvre titres, listes, tableaux, emphase, citations et code.

### 2. Arborescence miroir dans `documentation/html/`

```
documentation/html/
├── README.html            ← documentation/README.md (index général)
├── changelog.html         ← CHANGELOG.md
├── technique/*.html       ← documentation/technique/*.md
└── utilisateur/*.html      ← documentation/utilisateur/*.md
```

Chaque page garde le nom de base de sa source. `CHANGELOG.md` devient
`changelog.html` (hors du dossier `documentation/` dans les sources, la
page est rattachée à l'arborescence générée sous ce nom stable).

*Alternative rejetée* : servir les pages depuis les dossiers sources mêlerait
généré et source, et compliquerait le commit sélectif.

### 3. Réécriture des liens relatifs `.md` → `.html`

Le script réécrit après conversion, par expression régulière sur les
`href`, tout lien pointant vers un `.md` couvert par la génération vers la
page `.html` correspondante. Les liens relatifs étant conservés tels quels
sinon, la navigation fonctionne à la fois servie par l'application et
ouverte directement depuis le système de fichiers.

### 4. Pages autonomes, style embarqué — charte graphique

Chaque page embarque une feuille de style unique reprenant la charte
**Cécile Plessis Photographe** (nov. 2026) : palette beige/sapin/vert,
motif papier millimétré en arrière-plan, contenu présenté dans une
carte blanche arrondie, liens et accents en vert foncé, titres
`Fraunces` et corps `Red Hat Display`. **Les polices sont embarquées**
(sous-ensemble latin, ~96 Ko de woff2 dans `documentation/html/polices/`,
commités comme `mermaid.min.js`) et déclarées par `@font-face` avec un
chemin relatif propre à la profondeur de chaque page : Fraunces 600
pour les titres, Red Hat Display 400 pour le corps et 700 pour le
gras. Contrairement à l'application, les pages ne chargent **aucune
police en ligne**, pour tenir l'exigence « aucune ressource externe,
consultable hors ligne » ; en cas d'absence des fichiers, les replis
système (Georgia, Segoe UI) prennent le relais. Aucun horodatage de
génération dans la page, pour une régénération identique octet pour
octet.

### 4 bis. Schémas mermaid rendus par une bibliothèque embarquée

Décision actée en cours d'implémentation (retour du test manuel) : les
blocs ```` ```mermaid ```` sont convertis en `<pre class="mermaid">` et
rendus en diagrammes SVG côté navigateur par `mermaid.min.js` (v11,
~3,4 Mo), **commité une fois** dans `documentation/html/`. Chaque page
qui contient au moins un schéma référence la bibliothèque par un chemin
relatif (racine ou `../` selon la profondeur) et l'initialise ; les pages
sans schéma ne la chargent pas.

*Alternatives rejetées* : lien CDN (casse la consultation hors ligne,
contredit la spec) ; pré-rendu à la génération via mermaid-cli
(nécessite Node + Chromium, lourd et fragile pour générer la doc).

### 5. Service local : montage `StaticFiles` sur `/documentation`

`ApplicationWeb` monte `documentation/html/` via
`StaticFiles(directory=..., html=True)` sur le préfixe `/documentation`.
Les chemins sont stables :

- lien « documentation » → `/documentation/utilisateur/README.html`
- lien « changements » → `/documentation/changelog.html`

Le dossier est résolu depuis la racine du dépôt, déduite du module
(`src/kpi/web/routes.py` → `parents[3]`), cohérent avec l'usage local et
l'installation éditable (`.venv/bin/pip install -e .`, lanceur
`KPI.command`). `StaticFiles` répond 404 pour toute page manquante.

*Alternative rejetée* : convertir au runtime (refusée : les HTML sont
commités, cf. proposal) ; routes lecture de fichier individuelles (plus de
code pour le même service).

### 6. Suppression des helpers GitHub

`_branche_courante`, `_url_changelog`, `_url_documentation` et la
constante `_URL_GITHUB` disparaissent de `routes.py` ; les variables
Jinja `url_changelog`/`url_documentation` deviennent des routes relatives
locales (les gabarits restent inchangés).

## Risks / Trade-offs

- [Sources mises à jour sans régénérer les HTML] → La commande
  `python -m outils.generer_html` est documentée (technique + utilisateur)
  et le diff git rend visible l'écart ; une régénération oubliée se voit
  immédiatement dans le lien d'en-tête.
- [Doublement de contenu dans le dépôt] → Les pages générées sont du
  contenu dérivé, jamais édité à la main ; coût de stockage négligeable
  (~20 fichiers).
- [Résolution du dossier `documentation/` si l'application est installée
  hors du dépôt (wheel non éditable)] → Hors usage réel du projet (lanceur
  local, installation éditable) ; le montage renvoie alors 404, signalé
  proprement.
- [Blocs mermaid affichés comme code] → Obsolète : la bibliothèque
  embarquée les rend en diagrammes (décision 4 bis).
- [Bibliothèque `mermaid.min.js` (~3,4 Mo) dans le dépôt] → Fichier
  vendored, commité une seule fois ; le nettoyage des orphelins ne
  touche que les fichiers `.html`, elle est préservée.

## Migration Plan

1. Ajouter la dépendance, écrire `outils/generer_html.py`, générer et
   committer `documentation/html/`.
2. Modifier `routes.py` (montage + liens), adapter les tests.
3. Retour arrière : révert du commit — les liens GitHub restent en place
   jusqu'à la mise en service locale.
