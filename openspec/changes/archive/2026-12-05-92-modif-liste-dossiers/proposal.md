# Proposal: Renommer l'onglet « Evénements » en « Dossiers » et coder par couleur le statut des dossiers

## Why

L'écran principal affiche des dossiers, plus des événements rattachés :
le libellé de l'onglet « Evénements » ne correspond plus au contenu
réel de la page. Par ailleurs, le statut de chaque dossier (en cours,
fermé, ghosté) ne se lit qu'en texte (`.carte-etat`) : au survol de la
liste, l'utilisatrice ne peut pas repérer d'un coup d'œil les dossiers
actifs des dossiers clos. Enfin, les signaux d'alerte actuels
(« sans mouvement », « candidat au ghosting ») utilisent des couleurs
hors charte (orange #d97706, rouge #dc2626), en contradiction avec la
spécification `charte-graphique` qui impose la palette officielle.

## What Changes

- **Modifié** : l'onglet de navigation « Evénements » est renommé
  « Dossiers » dans `base.html` (le lien pointe toujours vers « / ») ;
  aucun changement de route.
- **Nouveau** : chaque carte de dossier de la liste porte une classe
  CSS de statut déterminée par son état, avec un code couleur issu
  exclusivement de la palette de la charte :
  - **en cours** (dossier ouvert sans signal) : vert clair ;
  - **sans mouvement** (ouvert, seuil d'alerte atteint) : bleu ;
  - **candidat au ghosting** (ouvert, seuil de ghosting atteint) :
    jaune, même famille que « ghosté » (il est en route vers le
    ghosting) ;
  - **fermé** (Confirmation ou Refus) : neutre beige-gris, texte
    atténué ;
  - **ghosté** (fermé avec motif Ghost) : jaune foncé.
- **Modifié** : les couleurs hors palette (orange/rouge) des cartes et
  badges « sans mouvement » et « candidat au ghosting » sont remplacées
  par les couleurs de la charte ; l'en-tête de l'écran du dossier
  (`dossier_detail.html`) suit le même code couleur.
- **Non régressé** : contenus, filtres, pagination, alertes et routes
  inchangés ; seuls le libellé de l'onglet et les classes/couleurs
  CSS évoluent.

Fichiers touchés : `src/kpi/web/gabarits/base.html` (CSS, onglet),
`src/kpi/web/gabarits/evenements.html`, `src/kpi/web/gabarits/dossier_detail.html`,
`src/kpi/web/routes.py` (filtre Jinja), `tests/test_web.py`,
documentation utilisateur et technique.
