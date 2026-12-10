# Design

## Context

Les icônes 🗑️ (`a.supprimer-dossier`) et ✏️ (`a.modifier-dossier`)
apparaissent à deux endroits : sur chaque carte de la liste des
dossiers (positionnées en absolu dans `.enveloppe-carte-dossier`) et
dans l'en-tête de l'écran de détail d'un dossier (en flux via
`.entete-dossier`). Les classes partagent les mêmes règles de survol
dans le bloc CSS de `base.html` : un fond beige `#EAE6DC`. Voir
`proposal.md` pour la motivation.

## Goals / Non-Goals

**Goals :**

- Rendre le survol des deux boutons immédiatement perceptible, sur
  les cartes de la liste **et** sur l'écran de détail d'un dossier,
  dans la palette officielle (charte graphique).
- Distinguer visuellement l'action destructive (suppression) de la
  correction (modification).
- Couvrir le focus clavier, pour l'accessibilité.
- Garantir la cohérence visuelle : même surlignage sur les deux
  écrans, puisque les mêmes classes CSS sont en jeu.

**Non-Goals :**

- Ne pas toucher au balisage HTML (`evenements.html` et
  `dossier_detail.html` restent inchangés).
- Pas de librairie, d'animation élaborée ni de nouveau fichier CSS :
  le projet style dans `base.html`.

## Decisions

1. **Sélecteurs globaux aux deux classes** : modifier directement
   les règles existantes `a.supprimer-dossier:hover` et
   `a.modifier-dossier:hover` de `base.html`, puisque les deux
   contextes (cartes de la liste et en-tête du détail) partagent
   déjà ces classes — un seul jeu de règles couvre les deux écrans
   et garantit la cohérence. Alternative rejetée : cibler
   `.enveloppe-carte-dossier` uniquement, qui aurait laissé l'écran
   de détail avec l'ancien fond beige (périmètre exclu par la
   demande).

2. **Couleurs de la palette officielle** :
   - suppression → jaune clair `#F1E3A1`, liseré de bord jaune
     foncé `#DAB941` (nuances déjà utilisées pour les cartes
     « candidat au ghosting », cohérentes avec la charte) ;
   - modification → bleu de la charte `#C1D3CE`, liseré bleu foncé
     `#92AFA6` (nuance déjà utilisée pour les cartes « sans
     mouvement »).
   Alternative rejetée : rouge/vert hors palette — la charte
   graphique l'interdit.

3. **Agrandissement léger** : `transform: scale(1.15)` au survol avec
   `transition` courte (~120 ms), plutôt que changer la `font-size`
   (qui décalerait les positions absolues voisines sur les cartes).

4. **Focus clavier** : même rendu via `:focus-visible` (les liens
   portent déjà des `aria-label`), en conservant un `outline` discret
   pour ne pas doubler le signal.

5. **Périmètre des tests** : aucun test automatisé du rendu CSS ; le
   test existant de présence des icônes (`tests/test_web.py`) suffit.
   Vérification par test manuel (navigateur), sur la liste et sur
   l'écran de détail.

## Risks / Trade-offs

- [La pastille jaune peut évoquer l'état « candidat au ghosting » des
  cartes] → mitigé : la pastille est un petit fond local au bouton,
  nettement distinct du fond pleine carte ; l'agrandissement ajoute
  un second signal.
- [Agrandissement = texte emoji, rendu variable selon la plateforme] →
  acceptable : `scale` reste dans la zone de padding réservée
  (`padding-right: 3.3rem` de la carte).

## Migration Plan

Modification CSS pure dans `base.html` : déploiement = rechargement de
page ; retour arrière = `git revert` du commit, aucune donnée ni
schéma impliqués.
