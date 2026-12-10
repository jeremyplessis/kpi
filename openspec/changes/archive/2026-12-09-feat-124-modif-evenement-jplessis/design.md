# Design

## Context

L'écran de détail d'un dossier (`src/kpi/web/gabarits/dossier_detail.html`)
affiche les événements dans un tableau HTML. Chaque ligne `<tr>` porte,
dans sa première colonne (`td.actions-ligne`), un lien « Modifier » vers
`/evenements/<id>/modifier` et un lien « Supprimer » vers
`/evenements/<id>/supprimer`. Les gabarits du projet utilisent déjà du JS
inline quand nécessaire (ex. `evenements.html`, `saisie.html`), et le
projet a déjà un précédent de remplacement d'un bouton « Modifier » en
toutes lettres (feat-114 : icône ✏️ pour les dossiers, surlignage au
survol spécifié dans la spec `contacts-dossiers`).

## Goals / Non-Goals

**Goals :**

- Rendre chaque ligne d'événement du tableau cliquable vers la
  modification, en HTML/CSS/JS vanilla, sans nouvelle dépendance.
- Conserver l'accessibilité : focus clavier, touche Entrée, libellé
  accessible décrivant l'action (« Modifier l'événement du … »).
- Conserver le lien « Supprimer » fonctionnel : son clic ne déclenche pas
  la navigation de la ligne.

**Non-Goals :**

- Ne pas toucher aux routes, au formulaire de modification (`saisie.html`)
  ni aux retours contextuels (106) : l'URL cible et le comportement du
  formulaire sont inchangés.
- Ne pas rendre cliquables d'autres lignes de tableaux du projet (onglet
  « Événements », écrans KPI).
- Ne pas modifier la table, les colonnes ni l'ordre des événements.

## Decisions

### 1. Ligne cliquable plutôt que cellule-lien

**Décision** : la ligne `<tr>` entière porte un attribut de données
`data-url-modification`, `tabindex="0"` et `role="link"`, avec un
`aria-label` explicite ; un petit script inline dans
`dossier_detail.html` gère le clic (`click`) et la touche Entrée
(`keydown`), et déclenche `window.location.assign(url)`.

**Alternatives écartées** :
- Envelopper chaque cellule dans un `<a>` : invalide en HTML (un lien ne
  peut pas contenir des cellules de tableau) et lourd.
- Une seule cellule-lien (ex. la date) : trahit la demande « clic sur la
  ligne » et découpe la zone cliquable.

### 2. Supprimer reste un vrai lien, hors de la zone de navigation

**Décision** : le gestionnaire de clic de la ligne ignore les clics
issus d'un élément interactive (`a`, `button` — test
`event.target.closest('a, button')`) : pas de `stopPropagation` à
injecter dans l'icône de suppression 🗑️ de l'événement, qui reste un
`<a href>` ordinaire (avec `aria-label`), donc accessible au clavier et
au clic-milieu. La suppression garde sa confirmation existante et son
surlignage au survol reprend strictement celui de l'icône corbeille
d'un dossier (pastille jaune, liseré, `scale(1.15)`).

### 3. Surlignage et curseur via une classe dédiée dans `base.html`

**Décision** : une classe `ligne-cliquable` (curseur `pointer`,
surlignage au survol et à `:focus-visible`, retour au style d'origine
hors interaction) est ajoutée au CSS de `base.html`, sur le modèle du
surlignage des icônes ✏️/🗑️ des dossiers. Palette officielle du projet
(fond léger, ex. `var(--fond)`).

### 4. Tests : assertions sur le balisage, pas sur l'exécution JS

**Décision** : `tests/test_web.py` (unittest + TestClient) vérifie le
HTML servi : présence de `data-url-modification="/evenements/<id>/modifier"`
sur chaque ligne, absence du lien texte « Modifier » de la colonne
d'actions, présence du lien « Supprimer », présence du `aria-label`.
Le comportement JS (clic, Entrée) est couvert par le test manuel.

## Risks / Trade-offs

- [Un clic accidentel sur une ligne ouvre le formulaire au lieu de
  sélectionner du texte] → le formulaire d'abandon (« Fermer ») ramène à
  l'écran du dossier (106), l'erreur est sans conséquence ; le clic sur
  le texte reste possible par double-clic/sélection hors table.
- [JS désactivé : la modification devient inaccessible depuis le
  tableau] → usage personnel local, navigateur moderne ; le lien
  « Supprimer » et l'ajout restent fonctionnels ; acceptable.
- [`role="link"` sur un `<tr>` peut surprendre les lecteurs d'écran
  selon leur mode table] → `aria-label` explicite par ligne (« Modifier
  l'événement du <date> ») pour donner un libellé clair.

## Migration Plan

Aucune donnée ni route ne change : déploiement = mise à jour des
gabarits et du CSS. Retour arrière = rétablir le lien « Modifier » dans
la colonne d'actions (commit de revert simple).
