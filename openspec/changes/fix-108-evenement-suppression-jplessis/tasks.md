# Tasks

## 1. Lien de refus contextuel

- [ ] 1.1 Modifier `src/kpi/web/gabarits/confirmation_suppression.html` :
  le lien « Non » pointe vers `/dossier/{{ evenement.dossier_id }}` avec le
  libellé « Non, revenir aux événements du dossier » si l'événement est
  rattaché à un dossier, sinon vers `/` avec « Non, revenir à la saisie ».
  Vérifier que la page de confirmation d'un événement rattaché contient
  `href="/dossier/<id>"` et que celle d'un événement sans dossier garde
  `href="/"`.
- [ ] 1.2 Ajouter les tests dans `tests/test_web.py` : refus depuis
  l'écran d'un dossier (le rendu de `GET /evenements/<id>/supprimer`
  contient le lien vers `/dossier/<id>`), événement sans dossier (le
  rendu garde le lien `/`), et vérifier que les tests passent avec
  `.venv/bin/python -m unittest tests.test_web`.

## 2. Documentation et validation

- [ ] 2.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  documenter que le bouton « Non » de la confirmation de suppression
  ramène à la liste des événements du dossier (ou à la saisie si
  l'événement n'a pas de dossier), avec un exemple. Vérifier que la
  page documentée correspond au comportement réel.
- [ ] 2.2 Lancer la suite complète des tests
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` : tout doit passer.

## Workflow follow-up

- Test manuel par l'utilisateurice (dossier / liste des événements /
  Supprimer / « Non ») avant l'archivage.
- Archiver le change puis mettre à jour le CHANGELOG (étapes 7 à 9 du
  workflow traiter-demande).
