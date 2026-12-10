# Spec Delta

## MODIFIED Requirements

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
  foncé #ABB59D, fond vert clair #D0D3C5 (nuances du vert de la
  charte), distinct des nuances de vert clair portées par l'étiquette
  « client ».

#### Scenario: Dossier en cours

- **WHEN** la carte d'un dossier ouvert sans signal d'inactivité est
  affichée
- **THEN** elle porte la classe `carte-en-cours` et ses couleurs
  proviennent des nuances du vert (#ABB59D, #D0D3C5)

#### Scenario: Distinction demande / étiquette client

- **WHEN** la carte d'un dossier en cours dont la personne est
  « client » est affichée
- **THEN** le fond et le liseré de la carte (#D0D3C5, #ABB59D)
  diffèrent des couleurs de l'étiquette « client » (#E8E6D0,
  #ABA857), qui reste en nuances de vert clair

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
pour un dossier sans mouvement, vert pour un dossier en cours,
neutre pour un dossier fermé).

#### Scenario: En-tête d'un dossier signalé

- **WHEN** l'écran d'un dossier candidat au ghosting est affiché
- **THEN** son en-tête porte un liseré jaune (#DAB941) et le badge
  « candidat au ghosting » aux couleurs de la palette

#### Scenario: En-tête d'un dossier en cours

- **WHEN** l'écran d'un dossier ouvert sans signal d'inactivité est
  affiché
- **THEN** son en-tête porte un liseré vert (#ABB59D), cohérent avec
  le fond de sa carte dans la liste (#D0D3C5)
