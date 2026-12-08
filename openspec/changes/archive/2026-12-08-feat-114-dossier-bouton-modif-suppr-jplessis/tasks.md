# Tasks

## 1. Surlignage des boutons supprimer et modifier d'un dossier

- [x] 1.1 Dans le bloc CSS de `base.html`, remplacer les règles
  `a.supprimer-dossier:hover` et `a.modifier-dossier:hover` (fond
  beige) par : pastille jaune clair `#F1E3A1` avec liseré `#DAB941`
  pour la corbeille, pastille bleu `#C1D3CE` avec liseré `#92AFA6`
  pour le crayon, `transform: scale(1.15)` et transition courte ;
  ajouter les états `:focus-visible` équivalents ; vérifier en
  rechargeant `/` et `/dossier/<id>` que le surlignage apparaît au
  survol et au focus sur les deux écrans
- [x] 1.2 Vérifier que le style repos des icônes (hors survol) est
  inchangé sur les deux écrans, et que le lien principal, le liseré
  et les badges des cartes ne réagissent pas au survol des boutons

## 2. Vérifications

- [x] 2.1 Lancer la suite de tests `.venv/bin/python -m unittest discover
  -s tests` et vérifier qu'elle passe intégralement (aucun test ne
  dépend du style, la présence des icônes reste couverte par
  `tests/test_web.py`)
- [x] 2.2 Test manuel navigateur : sur `/` puis sur `/dossier/<id>`,
  survoler et focaliser (Tab) chaque bouton, vérifier pastille +
  agrandissement, retour à l'état repos après sortie de survol
- [x] 2.3 Mettre à jour la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md`, liste des dossiers et
  écran de détail) si elle décrit les icônes, pour mentionner le
  surlignage au survol ; vérifier la cohérence avec la spec delta

## Workflow follow-up

- Le test manuel navigateur est confirmé par l'utilisatrice (workflow
  traiter-demande, étape 4)
- Archivage du change, CHANGELOG, commit et MR selon le workflow
  traiter-demande (étapes 6 à 12) — hors périmètre de ces tâches
