# Proposal

## Why

Sur l'écran des dossiers, la couleur des dossiers en cours (les demandes) est
identique à celle de l'étiquette « client » : cartes `carte-en-cours` et badge
`badge-client` partagent exactement les mêmes nuances de vert clair de la
charte (liseré #ABA857, fond #E8E6D0). L'étiquette « client » se fond donc dans
le fond des cartes de demande et la lisibilité de l'écran s'en trouve dégradée.

## What Changes

- Les dossiers **en cours** (ouverts sans signal d'inactivité) passent des
  nuances du vert clair (famille 03) aux nuances du **vert** de la charte
  (famille 04) : liseré #ABB59D, fond #D0D3C5.
- La modification s'applique aux deux emplacements du code couleur : les cartes
  de la liste des dossiers (`a.carte-dossier.carte-en-cours`) et le liseré de
  l'en-tête de l'écran du dossier (`.entete-dossier.carte-en-cours`).
- L'étiquette « client » (`badge-client`) **ne change pas** : elle conserve ses
  nuances de vert clair, désormais distinctes du fond des demandes.
- Les autres statuts de dossiers (sans mouvement, candidat au ghosting,
  ghosté, fermé) ne changent pas.

## Capabilities

### New Capabilities

*(aucune)*

### Modified Capabilities

- `contacts-dossiers` : le requirement « Code couleur du statut des dossiers »
  change les couleurs du statut « en cours » (nuances du vert clair → nuances
  du vert) ; le requirement « Cohérence du code couleur sur l'écran du
  dossier » aligne sa description sur la nouvelle famille de couleurs.

## Impact

- `src/kpi/web/gabarits/base.html` : règles CSS `a.carte-dossier.carte-en-cours`
  et `.entete-dossier.carte-en-cours` (2 blocs, 3 lignes de couleurs).
- `tests/test_web.py` : mise à jour des valeurs témoins hexadécimales si les
  tests vérifient les couleurs du statut « en cours ».
- Documentation utilisateur et technique décrivant le code couleur des
  dossiers.
- Aucun changement de schéma de base de données, de route ni de calcul KPI :
  modification purement visuelle, dans la palette existante.
