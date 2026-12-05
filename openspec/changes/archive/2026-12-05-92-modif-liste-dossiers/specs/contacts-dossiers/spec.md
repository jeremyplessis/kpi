# Delta: ouvrir l'onglet « Dossiers » et coder par couleur le statut des dossiers

## ADDED Requirements

### Requirement: Onglet « Dossiers »

Le lien de navigation vers la page « / » est libellé « Dossiers » dans
l'en-tête de toutes les pages. Les routes, URLs et identifiants
internes (`onglet_actif = "evenements"`, gabarit `evenements.html`)
restent inchangés.

#### Scenario: Navigation principale

- **WHEN** n'importe quelle page de l'application est affichée
- **THEN** l'en-tête contient un lien « Dossiers » pointant vers « / »
- **AND** plus aucun lien « Evénements » n'apparaît dans la navigation

#### Scenario: Onglet actif

- **WHEN** la page « / » est affichée
- **THEN** le lien « Dossiers » porte la classe `actif` et
  l'attribut `aria-current="page"`, lui seul parmi les onglets

### Requirement: Code couleur du statut des dossiers

Chaque carte de dossier de la liste porte une classe CSS de statut,
déterminée par son état et les signaux d'inactivité, dont toutes les
couleurs (liseré gauche de 4 px, fond, texte) proviennent
exclusivement de la palette de la charte graphique. Priorité :
ghosté > fermé > candidat au ghosting > sans mouvement > en cours.

- **ghosté** (fermé, motif Ghost) : `carte-ghoste`, liseré jaune
  foncé #DAB941, fond jaune très clair #F1EAC9 ;
- **fermé** (Confirmation ou Refus) : `carte-ferme`, liseré sapin
  clair #B4B6B1, fond beige foncé #EAE6DC, texte atténué #757B74 ;
- **candidat au ghosting** (ouvert, inactif ≥ seuil de ghosting) :
  `carte-candidat-ghost`, liseré jaune foncé #DAB941, fond jaune
  clair #F1E3A1 ;
- **sans mouvement** (ouvert, seuil d'alerte ≤ inactivité < seuil de
  ghosting) : `carte-sans-mouvement`, liseré bleu foncé #92AFA6,
  fond bleu clair #E3E8E3 ;
- **en cours** (ouvert sans signal) : `carte-en-cours`, liseré vert
  clair foncé #ABA857, fond vert clair très clair #E8E6D0.

#### Scenario: Dossier en cours

- **WHEN** la carte d'un dossier ouvert sans signal d'inactivité est
  affichée
- **THEN** elle porte la classe `carte-en-cours` et ses couleurs
  proviennent des nuances du vert clair (#ABA857, #E8E6D0)

#### Scenario: Dossier fermé

- **WHEN** la carte d'un dossier fermé avec le motif Confirmation ou
  Refus est affichée
- **THEN** elle porte la classe `carte-ferme`, un liseré #B4B6B1 et
  un fond #EAE6DC, et son texte est atténué (#757B74)

#### Scenario: Dossier ghosté

- **WHEN** la carte d'un dossier fermé avec le motif Ghost est
  affichée
- **THEN** elle porte la classe `carte-ghoste` avec un liseré et fond
  dans les nuances du jaune (#DAB941, #F1EAC9)

#### Scenario: Signaux d'inactivité

- **WHEN** la carte d'un dossier ouvert inactif est affichée
- **THEN** elle porte `carte-candidat-ghost` (inactif ≥ seuil de
  ghosting) ou `carte-sans-mouvement` (seuil d'alerte ≤ inactivité <
  seuil de ghosting), en lieu et place de `carte-en-cours`
- **AND** les couleurs des badges et liserés des signaux
  appartiennent à la palette (jaune pour le candidat au ghosting,
  bleu pour le sans mouvement)

#### Scenario: Aucune couleur hors palette

- **WHEN** la liste des dossiers est affichée
- **THEN** aucune couleur hors palette (#d97706, #fffbeb, #dc2626,
  #fef2f2) n'apparaît dans les cartes, liserés ou badges

### Requirement: Cohérence du code couleur sur l'écran du dossier

L'en-tête de l'écran du dossier (`dossier_detail.html`) suit le même
code couleur que la liste : liseré gauche de 4 px aux couleurs du
statut (jaune pour un dossier ghosté ou candidat au ghosting, bleu
pour un dossier sans mouvement, vert clair pour un dossier en cours,
neutre pour un dossier fermé).

#### Scenario: En-tête d'un dossier signalé

- **WHEN** l'écran d'un dossier candidat au ghosting est affiché
- **THEN** son en-tête porte un liseré jaune (#DAB941) et le badge
  « candidat au ghosting » aux couleurs de la palette
