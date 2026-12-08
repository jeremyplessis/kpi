# Tasks

## 1. Ligne d'événement cliquable (gabarit)

- [ ] 1.1 Dans `src/kpi/web/gabarits/dossier_detail.html` : supprimer le
  lien « Modifier » de `td.actions-ligne` (le lien « Supprimer » reste
  seul dans la colonne) ; vérifier que le HTML servi par `/dossier/<id>`
  ne contient plus de `>Modifier</a>` dans le tableau des événements
- [ ] 1.2 Sur chaque `<tr>` d'événement, ajouter la classe
  `ligne-cliquable`, les attributs `tabindex="0"`, `role="link"`,
  `data-url-modification="/evenements/<id>/modifier"` et un
  `aria-label="Modifier l'événement du <date>"` (date au format
  français du filtre `date_fr`) ; vérifier dans le HTML servi que chaque
  ligne d'événement porte ces attributs
- [ ] 1.3 Ajouter un script inline en fin de `dossier_detail.html` :
  clic (`click`) et touche Entrée (`keydown`) sur une ligne
  `.ligne-cliquable` naviguent vers `data-url-modification` ; un clic
  issu d'un `a` ou `button` interne
  (`event.target.closest('a, button')`) est ignoré ; vérifier au
  navigateur que le clic sur une ligne ouvre le formulaire prérempli et
  que le clic sur « Supprimer » n'ouvre pas la modification

## 2. Surlignage (CSS)

- [ ] 2.1 Dans le bloc CSS de `base.html`, ajouter la classe
  `ligne-cliquable` : curseur `pointer`, surlignage de fond léger
  (palette officielle, ex. `var(--fond)`) au survol et à
  `:focus-visible`, transition courte, retour à l'état repos hors
  interaction ; vérifier au navigateur que le surlignage apparaît au
  survol et au focus (Tab) et disparaît en sortie, sans toucher au
  style des autres tableaux

## 3. Tests automatisés

- [ ] 3.1 Dans `tests/test_web.py`, mettre à jour le test du tableau des
  événements de l'écran de dossier (autour de
  « Modifier et supprimer sont proposés pour chaque événement ») :
  remplacer l'assertion `href="/evenements/1/modifier"` par la
  présence de `data-url-modification="/evenements/1/modifier"` et de
  l'`aria-label` sur la ligne, et vérifier l'absence du lien texte
  « Modifier » ; conserver l'assertion du lien « Supprimer »
- [ ] 3.2 Lancer `.venv/bin/python -m unittest discover -s tests` et
  vérifier que la suite passe intégralement

## 4. Documentation

- [ ] 4.1 Mettre à jour la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md`, écran de détail d'un
  dossier) : décrire le clic sur la ligne d'un événement pour ouvrir
  sa modification, à la place du lien « Modifier » ; vérifier la
  cohérence avec la spec delta
  (`openspec/changes/feat-124-modif-evenement-jplessis/specs/contacts-dossiers/spec.md`)
- [ ] 4.2 Mettre à jour la documentation technique si elle décrit la
  colonne d'actions du tableau des événements (écran du dossier) ;
  mentionner le mécanisme de ligne cliquable et son accessibilité

## Workflow follow-up

- Le test manuel navigateur est confirmé par l'utilisatrice (workflow
  traiter-demande, étape 4)
- Archivage du change, CHANGELOG, commit et MR selon le workflow
  traiter-demande (étapes 6 à 12) — hors périmètre de ces tâches
