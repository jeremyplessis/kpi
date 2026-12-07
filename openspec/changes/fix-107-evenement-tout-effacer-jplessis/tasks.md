# Tasks

## 1. Gabarit `saisie.html`

- [x] 1.1 Remplacer le lien `<a>` « Tout effacer » par un bouton
  `type="button"` (classe `discret`, `id="tout-effacer"`) dans la barre
  d'actions du formulaire, et vérifier que le gabarit rendu ne contient
  plus de `href` sur « Tout effacer » (ajout ET modification)
- [x] 1.2 Ajouter le script inline qui vide les six champs
  `action_public`, `canal`, `provenance`, `action_photographe`, `canal2`,
  `commentaire` (selects → option vide, textarea → chaîne vide) au clic
  sur `#tout-effacer`, sans toucher aux autres champs ni au champ caché
  `dossier`, et vérifier que le script est présent dans le HTML servi

## 2. Tests

- [x] 2.1 Ajouter dans `tests/test_web.py` un test vérifiant que le
  formulaire d'ajout comme celui de modification servent un bouton
  « Tout effacer » sans `href`, avec le script visant les six `id`
  attendus, et que « Fermer » conserve son retour contextuel, puis
  vérifier que `.venv/bin/python -m unittest tests.test_web` passe
- [x] 2.2 Lancer la suite complète
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` et vérifier que tout passe

## 3. Documentation

- [x] 3.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  « Tout effacer » vide les six champs sans quitter le formulaire, et
  vérifier que la page ne décrit plus une navigation
- [x] 3.2 Mettre à jour `documentation/technique/architecture.md`
  (section décrivant l'abandon du formulaire d'événement) : « Tout
  effacer » est un effacement local côté client, seul « Fermer »
  navigue, et vérifier la cohérence avec le delta spec

## Workflow follow-up

- Test manuel par l'utilisateurice (ajout depuis un dossier avec
  préremplissages, puis modification d'un événement rattaché) après
  l'implémentation.
- Commit de la spécification, commit de l'implémentation, archivage du
  change et mise à jour du CHANGELOG.md selon la skill traiter-demande.
