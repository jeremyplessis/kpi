# Proposal: Étiquettes colorées pour le type de personne (client / prospect)

## Why

Sur la liste des dossiers (écran « Evénements »), le type de la personne
(prospect ou client) s'affiche aujourd'hui en texte gris discret
(`.carte-statut`), noyé parmi les autres informations de la carte. Il en va
de même dans l'en-tête de l'écran du dossier, où le statut suit le nom en
texte brut (« Alice Martin — prospect »). Ce typage est une information clé
de pilotage : il doit sauter aux yeux, comme le fait déjà l'étiquette
« État » du dossier (`.badge`).

## What Changes

- **Modifié** : sur chaque carte de la liste des dossiers
  (`evenements.html`), le statut de la personne s'affiche dans une
  étiquette ronde (badge, même style que `badge-etat`) au lieu du texte
  gris.
- **Modifié** : dans l'en-tête de l'écran du dossier
  (`dossier_detail.html`), le statut de la personne s'affiche aussi dans
  une étiquette, à côté de l'étiquette « État ».
- **Nouveau** : deux classes CSS de badge dans la charte graphique
  (`base.html`) :
  - `.badge-client` : nuances de vert de la palette (fond vert clair,
    bord vert, texte vert foncé #475836) ;
  - `.badge-prospect` : nuances de jaune de la palette (fond jaune clair,
    bord jaune foncé #DAB941, texte sapin #353F38).
- **Non régressé** : un dossier sans statut connu affiche une étiquette
  neutre (style `.badge` générique) avec le libellé « statut inconnu » ;
  aucun changement de données, de routes ou de calcul.

Fichiers touchés : `src/kpi/web/gabarits/base.html` (CSS),
`src/kpi/web/gabarits/evenements.html`, `src/kpi/web/gabarits/dossier_detail.html`,
`tests/test_web.py`, documentation utilisateur et technique.
